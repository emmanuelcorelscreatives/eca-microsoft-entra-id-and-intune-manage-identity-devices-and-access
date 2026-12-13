# Worked decisions and handoff — OFFLINE_SIMULATION

These answers evaluate packet observations only. Reviewer: **Change Reviewer**.
Real tenant execution, acceptance and endpoint state are **NOT OBSERVED**.

## A · CHG-LAB-038 · 09:25 UTC

| Check | Finding | Evidence and reasoning |
| --- | --- | --- |
| Scope | Pass | A-S1/A-S2 (09:03/09:04): two planned validation personas, no overlap or later-ring targeting, approved resource/grant and emergency exclusion. |
| Allow | Pass | A-1/A-2 (09:13/09:15) and A-D1 (09:06 check-in): 2/2 user-visible opens with overall success and satisfied grant. |
| Block | Fail | A-3 (09:17) has the named grant denial; A-4 (09:19) is a credential rejection, not policy enforcement. 1/2 *sign-in observations* show the required cause; that one still lacks current device corroboration. Four events match attempts, but four matched events are not four qualifying results. |
| Operational | Fail | Wrong-cause outcome at A-4 violates the expected scenario; A-D2 (08:43) is outside the window and remains a separate Waiting item. A-O1 and clean scope cannot compensate. |

**Pause**, keep current scope. Identity test owner resolves the rejected-credential
scenario via the approved process; device evidence owner obtains a current
noncompliant observation. Require a clean same-window retest, with each user
experience, overall event, policy result and device matched. Never lower the bar
because R1 is scheduled. R1/R2 checks are Not run; default Pause.

| Gate plan | Cumulative includes; exclusion always retained | Planned gate counts (not outcomes) |
| --- | --- | --- |
| R0 | R0 only | 2 personas; 2 allow + 2 block, all 4 events |
| R1 | R0 + R1 only after R0 Expand | 4 R1 personas; 4 allow + 2 block, all 6 events |
| R2 | R0 + R1 + R2 only after R1 Expand | 6 R2 personas; 6 allow + 2 block, all 8 events |

All gates require fresh device evidence and zero unexplained outcomes; retained
rings are not counted as additional new-ring personas. No identity overlaps.

- **A-Clean:** four Pass; 2/2 allows, 2/2 named-policy blocks, 4/4 matching events,
  current devices. **Expand** in the simulated worksheet means R1 may be planned
  for separate approval; it is not evidence R1 ran or permission to edit a policy.
- **A-Missing:** scope/allow Pass, block/operations Waiting: 3/4 matching events.
  Do not count A-4's user denial without attribution. **Pause** pending the event
  and a review of current evidence; don't fabricate it.
- **A-Scope:** scope Fail (overlap and missing exclusion); operational Fail
  (exclusion absent; independence of scope compromised). Even apparently correct
  test outcomes cannot grant Expand. **Pause** and refer to authorized scope
  owner for review and new acceptance evidence; no student edit.

## B · CFG-LAB-039 · 10:40 then 11:00 UTC

B-P0 → B-P1 → B-P2 proves **Pilot only → Pilot + Expansion → Pilot only**.
Properties reopened at 10:11 and 10:31, separately from saves at 10:10/10:30.
Same profile and setting; no change to broad targeting, exclusions or filters.
Keep B-D0/D1 and B-R1: the middle-state evidence cannot be recreated from the
final view. Reason: end the approved temporary scope, not a finding of product
failure. B-A1 corroborates actor/change/times, not device state.

| Claim | 10:40 | 11:00 |
| --- | --- | --- |
| Saved assignment restored | Verified in packet (B-P0/P2, B-A1). | Same. |
| Pilot remains healthy after removal | Waiting for newer post-removal evidence; B-D0 is baseline. | B-R2 supports Succeeded at 10:48 on intended pilot device. |
| Expansion targeting / check-in | Unconfirmed after save. B-R1's 10:22 generation and 10:19 check-in predate removal. Retain; do not re-add/remove based on this row. | B-R2: checked in at 10:50, fresh report lacks row, no alternate membership path found; supports intended targeting outcome in conjunction with B-P2, not a settings readback. |
| Endpoint K returned to baseline | Not observed after removal. | **Not restored** in packet: B-D0 shows BaselineValue, B-K2 shows LabValue. Separate claim, distinct from restored assignment. |

