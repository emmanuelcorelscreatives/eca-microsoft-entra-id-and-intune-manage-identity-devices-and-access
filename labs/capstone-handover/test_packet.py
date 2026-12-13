"""New bounded cross-file exercise checks. No service or device evaluator."""
import csv
import json
from pathlib import Path
import unittest

PACK = Path(__file__).parent / 'Capstone-access-proof'


def rows(name):
    with (PACK / '08-handover' / name).open(newline='') as f:
        return list(csv.DictReader(f))


def index_record(row):
    # Deliberately only the two bundled files; no arbitrary paths from an index.
    if row['path'] not in ('evidence-redacted/initial.json', 'evidence-redacted/supplement.json'):
        raise ValueError('not a supplied evidence file')
    records = json.loads((PACK / row['path']).read_text())
    matches = [r for r in records if r['id'] == row['entry_id']]
    if len(matches) != 1 or row['entry_id'] != row['evidence_id']:
        raise ValueError('unmatched evidence reference')
    return matches[0]


class CapstonePacketChecks(unittest.TestCase):
    def test_exact_nine_folder_structure(self):
        expected = {'01-tenant-plan','02-identity','03-conditional-access','04-devices',
                    '05-compliance','06-apps-and-reports','07-safe-changes',
                    '08-handover','evidence-redacted'}
        self.assertEqual({p.name for p in PACK.iterdir() if p.is_dir()}, expected)
        self.assertTrue(all(any((PACK / name).iterdir()) for name in expected))

    def test_complete_index_resolves_unique_supplied_records(self):
        entries = rows('evidence-index.csv')
        self.assertEqual([r['evidence_id'] for r in entries], ['I1','I2','I3','I4','R1','S1','S2'])
        for entry in entries:
            self.assertEqual(index_record(entry)['evidence_type'], 'OFFLINE_SIMULATION')
        matrix = rows('initial-matrix.csv')
        self.assertEqual([r['claim'] for r in matrix], ['ALLOW','UNAUTH','DEVICE','RESTORE','RECOVERY'])
        self.assertEqual([r['evidence_ref'] for r in matrix], ['I1','I2','I3','I4','R1'])

    def test_references_fail_closed(self):
        sample = rows('evidence-index.csv')[0]
        for patch in ({'path':'../outside.json'}, {'entry_id':'MISSING'},
                      {'evidence_id':'I2'}):
            bad = dict(sample, **patch)
            with self.assertRaises(ValueError):
                index_record(bad)

    def test_deliberate_false_claims_have_concrete_counterevidence(self):
        evidence = {r['evidence_id']:index_record(r) for r in rows('evidence-index.csv')}
        # These are seeded contradictions, not a universal acceptance algorithm.
        self.assertEqual(evidence['I2']['failure_reason'], 'credentials rejected')
        self.assertEqual(evidence['I2']['policy_results']['CA-REPORT-DENY'], 'not-evaluated')
        self.assertIsNone(evidence['I4']['sign_in'])
        self.assertEqual(evidence['R1']['session'], 'already-open')
        self.assertNotEqual(evidence['R1']['persona'], 'Recovery-A')
        self.assertIsNone(evidence['R1']['saved_action'])
        self.assertEqual(evidence['S1']['policy_results']['CA-REPORT-DENY'], 'report-only-would-block')
        self.assertIn('app assignment required', evidence['S1']['failure_reason'])
        self.assertEqual(evidence['S2']['policy_results']['CA-PILOT'], 'satisfied')
        self.assertEqual(evidence['S2']['policy_results']['CA-MAINT'], 'enforced-block')
        self.assertEqual(evidence['S2']['overall'], 'failure')
        self.assertEqual(evidence['S2']['screen'], 'denied')
        self.assertGreater(evidence['S2']['time_utc'], evidence['I4']['time_utc'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
