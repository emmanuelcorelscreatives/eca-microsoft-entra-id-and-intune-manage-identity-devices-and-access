import copy
import unittest
from decide import decide, load_cases


class QualityUpdateTests(unittest.TestCase):
    def setUp(self):
        self.cases = load_cases()
        self.good = copy.deepcopy(self.cases[0])

    def test_independent_worked_answers(self):
        # Independent of the implementation: fixture order is intentional.
        answers = [
            ('one-device-evidence-consistent', 'PASSED', 'PASSED', 'PASSED'),
            ('after-history-missing-or-stale', 'PENDING', 'PENDING', 'HOLD'),
            ('no-new-quality-update', 'PENDING', 'PENDING', 'HOLD'),
            ('restart-pending', 'PENDING', 'PENDING', 'HOLD'),
            ('post-update-app-evidence-missing-or-stale', 'PASSED', 'PENDING', 'HOLD'),
            ('post-update-app-failed', 'PASSED', 'FAILED', 'HOLD'),
            ('baseline-missing-or-stale', 'PENDING', 'PENDING', 'HOLD'),
            ('after-history-missing-or-stale', 'PENDING', 'PENDING', 'HOLD'),
            ('invalid-evidence', 'NOT ASSESSED', 'NOT ASSESSED', 'HOLD'),
            ('scope-conflict', 'PENDING', 'PENDING', 'HOLD'),
            ('post-update-app-evidence-missing-or-stale', 'PASSED', 'PENDING', 'HOLD'),
            ('no-new-quality-update', 'PENDING', 'PENDING', 'HOLD'),
            ('ring-check-in-unconfirmed', 'PASSED', 'PASSED', 'HOLD'),
            ('one-device-evidence-consistent', 'PASSED', 'PASSED', 'PASSED'),
            ('ambiguous-quality-update', 'PENDING', 'PENDING', 'HOLD'),
            ('recheck-history-after-restart-state', 'PENDING', 'PENDING', 'HOLD'),
        ]
        self.assertEqual(len(self.cases), len(answers))
        self.assertEqual(len({c['id'] for c in self.cases}), len(answers))
        for c, expected in zip(self.cases, answers):
            with self.subTest(c=c['id']):
                r = decide(c)
                self.assertEqual((r['reason'], r['installation_check'], r['app_check'], r['pilot']), expected)
                self.assertEqual(r['evidence_valid'], c['id'] != 'Q09-wrong-device')
                self.assertEqual(r['evidence_type'], 'OFFLINE_SIMULATION')
                self.assertEqual(r['wider_assignment'], 'HOLD')

    def test_malformed_records_fail_closed(self):
        mutations = [
            lambda c: c.pop('baseline'),
            lambda c: c.update(unexpected=True),
            lambda c: c.update(start_at='2026-02-30T09:00:00Z'),
            lambda c: c.update(review_at=c['start_at']),
            lambda c: c['after'].update(entries='not-a-list'),
            lambda c: c['after']['entries'].append(c['after']['entries'][0]),
            lambda c: c['after']['entries'][1].update(installed_at='2026-10-15T10:29:00Z'),
            lambda c: c['app'].update(captured_at='2026-10-15T10:40:00Z'),
            lambda c: c['app'].update(captured_at='2026-10-15T10:25:00'),
            lambda c: c['app'].update(result='success'),
            lambda c: c['restart'].update(status='pending'),
            lambda c: c['restart'].update(completed_at='2026-10-15T10:20:00Z'),
            lambda c: c['targeting'].update(autopatch='false'),
            lambda c: c['targeting'].update(members=['LAB-WIN-01','LAB-WIN-01']),
            lambda c: c['targeting'].update(active_rings='LAB-WIN11-Quality-Pilot'),
            lambda c: c['baseline'].update(captured_at='2026-10-15T09:01:00Z'),
            lambda c: c['after']['entries'][1].update(kind='feature'),
            lambda c: c['after']['entries'][1].update(id=''),
        ]
        for mutation in mutations:
            c = copy.deepcopy(self.good)
            mutation(c)
            with self.subTest(mutation=mutation):
                r = decide(c)
                self.assertEqual(r['reason'], 'invalid-evidence')
                self.assertEqual(r['pilot'], 'HOLD')
        self.assertEqual(decide(None)['pilot'], 'HOLD')
        self.assertEqual(decide([])['pilot'], 'HOLD')

    def test_null_and_stale_snapshots_cannot_pass(self):
        for key in ('targeting', 'baseline', 'after', 'restart', 'app'):
            for value in (None, 'stale'):
                c = copy.deepcopy(self.good)
                if value is None:
                    c[key] = None
                else:
                    # Preserve validity while moving a whole capture out of the freshness window.
                    c[key]['captured_at'] = ('2026-10-15T08:00:00Z' if key == 'baseline'
                                               else '2026-10-15T09:59:00Z')
                    if key == 'after':
                        c[key]['entries'] = [c['baseline']['entries'][0]]
                    if key == 'restart':
                        c[key].update(status='pending', completed_at=None)
                with self.subTest(key=key, value=value):
                    r = decide(c)
                    self.assertTrue(r['evidence_valid'])
                    self.assertEqual(r['pilot'], 'HOLD')

    def test_scope_and_failed_checkin_hold(self):
        for key, value in [('autopatch', True), ('members', ['LAB-WIN-01','LAB-WIN-02']),
                           ('group','OTHER'), ('check_in','failed')]:
            c = copy.deepcopy(self.good)
            c['targeting'][key] = value
            self.assertEqual(decide(c)['pilot'], 'HOLD')

    def test_update_identity_and_order_are_required(self):
        for key in ('app','restart'):
            c = copy.deepcopy(self.good)
            c[key]['update_id'] = 'OTHER'
            self.assertEqual(decide(c)['pilot'], 'HOLD')
        c = copy.deepcopy(self.good)
        c['after']['entries'][0]['installed_at'] = '2026-09-18T10:00:00Z'
        self.assertEqual(decide(c)['reason'], 'history-baseline-not-reconciled')
        c = copy.deepcopy(self.good)
        c['restart']['completed_at'] = '2026-10-15T09:59:00Z'
        self.assertEqual(decide(c)['reason'], 'restart-does-not-follow-installation')

    def test_no_mutation_or_hidden_execution(self):
        for c in self.cases:
            before = copy.deepcopy(c)
            self.assertEqual(decide(c), decide(c))
            self.assertEqual(c, before)


if __name__ == '__main__':
    unittest.main(verbosity=2)
