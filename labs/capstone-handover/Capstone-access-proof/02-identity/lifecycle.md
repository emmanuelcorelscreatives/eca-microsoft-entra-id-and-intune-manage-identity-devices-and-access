# Stage 02 — Lifecycle disposition (OFFLINE_SIMULATION)

Snapshot as at 09:35 UTC. These are purpose decisions, not completed changes.

| Ref | Connection in supplied inventory | Purpose and disposition | Owner and closure evidence |
| --- | --- | --- | --- |
| LC1 | Pilot-A → SG-Capstone → Notes App | KEEP; final allow/device/restoration review depends on it | Identity Owner retains exact route; app register A1 |
| LC2 | Reader-X → no qualifying Notes App connection | KEEP unchanged as the negative comparison | App Owner checks direct and effective group assignment separately; A1 |
| LC3 | Trial-A → SG-Install-Old; SG-Install-Old → Lab Status App | PROPOSE REMOVE these two connections; finished install pilot, distinct app from Notes | App Owner and Identity Owner review alternate paths and approval; no action or after-state supplied |
| LC4 | LAB-WIN-01 → Lab Baseline profile | KEEP; final access device still uses this target | Endpoint Owner; stage 04 |
| LC5 | Trial-A → Legacy-Audit-Readers | HOLD; ownership/dependency unknown, quiet history not enough | Identity Owner obtains purpose/source/owner; no changes |
| LC6 | Recovery-A/B → protected route | KEEP unchanged and out of ordinary cleanup | Recovery Custodian; no credential or identity mapping here |

Removing an Intune app assignment would not itself establish uninstallation;
removing membership would not show every other access path is gone. Preserve
before/after evidence if a separately authorized future change occurs. Actual
approval, save, after-state, endpoint state and permissions: NOT OBSERVED.
