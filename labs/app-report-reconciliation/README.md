# Offline lab: reconcile an app report with device evidence

**Lessons 36–37 · 30–40 minutes · OFFLINE_SIMULATION**

You own the one-device **Lab Status App** pilot. The app-specific report shows
failure, but the device observation says the payload is present and the smoke
test passed. Decide whether to correct detection, wait for current evidence, or
investigate another cause. Do not change assignment to make the report look green.

## Setup

Use the supplied [synthetic evidence](seeded-evidence.json) and a text editor.
The whole exercise works on paper. To check your decisions with the model, use
an already installed Python 3.9+ (standard library only). From the repo root:

```sh
cd labs/app-report-reconciliation
python3 -B reconcile.py
python3 -B -m unittest -v test_reconcile.py
```

Expect 10 JSON records labeled `OFFLINE_SIMULATION` and 6 passing test methods.
No package installs, network, credentials, actual tenant, Windows device or
Windows commands are needed. The model reads the fixture and prints to stdout;
it does not package, deploy, inspect, sync or test a real app.

## Seeded investigation

`LAB-WIN-01` is the only member of the required device pilot. Comparison device
`LAB-WIN-02` deliberately has no assignment. The synthetic package contract is
one marker file, `installed.txt`, with value `lab-version-1`, plus a separate
simulated smoke-test observation. A marker is payload evidence within this lab,
not proof of functionality or entitlement. Assume `expected.txt` is absent;
folder location, package version, assignment intent and app identity do not
change during the walkthrough.

Use the table as the fictional source chronology. Every row refers to the same
app and version. Times are invented UTC times on one training day; no timeout or
Intune processing guarantee is implied. `report_is_current` means the supplied
report reflects the governing configuration and selected device; `device_test_is_current`
means a smoke-test observation relevant to that snapshot. A sync request by itself
establishes neither. The fixture supplies these flags rather than calculating them
from real logs.

| Snapshot | Review time | Evidence supplied |
| --- | --- | --- |
| A01 | 09:10 | Correct required scope. Report failed at 09:07 with rule `expected.txt`. At 09:09 the lab marker is present and the synthetic smoke test opens. |
| A02 | 09:20 | Detection filename corrected at 09:15; sync requested at 09:17. Last available report is still the 09:07 failure. Device observation at 09:19 still shows the marker and smoke-test pass. |
| A03 | 09:30 | New 09:26 device-specific report for the corrected configuration says pending; 09:29 device observation still shows the marker and smoke-test pass. |
| A04 | 09:50 | 09:44 report says installed under the corrected rule; 09:48 device observation confirms marker and smoke-test pass. |
| A05 | 09:50 | Comparison device outside pilot; no marker or current test. The noncurrent pending placeholder is not evidence of assignment. |

A06–A10 are **independent challenge snapshots**, not later events in that
chronology. They hold scope and rule fixed while changing current report status,
payload presence or smoke-test evidence. Treat `payload_present: false` as no
confirmed marker in the provided snapshot, not definitive proof of never installed.

## Learner tasks

1. Before running the model, fill a row for each case: `case | device | actual
   assignment | marker/rule comparison | report and freshness | device test and
   freshness | verdict | next check | wider rollout`. Label it `OFFLINE_SIMULATION`.
2. From A01 propose the smallest correction. Name what must stay unchanged and
   what confirmation you need. Explain why A02 and A03 are different evidence
   states even though neither authorizes a success claim.
3. For A04 decide what you can sign off for the pilot. Use A05 as a scope control,
   not a reason to add it. For A06–A10 identify the missing or conflicting evidence.
4. Run the optional checker, compare with the worked decisions, and record one
   claim you rejected. Keep the original fixture unchanged. For a narrow-change
   exercise copy A01 on paper, change the filename and mark the old report stale;
   expect `await-current-report`. Changing the filename alone cannot refresh it.

## Worked decision record

| Case | Marker matches detection? | Verdict | Next check or decision |
| --- | --- | --- | --- |
| A01 | No | `detection-mismatch` | Propose correcting `expected.txt` to `installed.txt` only. Preserve before/after evidence and keep the required group, package and device fixed. The failed report does not prove the payload never ran. |
| A02 | Yes | `await-current-report` | Old failure predates correction; request fresh selected-app/device evidence. Do not redeploy solely because a sync was requested. |
| A03 | Yes | `await-current-report` | Report is current but pending; retain the pending state and check for a terminal observation. |
| A04 | Yes | `pilot-evidence-consistent` | Record a simulated one-device evidence pass. Preserve this pilot scope; review expansion separately. |
| A05 | No | `not-targeted` | Confirm the comparison device stays outside scope; no troubleshooting by broadening assignment. |
| A06 | Yes | `report-device-conflict` | Current failure and positive device evidence conflict. Compare app identity/version, device, report detail and times before any change. |
| A07 | Yes | `functional-failure` | Installed report is not a functional pass. Investigate the failed smoke test without expanding scope. |
| A08 | No | `payload-not-evidenced` | Check selected-device assignment and package evidence first; a filename correction cannot supply a missing marker. |
| A09 | Yes | `await-device-test` | Current installed report alone is insufficient. Obtain functional evidence. |
| A10 | Yes | `await-device-test` | Old smoke-test pass is not sufficient for the current snapshot. Repeat the relevant test in the exercise record as an expected next action, not an observed result. |

**Decision:** HOLD wider rollout in all cases. Reject “installed status proves
functional success” (A07/A09) and “the sync proves a new report exists” (A02).
A04 supports consistency for the simulated app pilot only. It does not prove
update-ring completion, device compliance, Conditional Access, or tenant readiness.
The evaluator surfaces one next action by precedence; it is not an Intune status
engine or a diagnosis for arbitrary packages, platforms, or detection rule types.

## Handover and live-track boundary

Attach a redacted alias-only table and record the fixture revision, decision
owner, hold reason, and the evidence that would close the issue. Use this record
alongside the existing [access-proof lab](../access-proof/README.md), not in place
of access evidence. The original lesson 36 package and investigation worksheets
and lesson 37 reconciliation worksheet are unchanged, optional later live-track
materials. Do not run the Windows commands for this lab or paste fixture results
into live observation fields: use `NOT OBSERVED — offline only`. Actual reporting,
sync, installation and functional checks would need a separately authorized tenant,
licensed test setup and disposable devices. None is exercised here.
