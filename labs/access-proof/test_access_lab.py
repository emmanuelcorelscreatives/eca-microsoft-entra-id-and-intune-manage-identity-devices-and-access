import copy
import unittest
from access_lab import evaluate, load_cases


class AccessProofTests(unittest.TestCase):
    def setUp(self):
        self.cases = {c['id']: c for c in load_cases()}
        self.base = copy.deepcopy(self.cases['C01-baseline'])

    def test_expected_matrix(self):
        # Independent answer key: decision, reasons, and ordered policy outcomes.
        expected = [
            ('allow', [], ['satisfied']),
            ('deny', ['policy:CA-Pilot-SharePoint'], ['block']),
            ('allow', [], ['would-block']),
            ('deny', ['policy:CA-Restricted-SharePoint'], ['satisfied', 'block']),
            ('allow', [], ['not-applied']),
            ('deny', ['account-disabled'], ['satisfied']),
            ('deny', ['app-unassigned'], []),
            ('deny', ['policy:CA-Pilot-SharePoint'], ['block']),
            ('insufficient-evidence', ['unknown-compliance:CA-Pilot-SharePoint'], ['insufficient-evidence']),
            ('allow', [], ['satisfied']),
            ('allow', [], ['disabled']),
            ('allow', [], ['not-applied']),
            ('deny', ['policy:CA-Block'], ['insufficient-evidence', 'block']),
            ('deny', ['policy:CA-Other-Block'], ['not-applied', 'block']),
        ]
        self.assertEqual(len(self.cases), len(expected))
        for case, answer in zip(self.cases.values(), expected):
            with self.subTest(case=case['id']):
                result = evaluate(case)
                for key in ('id', 'persona', 'device_label', 'resource'):
                    self.assertEqual(result[key], case[key])
                self.assertEqual(result['evidence_type'], 'OFFLINE_SIMULATION')
                self.assertEqual((result['decision'], result['reasons'],
                                  [p['result'] for p in result['policy_results']]), answer)

    def test_pure_repeatable_evaluation(self):
        before = copy.deepcopy(self.base)
        self.assertEqual(evaluate(self.base), evaluate(self.base))
        self.assertEqual(before, self.base)

    def test_report_only_does_not_remove_other_blocks(self):
        c = copy.deepcopy(self.cases['C03-report-only'])
        c['assigned'] = False
        self.assertEqual(evaluate(c)['decision'], 'deny')
        self.assertEqual(evaluate(c)['reasons'], ['app-unassigned'])

    def test_unknown_report_only_is_not_enforcement(self):
        c = copy.deepcopy(self.cases['C03-report-only'])
        c['device']['compliance'] = 'unknown'
        c['policies'][0]['control'] = 'require-compliant'
        r = evaluate(c)
        self.assertEqual(r['decision'], 'allow')
        self.assertEqual(r['policy_results'][0]['result'], 'would-insufficient-evidence')

    def test_invalid_inputs_rejected(self):
        mutations = [
            lambda c: c.pop('assigned'),
            lambda c: c.update(account_enabled='false'),
            lambda c: c.update(assigned=1),
            lambda c: c['device'].update(compliance='pending'),
            lambda c: c['device'].update(enrolled=False),
            lambda c: c['device'].update(app_protected='yes'),
            lambda c: c['policies'][0].update(state='on'),
            lambda c: c['policies'][0].update(control='bypass'),
            lambda c: c['policies'][0].update(excluded='false'),
            lambda c: c['policies'].append(copy.deepcopy(c['policies'][0])),
        ]
        for mutate in mutations:
            with self.subTest(mutation=mutate):
                c = copy.deepcopy(self.base)
                mutate(c)
                with self.assertRaises(ValueError):
                    evaluate(c)

    def test_compliance_repair_is_narrow(self):
        c = copy.deepcopy(self.cases['C02-noncompliant'])
        c['device']['compliance'] = 'compliant'
        self.assertEqual(evaluate(c)['decision'], 'allow')
        c['account_enabled'] = False
        self.assertEqual(evaluate(c)['decision'], 'deny')


if __name__ == '__main__':
    unittest.main(verbosity=2)