**B-Wrong:** saved scope not restored: wrong group removed despite smaller scope.
Preserve mismatch/audit and escalate for authorized correction against B-P0; do
not mark rollback complete. **B-Alternate:** saved group list restored, but
expansion device remains effectively in scope through Pilot membership. Hold
that device-targeting claim, refer membership evidence to profile owner; do not
remove the Pilot assignment to clear a report. B-K2 still shows K not restored.
In the base case, hand any setting-remediation requirement to the endpoint owner
as a separate bounded request; do not infer a universal reset or change K here.

## C · EA-LAB-040 · 12:45 UTC

Starting state Report-only on the separate lab-only policy (C-P0). Normal admin
session closed, not disabled. Both original fresh interactive events match the
intended identity/time/application, with relevant enforced policy details
reviewed. A signed out and all private windows closed before B (C-C1); B closed
out at 12:29 (C-F1).

| Persona | Authentication | Saved administrative action | Outcome |
| --- | --- | --- | --- |
| Recovery-A | Independently verified in packet at 12:05 (C-A1). | Off 12:08 / reopened 12:09; Report-only 12:10 / reopened 12:11. Both audit matches (C-A2). | Passed in simulation. |
| Recovery-B | Independently verified in packet at 12:20 (C-B1). | Off 12:23 / reopened 12:24; restore error 12:25, still Off 12:26, audit only confirms Off (C-B2). | Failed restoration step; overall exercise incomplete. |

Final verified state **Off** (C-F1), not the intended state. Stop the drill;
notify authorized recovery owner using protected procedures to review restoration
and audit. Do not restart the exercise, substitute the prior administrator
session as B's proof, or weaken an exclusion/authentication control. Keep each
account's evidence separate.

- **C-Clean:** both independently pass from separate fresh sessions; both
  Off and restore readbacks/audits match; final verified Report-only. This is
  only a simulated result for the bounded test, not real recovery assurance.
- **C-Reused:** earlier A result can stand; B independence and action are not
  established. Wrong identity plus missing B event means no B pass, even if
  the final policy state is restored. Cancel further steps and request a fresh
  independently authenticated review through the authorized recovery owner.
- **C-Audit-Wait:** restoration is visible in saved readback. Audit corroboration
  is Waiting; B's evidence review remains incomplete, not a failed save.
  Request the matching event without replaying the action solely to create logs.
- **C-Start:** ineligible enforced starting state. **Do not proceed**. Both
  account tests Not run in this alternative, no state change authorized.

## Handoff ready for the next reviewer

| Change / cutoff UTC | Supported / not supported | Next check and accountable role |
| --- | --- | --- |
| CHG-LAB-038 / 09:25 | Scope + positive tests supported; A-4 wrong cause and A-D2 stale; no expansion. | Identity test owner + device evidence owner obtain clean current same-window retest; Change Reviewer reassesses gate. |
| CFG-LAB-039 / 11:00 | Scope restored; B-R2 supports reported targeting, B-K2 refutes endpoint reset. | Profile owner preserves before/expanded/restored chain; endpoint owner assesses whether separate remediation is needed. |
| EA-LAB-040 / 12:45 | A passes; B authenticated but restore failed; final Off. No two-account acceptance. | Authorized recovery owner receives protected escalation and verifies actual restoration before any further authorized test; no bypass. |

Use packet references only. A real secure record would hold approved event
references and identity mappings in access-controlled storage; a shareable copy
would use aliases, redacted outcomes and authorized evidence routing. Do not
collect passwords, key/passkey details, recovery codes or authentication prompts
in either record. This handoff requests evidence and review, not operational
execution, and claims no live change or verification.
