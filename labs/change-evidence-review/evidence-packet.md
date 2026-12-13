# Evidence packet — OFFLINE_SIMULATION

Every time, alias, action, and observation below is invented. Times are UTC on
2026-10-19 unless stated. IDs are packet references, not service event identifiers.
The decision reviewer is **Change Reviewer**. For each base case, work only with
rows at or before the stated cutoff. Challenge overlays replace or add only
what they specify and are independent of one another.

## A · Lesson 38 · CHG-LAB-038 · gate review at 09:25

Policy `CA-LAB-Require-Compliant-Device`; protected workflow `Office 365`.
All rings are planned lab-only. R0 window 09:00–09:25. R1 and R2 have no current
start or test evidence. The acceptance checks are **Scope / Allow / Block /
Operational**. `Not run` = not attempted; `Waiting` = attempted but required
evidence isn't usable yet; `Fail` = current evidence contradicts a requirement;
`Pass` = the entire check is supported. For mixed missing and wrong outcomes in
one check, mark Fail and list remaining gaps. Expand only with four Pass results.

| Ref | Source | Supplied observation |
| --- | --- | --- |
| A-S1 | Group roster, 09:03 | `SG-LAB-R0-VALIDATION`: V1,V2; `SG-LAB-R1-PILOT`: P1–P4; `SG-LAB-R2-EXPANDED`: X1–X6. No overlap, no other members. |
| A-S2 | Saved policy, 09:04 | On; Office 365; require compliant device; R0 only; `SG-LAB-Emergency-Access` excluded; no other includes. |
| A-D1 | Device view, 09:12 | LAB-WIN-01 compliant at 09:06 check-in; matches both intended allow attempts. |
| A-D2 | Device view, 09:12 | LAB-WIN-02 noncompliant; last check-in 08:43. No current-gate device confirmation. |
| A-O1 | Reviewed evidence at 09:25 | No reported out-of-ring application; no other attempted scenarios. Not a substitute for any missing event. |

All four attempts are the same Office 365 workflow. The event match is by attempt
alias, persona, resource, device and time, not merely a tenant-wide success count.

| Ref | Attempt | Persona / device | User outcome | Matching sign-in evidence |
| --- | --- | --- | --- | --- |
| A-1 | 09:13 allow | V1 / LAB-WIN-01 | Opens | 09:13 overall success; named policy grant satisfied. |
| A-2 | 09:15 allow | V2 / LAB-WIN-01 | Opens | 09:15 overall success; named policy grant satisfied. |
| A-3 | 09:17 block | V1 / LAB-WIN-02 | Denied | 09:17 overall failure; named policy blocked on compliant-device grant. |
| A-4 | 09:19 block | V2 / LAB-WIN-02 | Denied | 09:19 overall failure; credentials rejected; named policy did not evaluate. |

**A-Clean (independent alternative R0):** replace A-D2 with a LAB-WIN-02
noncompliant check-in at 09:08 (view captured 09:12). Replace A-4's event with
matching 09:19 overall failure caused by the named compliant-device grant. All
four outcomes are explained; other evidence is unchanged.

**A-Missing:** start from A-Clean, keep A-4's denied experience but remove its
matching event (log not yet available). **A-Scope:** start from A-Clean, but
A-S1 shows V2 also in R1, and A-S2 no longer shows the emergency exclusion.

## B · Lesson 39 · CFG-LAB-039 · assignment rollback

Profile alias `CFG-LAB-Display`; intentionally separate from A's CA policy.
`Lab - Pilot Windows` contains LAB-WIN-01; `Lab - Expansion Windows` contains
LAB-WIN-02 only. The planned change was temporary targeting only: preserve the
profile, setting K (`LabValue` while applied), pilot assignment, filters and
exclusions. No broad targeting was authorized. The local starting observation on
LAB-WIN-02 was setting K=`BaselineValue`. These named values are fictional, not
Windows commands or product reset rules.

