# Stage 08 — Operating guide (OFFLINE_SIMULATION)

Scope: North Lab / Notes App / Notes API / LAB-WIN-01 / Pilot-A and Reader-X.
Use the [plan](../01-tenant-plan/plan.md), [lifecycle record](../02-identity/lifecycle.md),
and [configuration register](../03-conditional-access/configuration.md). Use the
[evidence index](evidence-index.csv) to locate alias-only packet entries.

| Responsibility | Owner / backup | Review trigger and destination |
| --- | --- | --- |
| Identity, scope and exceptions | Identity Owner / Deputy Identity Owner | Before proposed change or scope drift; P1–P3 and E1 |
| Device, app and update evidence | Endpoint Owner and App Owner / Deputy Endpoint and App Owners | Before a new gate or changed device/assignment; stages 04–06 |
| Sign-in/event reconciliation | Evidence Reviewer / Deputy Reviewer | At each change review; index and append-only revision trail |
| Recovery procedure | Recovery Custodian / Backup Custodian | Before added restriction, after staff or credential change; restricted route in stage 07 |
| Authorization and stop/revert | Change Owner / Deputy Change Owner | Before pilot, at any critical failure; decision record |

Roles and backups above are fictional responsibilities, not granted roles.
Eligibility/availability of Entra Conditional Access, Intune, the enterprise app,
platform, and minimum operator privileges are unconfirmed. Entitlement Owner
must inspect approved inventory and assignments before any future executed test.
No real shared workspace or approval reference is supplied.

For an access report, record attempt alias/time, target, device and screen result;
match the interactive event and inspect overall status before attributing to a
policy. Compare device timing, app assignment and exceptions. Route scope to
Identity Owner, device to Endpoint Owner, app authorization to App Owner. Keep
unredacted event data, actual contacts and recovery instructions out of shared
copies. Review again when the open recovery, restoration, app/update or authority
issues receive new evidence; no standing monitoring or follow-up execution claimed.
