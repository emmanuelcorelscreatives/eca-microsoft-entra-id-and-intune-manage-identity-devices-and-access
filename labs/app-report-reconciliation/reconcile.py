"""Bounded synthetic app-evidence reasoning. Never invokes Windows or a tenant."""
import json
from pathlib import Path


def reconcile(case):
    """Return a teaching verdict from explicitly supplied evidence, not Intune logic."""
    required = {'id', 'device', 'assignment', 'payload_present', 'detection_filename',
                'report', 'report_is_current', 'device_test', 'device_test_is_current'}
    if set(case) != required:
        raise ValueError('case fields do not match the exercise schema')
    if not all(isinstance(case[k], str) and case[k] for k in ('id', 'device', 'detection_filename')):
        raise ValueError('labels must be nonempty strings')
    if case['assignment'] not in {'required-pilot', 'outside-pilot'}:
        raise ValueError('unsupported assignment')
    if case['report'] not in {'installed', 'failed', 'pending'}:
        raise ValueError('unsupported report state')
    if case['device_test'] not in {'opens', 'fails', 'not-observed'}:
        raise ValueError('unsupported app test')
    for k in ('payload_present', 'report_is_current', 'device_test_is_current'):
        if type(case[k]) is not bool:
            raise ValueError(k + ' must be boolean')
    if case['device_test'] == 'not-observed' and case['device_test_is_current']:
        raise ValueError('unobserved test cannot be current')

    # Deliberately fixed file contract for the fictional Lab Status App.
    detection_matches_payload = (case['payload_present'] and
                                 case['detection_filename'] == 'installed.txt')
    if case['assignment'] == 'outside-pilot':
        verdict, next_check = 'not-targeted', 'review-scope-no-expansion'
    elif not case['payload_present']:
        verdict, next_check = 'payload-not-evidenced', 'inspect-assignment-and-package-evidence'
    elif not detection_matches_payload:
        verdict, next_check = 'detection-mismatch', 'propose-filename-only-correction'
    elif not case['report_is_current'] or case['report'] == 'pending':
        verdict, next_check = 'await-current-report', 'request-new-evidence-no-reinstall'
    elif case['report'] != 'installed':
        verdict, next_check = 'report-device-conflict', 'inspect-app-specific-report-details'
    elif not case['device_test_is_current'] or case['device_test'] == 'not-observed':
        verdict, next_check = 'await-device-test', 'obtain-current-functional-evidence'
    elif case['device_test'] == 'fails':
        verdict, next_check = 'functional-failure', 'investigate-runtime-without-widening-scope'
    else:
        verdict, next_check = 'pilot-evidence-consistent', 'retain-pilot-and-review-separately'
    return {'id': case['id'], 'device': case['device'],
            'evidence_type': 'OFFLINE_SIMULATION',
            'detection_matches_payload': detection_matches_payload,
            'verdict': verdict, 'next_check': next_check,
            'wider_rollout': 'HOLD'}


def load_cases():
    return json.loads(Path(__file__).with_name('seeded-evidence.json').read_text())


if __name__ == '__main__':
    print(json.dumps([reconcile(c) for c in load_cases()], indent=2))
