# Stage 01 — Tenant plan and scenario matrix (OFFLINE_SIMULATION)

North Lab is a fictional isolated training environment. Intended scope:
Pilot-A, Reader-X, disposable LAB-WIN-01 (Windows 11 lab image) and Notes Pilot
app (`Notes App`) protecting `Notes API`. Recovery-A/B target the separate
`Entra Admin Center` resource. Scope excludes all other devices/apps/users.

| Claim | Persona and starting condition | Expected outcome and route | Evidence needed to review |
| --- | --- | --- | --- |
| ALLOW | Pilot-A; LAB-WIN-01 managed and compliant; fresh interactive | Allow via app assignment, CA-PILOT satisfied and no competing block | Matching visible access and overall event; policy and device state |
| UNAUTH | Reader-X; same app; no direct or qualifying group assignment | Deny app access by APP-ASSIGN, not an assumed CA policy | App requirement and membership plus matching event with failure reason |
| DEVICE | Pilot-A; LAB-WIN-01 managed and noncompliant | Deny under enforced CA-PILOT | Device state with matching sign-in and enforced cause |
| RESTORE | Pilot-A; same device after remediation and evaluated compliant | Allow under same app route | Later matched fresh sign-in and evaluated device state; no stale reuse |
| RECOVERY | Recovery-A and B independently; admin-center resource | Each reaches required control without reusing ordinary session | Independent matching identity/event and bounded saved action/restoration, separately for A/B |

Exercise evidence replay: pick the claim, identify persona, app/resource, device,
interactive context and intended result, then match time and evidence ID using
stage 08. Do not perform a sign-in or device change. The planning document
asserts no real role, supported device, admin-center availability, or entitlement.
Fictional responsibility: Identity Owner for policy, Endpoint Owner for device,
App Owner for assignment, Recovery Custodian for protected route, Change Owner
for decisions. Actual authority and authorization are NOT OBSERVED.
