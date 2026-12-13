# Independent offline lab: quality-update evidence, not ring assignment

**Lesson 33: Update strategy · 40–50 minutes · OFFLINE_SIMULATION**

Your task is to review a one-device Windows quality-update pilot and write its
pause decision. A ring controls update timing and restart behavior; a successful
ring check-in is **not** proof of a newly installed update. This is independent
of the Lab Status App deployment investigation in lessons 36–37.

## Setup and source alignment

Use a text editor and the supplied [seeded snapshots](seeded-snapshots.json).
No tenant, account, network, Windows commands or package installation is needed.
For optional checking use already-installed Python 3.9+ (standard library only).
From the repository root:

```sh
cd labs/quality-update-evidence
python3 -B decide.py
python3 -B -m unittest -v test_decide.py
```

The first command prints 16 synthetic decisions. The second runs 6 new test
methods, including all 16 worked cases, malformed input and missing/stale evidence
checks. Both only read the bundled JSON or in-memory copies and print output.
Do not run any Windows, PowerShell, installation, sync or restart commands.

This exercise follows lesson 33's saved sequence: one disposable group/device;
baseline Update history before the pilot; a single nonconflicting ring assignment;
check-in evidence; new quality-update history compared with baseline; required
restart completion; a separate post-update app observation; then pause before
expansion. The original [pilot record](../../modules/07/lessons/33-update-strategy/resources/01-pilot-update-record.txt)
and [simulated comparison](../../modules/07/lessons/33-update-strategy/resources/02-pilot-update-simulated-example.txt)
remain unchanged. Their example KB numbers are scenario text, not verified update
availability or downloads. This lab instead uses explicitly invented update labels.
A label, version or date here is not an instruction to find or install an update.

## Coherent fictional scenario and inputs

You are the change reviewer for the one-device `LAB-DISPOSABLE-WIN11` group.
It contains only disposable `LAB-WIN-01` (Windows 11, fictional 25H2 test image).
The only ring is `LAB-WIN11-Quality-Pilot`, with zero extra quality-update deferral;
other settings remain at the approved lab baseline. Zero deferral does not promise
immediate installation. There is no Autopatch management in the accepted seed;
if there were, an additional custom ring would require separate review rather
than being layered over that arrangement. No expansion is pre-authorized.

`TRAINING-Q-SEP` and `TRAINING-Q-OCT` are fictional quality-update identities,
not KB identifiers. Each case is a **self-contained snapshot**, not a series
of actions to execute. Q01 is the reference complete record:

| UTC date/time | Fictional observation |
| --- | --- |
| September 17, 10:00 | Existing `TRAINING-Q-SEP` installed. |
| October 15, 08:50 | Baseline history captured on LAB-WIN-01; only September entry. |
| October 15, 09:00 | One-device pilot starts. |
| October 15, 10:00 | New quality entry `TRAINING-Q-OCT` has this installation time. |
| October 15, 10:10 | Required restart completes. |
| October 15, 10:15 | Restart observation captured, tied to TRAINING-Q-OCT. |
| October 15, 10:20 | Ring targeting/check-in succeeded for the single device; post-restart history captured showing both entries. |
| October 15, 10:25 | Separate test-app observation: opens after restart, tied to TRAINING-Q-OCT. |
| October 15, 10:30 | Reviewer evaluates the record; wider assignment still HOLD. |

The date is 2026 throughout this invented case. The JSON includes all snapshots,
not just differences. `null` means **not observed**; it does not mean false or
success. An empty history list is an observed empty list, distinct from no history.
A missing field or malformed record is invalid, not a completed check.

### Evidence contract — deliberately conservative exercise rules

- All snapshots identify LAB-WIN-01; case labels are unique in the fixture.
- Timestamps use explicit UTC `YYYY-MM-DDTHH:MM:SSZ`. A copied display date in a
  real history UI is not necessarily an exact timestamp; don't invent precision
  to satisfy this exercise schema when recording a future real observation.
- Baseline capture must be at/before pilot start, within 30 minutes. Later evidence
  must be at/after pilot start, not in the future, and within 30 minutes of review.
  **30 minutes is this lab's evidence-freshness rule, not an Intune SLA, update
  deadline, or Microsoft acceptance rule.** A held record needs refreshed evidence,
  not a forced update or reinstall. Baseline is deliberately exempt from the
  later-evidence window, because it must precede the pilot.
- Ring assignment and check-in are separate fields. `assigned` is not `succeeded`;
  `failed` is an observed policy-check failure, not an update-installation failure.
- Baseline entries must reconcile unchanged in the after snapshot. Exactly one
  new `quality` entry must be absent from baseline and installed after pilot
  start, at/before its capture time. `other` entries (such as drivers) do not count.
  Multiple new quality entries require review rather than guessing which was tested.
- Restart evidence is tied to that update: `pending`, `complete` with a completion
  time after installation, or explicitly observed `not-required`. No completion
  time is allowed for pending/not-required. Absence is not proof no restart is needed.
- Require a history capture after completion (or after the no-restart-required
  observation), then a current app observation after that state. The app result
  is a separate check, never inferred from history or ring success.