| Ref | Time | Source and observation |
| --- | --- | --- |
| B-P0 | 10:00 | Saved Properties: Pilot only; no All devices, exclusions, or filters. Profile and K recorded. |
| B-D0 | 10:02 | Pilot report Succeeded, check-in 09:58. Separate LAB-WIN-02 local side note at 10:01: K=`BaselineValue`. |
| B-P1 | 10:11 | Save at 10:10; reopened Properties shows Pilot + Expansion. Other fields unchanged. |
| B-D1 | 10:21 | Expansion report Succeeded with 10:19 check-in; separate 10:20 device observation K=`LabValue`. Preserve both middle-state records. |
| B-P2 | 10:31 | Save at 10:30; reopened Properties shows Pilot only, with same profile, K, exclusions and filters as B-P0. |
| B-R1 | 10:35 | Viewed assignment report generated 10:22 (before removal); Expansion row Succeeded, check-in 10:19. No post-removal report yet. |
| B-A1 | 10:36 | Audit extract shows 10:10 add and 10:30 remove for Expansion only, same profile and fictional operator. |
| B-R2 | 10:55 | Report generated 10:54: LAB-WIN-01 Succeeded, check-in 10:48. LAB-WIN-02 check-in 10:50 is confirmed separately; no expansion row in current assignment report. Membership review finds no alternate path to this profile. |
| B-K2 | 10:57 | Separate LAB-WIN-02 local observation: K still `LabValue`. No authorized settings remediation attempted. |

Review at **10:40**, then again at **11:00**. **B-Wrong** (10:40 overlay): B-P2
shows Expansion only after the save (Pilot was removed), and the remove audit
record agrees with that wrong delta. **B-Alternate** (11:00 overlay): replace
B-R2 with fresh evidence that LAB-WIN-02 remains targeted after its 10:50 check-in;
10:54 membership readback shows it is also in Pilot. Retain B-P2 unchanged.

## C · Lesson 40 · EA-LAB-040 · review at 12:45

Designated **different** lab-only policy `CA-LAB-Drill-Only`. The planned action
for each protected persona is Report-only → Off → Report-only, verifying each
saved state on reopening; **no other fields or policies are edited**. No actual
admin is disabled or blocked; no new enforced restriction, widened exclusion,
weakened authentication or borrowed administrator session is permitted. A plan
or exclusion alone proves neither independent authentication nor edit ability.

| Ref | Time | Source and observation |
| --- | --- | --- |
| C-P0 | 12:00 | Lab policy and owner verified; scope as approved, starting state Report-only. Ordinary admin signed out, prior windows closed; normal admin account unchanged. |
| C-A1 | 12:05 | Recovery-A: fresh independent session, own approved method available, correct identity and admin center confirmed. Matching fresh interactive event for A at 12:05, correct admin-center application; relevant enforced CA detail reviewed, no blocker. |
| C-A2 | 12:08–12:11 | A saved Off at 12:08 and reopened at 12:09 (Off); saved Report-only at 12:10 and reopened at 12:11 (Report-only). Audit links both events to A and the designated policy; no other fields changed. |
| C-C1 | 12:13 | A signed out; all private windows closed before B; ordinary admin still signed out. |
| C-B1 | 12:20 | Recovery-B: new independent session and own approved method; correct identity and admin center confirmed. Matching fresh interactive B event (12:20) for admin center; relevant enforced CA detail reviewed, no blocker. |
| C-B2 | 12:23–12:26 | Off save accepted 12:23; reopened Off at 12:24. Restore attempt at 12:25 returned a save error; reopened still Off at 12:26. Audit ties Off to B; no successful restore event. |
| C-F1 | 12:29 | Last verified state Off; B signed out and private windows closed. No later restoration evidence. |

**C-Clean** (independent alternative): replace C-B2 with verified Off at 12:24
and verified restored Report-only at 12:26 after accepted save at 12:25, with
both matching B audit events. C-F1 instead verifies Report-only at 12:29 and the
same closure. **C-Reused:** start from C-Clean, but replace C-C1/C-B1 with evidence
that A's session remained open; the apparent B tab used A's identity and the 12:20
B interactive event is absent. The two later audit events identify A, not B.
**C-Audit-Wait:** start from C-Clean; the audit feed has not yet shown B's restore
entry at cutoff, although saved Report-only readback still exists. **C-Start:**
replace C-P0's starting state with On; stop before exercising either account.
The subsequent rows are not eligible observations in that alternative.
