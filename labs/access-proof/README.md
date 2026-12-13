# One coherent offline access-proof lab

This is a **synthetic, defensive reasoning exercise**, not a tenant emulator or
an exported tenant configuration. All fixtures are invented. No credentials,
Microsoft Graph/PowerShell SDK, subscription, paid service, Windows VM, or
network connection is needed. Do not paste production exports into these files.

## Prerequisites and first run

- Python 3.9+ standard library and a terminal; no packages to install.
- Work in your own copy of this repository. Start at the repository root.
- Understand account enabled/disabled, group scope, enrollment versus ownership,
  compliance versus application protection, and report-only versus enforcement.
- This path is the default when tenant prerequisites or safe recovery are absent.

```sh
cd labs/access-proof
python3 -B access_lab.py
python3 -B -m unittest -v test_access_lab.py
```

On Windows use `py -3` instead of `python3`. First command prints 14 JSON records,
all with `evidence_type: OFFLINE_SIMULATION`; second runs 6 test methods and ends
`OK`. The matrix test contains 14 scenario subtests; input-validation test also
checks 10 malformed cases. No file or tenant state is changed by either command.

## Shared lab story and boundaries

Synthetic personas: Alex (pilot), Robin (restricted), Taylor (unassigned),
Recovery-A (independent recovery), Departed-A (offboarded), and Comparison-A
(outside the pilot).
LAB-WIN-01 is the corporate pilot; LAB-WIN-02 is the unassigned comparison device;
BYOD-01 is an unenrolled app-protection example. Use these aliases only, never
actual UPNs, device identifiers, access tokens or recovery codes.

Stages reuse the same evidence IDs and fixture snapshots:

| Stage / lessons | Work product | Expected check |
| --- | --- | --- |
| Tenant plan / 2–7 | Scope: Alex, LAB-WIN-01, pilot SharePoint; two independent recovery custodians; capability register | No live stage begins without prerequisites; C05 is simulation, not a verified recovery sign-in |
| Lifecycle / 8–13 | Alex onboarding and Departed-A offboarding request + observed/simulated record | C01 allows; C06 denies despite compliant device; group removal alone is not the whole offboarding procedure |
| CA / 14–19 | Separate Exchange block pilot from SharePoint compliance pilot | C03 is would-block, C04 shows another enforced block wins; C14 shows exclusion is per policy |
| Enrollment / 20–25 | LAB-WIN-01 enrolled; LAB-WIN-02 outside assignment; BYOD-01 unenrolled | Ownership label is not compliance; C12 is out of scope, not proof of compliance |
| Compliance / 26–31 | Compare C02, C08, C09, C10 | App protection is not device compliance; missing/stale evidence is not an observed allow/block |
| Apps/updates / 32–37 | Detection and update investigation below | Installation report does not establish user access or update completion |
| Recovery / 38–43 | Proposed block, independent recovery precheck, rollback record | C05 excludes one policy only; C11 disables one control only |
| Capstone / 44–49 | Case table + decision + recovery/handover pack | Every claim says simulated; retain unresolved live validation separately |

Each fixture is a **snapshot**, not a timeline. C01, C02 and C10 can be interpreted
as baseline, synthetic defect and synthetic remediation of LAB-WIN-01. Nothing
here instructs you to disable a real firewall or deliberately lock out an admin.
C03 and C04 use a synthetic SharePoint block to teach the same report-only
and overlap concepts as the original Exchange worksheet. Neither case claims
that an Exchange-targeted policy applies to SharePoint. C05/C11/C14 use a separate
admin-portal drill. C07 uses an assignment-required synthetic enterprise app.

## Explicit expected cases (answer key)

| Case | Changed input | Model decision | Reason / per-policy observation |
| --- | --- | --- | --- |
| C01 | Enabled, assigned, compliant | allow | compliant-device requirement satisfied |
| C02 | Confirmed noncompliant | deny | enforced compliance policy blocks |
| C03 | Restricted-persona block in report-only | allow | would-block only; no other blocks in fixture |
| C04 | Compliance satisfied plus another enforced block | deny | every applicable enforced policy matters |
| C05 | Recovery excluded from pilot | allow | pilot not applied; not proof all policies exclude recovery |
| C06 | Account disabled | deny | account-disabled regardless of compliance |
| C07 | No app assignment | deny | app-unassigned, independent of CA |
| C08 | App protected but unenrolled/noncompliant | deny | app protection cannot satisfy device grant |
| C09 | Unknown/stale compliance evidence | insufficient-evidence | do not infer a tenant outcome |
| C10 | Remediated to compliant | allow | scoped grant now satisfied |
| C11 | Pilot disabled after rollback | allow | pilot disabled, no other fixture blocks |
| C12 | Persona outside policy include | allow | policy not-applied, not a compliant-device success |
| C13 | Unknown compliance plus definite other block | deny | definite block is still known |
| C14 | Excluded from pilot but another block applies | deny | exclusion is not a global bypass |