- The model returns `PENDING` for insufficient installation evidence, `FAILED`
  only for an explicitly failed app check, and `NOT ASSESSED` for invalid inputs.
  It does not model update-install failures, supersedence, rollbacks or real policy
  evaluation. It emits one primary next-review reason, not a list of every defect.

## Learner exercises (answer before running the checker)

1. Write a review row for Q01: device/group/ring, baseline, new entry and time,
   restart evidence, after-history time, app evidence, installation/app checks,
   pilot decision, wider-assignment decision. Label it `OFFLINE_SIMULATION`.
2. Compare Q02, Q03 and Q04. Which establishes assignment, applied ring settings,
   or a candidate installation? Why can none close the pilot? Do not equate a
   request for sync with either download or installation.
3. Compare Q05, Q06, Q11 and Q16. Identify whether the missing evidence concerns
   function, ordering or post-restart installation confirmation. Propose only the
   next observation needed; do not change device scope, ring timing or updates.
4. Challenge Q07–Q10 and Q12–Q15. Find the baseline/freshness/identity/scope gap
   before accepting a green policy status. Explain why a second ring or an app
   pass on the wrong device cannot complete this pilot.
5. On paper copy Q01, replace app result with `fails`, and predict Q06. Next set
   `app` to `null`: predict Q05, **not** a failure. Omit `app` entirely: expect
   invalid evidence. Keep the original JSON unchanged; checker tests use copies.
6. Produce a handover record with one precise next evidence request for every
   HOLD. Reject the claim “Q03 policy succeeded, so Windows installed an update.”

## Worked decisions and next actions

All observations and results below are synthetic. Every row leaves wider
assignment **HOLD**, including a passed one-device pilot.

| Case | Installation / app / pilot | Evidence reason and worked next action |
| --- | --- | --- |
| Q01 | PASSED / PASSED / PASSED | Exactly one new quality entry, post-restart history, app opens, correct ring reached device. Retain evidence and pause; no expansion. |
| Q02 | PENDING / PENDING / HOLD | Assigned only, with no after/restart/app evidence. Obtain applied-ring and device observations; do not claim installation. |
| Q03 | PENDING / PENDING / HOLD | Ring succeeded, but after history contains only the old baseline. No new applicable update is evidenced; record pending, don't manufacture an install. |
| Q04 | PENDING / PENDING / HOLD | Candidate new history entry, but restart explicitly pending. Installation isn't called finished; request completion and new history/app observations. |
| Q05 | PASSED / PENDING / HOLD | Installation evidence complete, app not observed. Obtain separate post-update functional check. |
| Q06 | PASSED / FAILED / HOLD | Current app fails after completed installation/restart. Investigate function within the pilot; do not infer the update caused the failure solely from correlation. |
| Q07 | PENDING / PENDING / HOLD | Baseline unobserved. Seek a retained contemporaneous baseline; don't recreate one after the fact and claim it predates the pilot. If unavailable, document limitation/new authorized test window. |
| Q08 | PENDING / PENDING / HOLD | After-history capture is stale relative to review. Request a current history capture; do not alter the ring to make evidence fresh. |
| Q09 | NOT ASSESSED / NOT ASSESSED / HOLD | After history belongs to LAB-WIN-02. Reject mixed-device evidence and obtain the intended device's record. |
| Q10 | PENDING / PENDING / HOLD | Competing active rings. Refer targeting conflict to the approved owner; don't layer settings or enlarge the group. |
| Q11 | PASSED / PENDING / HOLD | App observation predates restart completion. Obtain a post-restart app observation. |
| Q12 | PENDING / PENDING / HOLD | Only an old quality entry plus a new driver (`other`). No new quality-update installation evidenced. |
| Q13 | PASSED / PASSED / HOLD | Device checks pass but ring is only assigned, not confirmed applied. Request current selected-device check-in evidence. |
| Q14 | PASSED / PASSED / PASSED | Explicit current no-restart-required observation, later history and app pass. Valid alternative to completing a required restart; not permission to skip one. |
| Q15 | PENDING / PENDING / HOLD | Two new quality entries; reviewed/tested update is ambiguous. Reconcile identities and evidence without choosing arbitrarily. |
| Q16 | PENDING / PENDING / HOLD | History captured before restart completion. Obtain a post-restart history observation, then a relevant app check. |

Suggested handover columns:

`case | source=OFFLINE_SIMULATION | device/group/ring | baseline/ref |
new-quality-entry/ref | restart/ref | app/ref | installation | function |
pilot | wider assignment=HOLD | evidence gap | next check | review owner`

## Not live acceptance

This exercise supplies fictional observations, not recordings of actual device
state. A simulated `PASSED` is not tenant or device acceptance, real installation,
security compliance, rollback safety, or approval to target another group. Never
copy it into the original record's live observed-result fields; use `NOT OBSERVED
— offline only` there. No live track is run here. Any later live test needs
separate authorization, applicable licensing, supported disposable devices,
respect for existing/Autopatch-managed policy, current documentation, approved
scope and actual before/after device evidence. Preserve actual displayed values
and their uncertainty. No credentials, account IDs or production exports belong
in these files. Cleanup here only means removing your personal scratch notes.
