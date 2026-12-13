"""Targeted checks on the authored exercise, not a tenant-status evaluator."""
import copy
import csv
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
COLUMNS = ['case', 'gate_decision', 'assignment_restored', 'endpoint_reset',
           'both_accounts_pass', 'final_policy', 'evidence_refs']
# Fixed authored answer contract. This is a learning rubric, not tenant logic.
ANSWERS = {
    'A-base': ('Pause', 'NA', 'NA', 'NA', 'NA'),
    'A-clean': ('Expand', 'NA', 'NA', 'NA', 'NA'),
    'A-missing': ('Pause', 'NA', 'NA', 'NA', 'NA'),
    'A-scope': ('Pause', 'NA', 'NA', 'NA', 'NA'),
    'B-1040': ('NA', 'Yes', 'Not observed', 'NA', 'NA'),
    'B-1100': ('NA', 'Yes', 'No', 'NA', 'NA'),
    'B-wrong': ('NA', 'No', 'Not observed', 'NA', 'NA'),
    'B-alternate': ('NA', 'Yes', 'No', 'NA', 'NA'),
    'C-base': ('NA', 'NA', 'NA', 'No', 'Off'),
    'C-clean': ('NA', 'NA', 'NA', 'Yes', 'Report-only'),
    'C-reused': ('NA', 'NA', 'NA', 'No', 'Report-only'),
    'C-audit-wait': ('NA', 'NA', 'NA', 'Incomplete', 'Report-only'),
    'C-start': ('NA', 'NA', 'NA', 'Not run', 'On'),
}


def read(name):
    with (ROOT / name).open(newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            raise ValueError('wrong columns')
        return list(reader)


def grade(rows):
    """Check explicit exercise answers only, never real observations or commands."""
    if len(rows) != len(ANSWERS) or {r.get('case') for r in rows} != set(ANSWERS):
        raise ValueError('missing, duplicate, or unknown exercise case')
    packet = (ROOT / 'evidence-packet.md').read_text()
    packet_refs = set(re.findall(r'^\| ([ABC]-[A-Z0-9]+) \|', packet, re.M))
    packet_refs.update(re.findall(r'\*\*([ABC]-[A-Za-z-]+)(?:\*\*|\s|:)', packet))
    for row in rows:
        if set(row) != set(COLUMNS):
            raise ValueError('wrong columns')
        if tuple(row[k] for k in COLUMNS[1:6]) != ANSWERS[row['case']]:
            raise ValueError('unsupported decision for ' + row['case'])
        refs = row['evidence_refs'].split(';')
        if len(set(refs)) != len(refs) or not all(
                ref in packet_refs and ref[0] == row['case'][0] for ref in refs):
            raise ValueError('missing or unknown packet reference')
    return True


class MaterialChecks(unittest.TestCase):
    def setUp(self):
        self.solution = read('decisions-solution.csv')

    def test_complete_solution_and_empty_starter(self):
        self.assertTrue(grade(self.solution))
        starter = read('decisions-starter.csv')
        self.assertEqual([r['case'] for r in starter], list(ANSWERS))
        self.assertTrue(all(not r[k] for r in starter for k in COLUMNS[1:]))
        with self.assertRaises(ValueError):
            grade(starter)

    def test_false_acceptance_claims_are_rejected(self):
        mutations = [('A-base', 'gate_decision', 'Expand'),
                     ('A-missing', 'gate_decision', 'Expand'),
                     ('A-scope', 'gate_decision', 'Expand'),
                     ('B-1040', 'endpoint_reset', 'Yes'),
                     ('B-1100', 'endpoint_reset', 'Yes'),
                     ('B-wrong', 'assignment_restored', 'Yes'),
                     ('B-alternate', 'endpoint_reset', 'Yes'),
                     ('C-base', 'final_policy', 'Report-only'),
                     ('C-base', 'both_accounts_pass', 'Yes'),
                     ('C-reused', 'both_accounts_pass', 'Yes'),
                     ('C-audit-wait', 'both_accounts_pass', 'Yes'),
                     ('C-start', 'both_accounts_pass', 'Yes')]
        for case, key, value in mutations:
            rows = copy.deepcopy(self.solution)
            next(r for r in rows if r['case'] == case)[key] = value
            with self.subTest(case=case, field=key), self.assertRaises(ValueError):
                grade(rows)

    def test_missing_duplicate_and_unknown_evidence_rejected(self):
        for rows in (self.solution[:-1], self.solution + [self.solution[0]],
                     self.solution[:-1] + [self.solution[0]]):
            with self.assertRaises(ValueError):
                grade(rows)
        for value in ('', 'REAL-EVENT-NOT-SUPPLIED', 'A-S', 'B-P2', 'A-S1;A-S1'):
            rows = copy.deepcopy(self.solution)
            rows[0]['evidence_refs'] = value
            with self.assertRaises(ValueError):
                grade(rows)

    def test_packet_time_and_identity_distinctions_remain_visible(self):
        packet = (ROOT / 'evidence-packet.md').read_text()
        for excerpt in ('last check-in 08:43', 'credentials rejected',
                        'generated 10:22 (before removal)', 'K still `LabValue`',
                        'Restore attempt at 12:25 returned a save error',
                        "the apparent B tab used A's identity"):
            self.assertIn(excerpt, packet)
        solution = (ROOT / 'solution.md').read_text()
        self.assertIn('Not observed after removal', solution)
        self.assertIn('audit feed', packet)
        self.assertIn('Real tenant execution', solution)


if __name__ == '__main__':
    unittest.main(verbosity=2)