`allow` means no modeled blocker remains, **not** that authentication actually
succeeded. `assigned` is an explicit app-assignment gate; C07 is the synthetic enterprise
app that requires it. It is not a universal rule for every Microsoft resource. Policy state `enabled`
is this model's label, not an API payload. Boolean scope is a pre-resolved snapshot,
not real group/dynamic membership evaluation. The model omits MFA/auth strengths,
sessions/tokens, platform support, service dependencies, licensing checks and
propagation. Unknown evidence intentionally returns a review state instead of
trying to predict Microsoft's handling of a real request.

## Exercises and solution checks

1. **Scope before enforcement (18–19).** Copy C03 in a personal scratch file;
   predict policy versus overall result before running `evaluate`. Change only
   the policy state to `enabled`. Expect `would-block/allow` to become `block/deny`.
   Keep the original case and an exact diff. Never enable a real policy from this
   synthetic evidence.
2. **Enrollment and compliance (24–31).** Compare C08 and C02. Name the independent
   app/device boundaries. For C09 request current device ID, last check-in, setting
   result and matching sign-in, not just a green screenshot. Change only compliance
   in a copy of C02 to `compliant`: expect allow. Disable that copied account:
   expect deny, proving remediation is not a universal access grant.
3. **App detection (36–37).** On paper, installed files contain
   `C:\ProgramData\LabStatusApp\installed.txt` with `lab-version-1`, while the
   detection rule checks `expected.txt`. Predict installed payload but detection
   failure; correct detection filename only. Record before/after as simulated,
   not an actual Intune status/error code. For updates, record pilot ring,
   assignment/exclusion, target build, deadline/restart plan and rollback owner;
   do not equate ring assignment with an installed build. Check actual build and
   report timestamp in any later authorized live test.
   Continue with the [seeded app-report investigation](../app-report-reconciliation/README.md)
   for a worked stale/pending/confirmed evidence sequence.
4. **Recovery (42–43).** C14 denies even with one exclusion. Identify the other
   blocker before proposing a narrow rollback. C11 proves only the modeled policy
   is disabled. Independent recovery sign-in and change audit would still be
   required live; an existing open admin tab does not prove recovery.
5. **Capstone (48–49).** Produce the record below for all 14 cases, include a
   rejected claim (“C03 proves enforcement” is false), and a handover decision
   `HOLD for live verification`. Run tests before and after exercises; do not edit
   the answer key to conceal a mismatch. Keep modified exercises separate from
   the baseline fixtures.

## Evidence and handover record

Copy one row per case into your private pack:

`Evidence ID | case ID | input/diff | expected policy result | model result |
source=OFFLINE_SIMULATION | limit | next verification owner`

Use E-OFF-01 … E-OFF-14, record Python version, command, fixture revision and output.
Do not populate the original tenant worksheets' *observed sign-in*, correlation ID,
or audit-event fields with simulated data. Use `NOT OBSERVED — offline only` there.
Keep configuration, evidence, decision, recovery and handover as separate records
using the existing lesson 48 templates. Assign review owner/date and record remaining
capability gaps. Cleanup is only removing your personal scratch copies; no tenant
objects exist to delete. Preserve originals and evidence for review.

## Optional later live track — not executed by this lab

Requires separately authorized isolated tenant, verified licenses/capabilities
(Conditional Access normally Entra ID P1 for in-scope users; other features may
require more), Intune entitlement, supported disposable devices/platforms,
least-privilege assigned roles, test-user app entitlements, separate recovery
custodians and verified independent recovery. Check current official documentation
for your subscription, role and platform instead of assuming these fixtures prove
support. If anything is missing, stay offline and mark that stage simulated.

Use existing lesson 2/3/5 capability/role/recovery worksheets and narrowly scoped
pilot groups/resources. Report-only first; approval, independent recovery,
exclusions and a rollback plan precede any enforcement. Never target all users,
all resources or production. App-protection platform/app prerequisites are separate
from Windows device compliance. Preserve disabled-account/session-revocation limits;
this lab makes no claim about revoking existing sessions. Live evidence would need
fresh sign-in/resource/policy details, device ID and check-in, UTC timestamps,
assignment state, audit trail and redacted observations. Stop on unexpected access
or failed independent recovery, use the approved rollback owner, recheck fresh
access, and retain the audit record. No live operation is part of this submission.
