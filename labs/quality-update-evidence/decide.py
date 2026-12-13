"""Evaluate a fictional lesson 33 record. Reads only the bundled JSON fixture."""
import json
import re
from datetime import datetime, timedelta
from pathlib import Path

FRESH = timedelta(minutes=30)  # Exercise evidence rule, not a product timeout.
DEVICE = 'LAB-WIN-01'
GROUP = 'LAB-DISPOSABLE-WIN11'
RING = 'LAB-WIN11-Quality-Pilot'


def fields(obj, names):
    if not isinstance(obj, dict) or set(obj) != set(names.split()):
        raise ValueError('missing or unexpected fields: ' + names)


def utc(value):
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', value):
        raise ValueError('expected explicit UTC timestamp')
    return datetime.strptime(value, '%Y-%m-%dT%H:%M:%SZ')


def label(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError('missing evidence label')
    return value


def capture(record, review):
    label(record['device'])
    if record['device'] != DEVICE:
        raise ValueError('evidence belongs to a different device')
    stamp = utc(record['captured_at'])
    if stamp > review:
        raise ValueError('future evidence capture')
    return stamp


def history(record, review):
    fields(record, 'device captured_at entries')
    stamp = capture(record, review)
    if not isinstance(record['entries'], list):
        raise ValueError('history entries must be a list')
    entries = {}
    for row in record['entries']:
        fields(row, 'id kind installed_at')
        key = label(row['id'])
        installed = utc(row['installed_at'])
        if row['kind'] not in ('quality', 'other') or key in entries or installed > stamp:
            raise ValueError('invalid, duplicate or future history entry')
        entries[key] = (row['kind'], installed)
    return stamp, entries


def _decision(case):
    fields(case, 'id start_at review_at targeting baseline after restart app')
    label(case['id'])
    start, review = utc(case['start_at']), utc(case['review_at'])
    if review <= start:
        raise ValueError('review must follow pilot start')
    targeting, baseline, after, restart, app = (case[k] for k in
        ('targeting', 'baseline', 'after', 'restart', 'app'))
    if targeting is not None:
        fields(targeting, 'device captured_at group members active_rings autopatch check_in')
        target_time = capture(targeting, review)
        for key in ('members', 'active_rings'):
            items = targeting[key]
            if not isinstance(items, list) or len({label(item) for item in items}) != len(items):
                raise ValueError('invalid scope list')
        label(targeting['group'])
        if type(targeting['autopatch']) is not bool or targeting['check_in'] not in ('assigned', 'succeeded', 'failed'):
            raise ValueError('invalid targeting evidence')
    if baseline is not None:
        before_time, before_entries = history(baseline, review)
        if before_time > start:
            raise ValueError('baseline after pilot start')
    if after is not None:
        after_time, after_entries = history(after, review)
    if restart is not None:
        fields(restart, 'device captured_at update_id status completed_at')
        restart_time = capture(restart, review)
        label(restart['update_id'])
        if restart['status'] not in ('pending', 'complete', 'not-required'):
            raise ValueError('invalid restart status')
        completed = None
        if restart['status'] == 'complete':
            completed = utc(restart['completed_at'])
            if completed > restart_time:
                raise ValueError('restart completion after capture')
        elif restart['completed_at'] is not None:
            raise ValueError('completion timestamp contradicts restart status')
    if app is not None:
        fields(app, 'device captured_at update_id result')
        app_time = capture(app, review)
        label(app['update_id'])
        if app['result'] not in ('opens', 'fails'):
            raise ValueError('invalid app result')

    def result(reason, installation='PENDING', functional='PENDING', update=None):
        return reason, installation, functional, update

    def fresh(stamp):
        return stamp >= start and review - stamp <= FRESH

    if targeting is None or not fresh(target_time):
        return result('targeting-missing-or-stale')
    if (targeting['group'] != GROUP or targeting['members'] != [DEVICE] or
            targeting['active_rings'] != [RING] or targeting['autopatch']):
        return result('scope-conflict')
    if targeting['check_in'] == 'failed':
        return result('ring-check-in-failed')
    ring_confirmed = targeting['check_in'] == 'succeeded'
    if baseline is None or start - before_time > FRESH:
        return result('baseline-missing-or-stale')
    if after is None or not fresh(after_time) or after_time <= before_time:
        return result('after-history-missing-or-stale')
    if any(after_entries.get(key) != value for key, value in before_entries.items()):
        return result('history-baseline-not-reconciled')
    candidates = [(key, installed) for key, (kind, installed) in after_entries.items()
                  if kind == 'quality' and key not in before_entries and start < installed <= after_time]
    if len(candidates) != 1:
        return result('no-new-quality-update' if not candidates else 'ambiguous-quality-update')
    update, installed = candidates[0]
    if restart is None or not fresh(restart_time) or restart_time < installed or restart['update_id'] != update:
        return result('restart-evidence-missing-or-stale', update=update)
    if restart['status'] == 'pending':
        return result('restart-pending', update=update)
    if completed is not None and completed <= installed:
        return result('restart-does-not-follow-installation', update=update)
    ready_at = completed if completed is not None else restart_time
    if after_time < ready_at:
        return result('recheck-history-after-restart-state', update=update)
    if app is None or not fresh(app_time) or app_time <= ready_at or app['update_id'] != update:
        return result('post-update-app-evidence-missing-or-stale', 'PASSED', update=update)
    if app['result'] == 'fails':
        return result('post-update-app-failed', 'PASSED', 'FAILED', update)
    if not ring_confirmed:
        return result('ring-check-in-unconfirmed', 'PASSED', 'PASSED', update)
    return result('one-device-evidence-consistent', 'PASSED', 'PASSED', update)


def decide(case):
    """Malformed evidence never yields a passing pilot. Null snapshots mean unobserved."""
    try:
        reason, install, app, update = _decision(case)
        valid = True
    except (ValueError, TypeError):
        reason, install, app, update = 'invalid-evidence', 'NOT ASSESSED', 'NOT ASSESSED', None
        valid = False
    case_id = case.get('id') if isinstance(case, dict) else None
    return {'case': case_id if isinstance(case_id, str) else None,
            'evidence_type': 'OFFLINE_SIMULATION', 'evidence_valid': valid,
            'reason': reason, 'update': update, 'installation_check': install,
            'app_check': app, 'pilot': 'PASSED' if reason == 'one-device-evidence-consistent' else 'HOLD',
            'wider_assignment': 'HOLD'}


def load_cases():
    return json.loads(Path(__file__).with_name('seeded-snapshots.json').read_text())


if __name__ == '__main__':
    print(json.dumps([decide(case) for case in load_cases()], indent=2))
