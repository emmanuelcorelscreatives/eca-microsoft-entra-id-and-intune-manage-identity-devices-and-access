# Microsoft Entra ID and Intune: Manage Identity, Devices and Access

Emmanuel Corels Academy

Designed for identity and endpoint administrators, this 14-hour course builds one coherent project in an authorized training tenant. You’ll move from tenant planning and identity lifecycle controls through Conditional Access, device enrollment, compliance, app deployment and safe recovery. Each practical stage ends with a verification challenge, so the final project shows not just what was configured, but why an access decision occurred. Bring basic familiarity with Microsoft 365, Windows devices and identity concepts. Live exercises depend on your tenant’s permissions, licenses and supported devices; where a required feature is unavailable, a clearly labeled simulation can support the concept exercise without being presented as live deployment evidence.

## Using these materials

Work through the modules in order. Each lesson page identifies its objective and supplied resources. Read setup instructions in each resource before running commands; examples can be lesson-specific rather than parts of one runnable application. Use an isolated practice environment and synthetic data, not production credentials or systems. Cloud and hosted-service exercises may incur charges; review prerequisites and cleanup instructions first.

Expected results in exercises are expectations, not a claim that a test was executed on your machine. Retain your observations and compare them with the stated checks.

## Coherent offline practice route (no tenant calls)

Start with the [offline access-proof lab](labs/access-proof/README.md): prerequisites,
one shared identity/device story, 14 expected positive/negative cases, exercises,
solution checks, and a capstone evidence handover. It uses only Python's standard
library and synthetic snapshots. All outputs are explicitly **OFFLINE_SIMULATION**;
passing local tests is not tenant deployment or live access verification. Use this
route whenever safe tenant prerequisites or independent recovery are unavailable.
The existing resources remain unchanged as original worksheets, not completed
records. Do not fill their observed-event fields with simulated outcomes.

Continue with the [offline app-report reconciliation lab](labs/app-report-reconciliation/README.md)
for lessons 36–37: work through a detection mismatch, stale and pending evidence,
and a one-device handover without deploying anything.

For lesson 33, use the independent [offline quality-update evidence lab](labs/quality-update-evidence/README.md)
to separate ring assignment from a newly installed quality update, restart state
and post-update function. Its simulated pilot decisions never authorize expansion.

The [cumulative download/file map](DOWNLOAD-MAP.json) lists the 60 unchanged
originals and all five Git-only offline lab sets; it is not a delivery receipt.

For lessons 38–40, complete the [offline change-evidence review](labs/change-evidence-review/README.md):
three separate source-aligned records, seeded observations, starter and worked
handoff. Scope reversal is not endpoint reset, and portal access is not recovery.

Assemble and review the [offline capstone handover packet](labs/capstone-handover/README.md)
for lessons 44–49: all eight stage outputs, a separate evidence index, conflicting
initial and later results, a review starter and a fully worked decision.

## Curriculum

### 1. Course Introduction and Landing-Page Video

- [1. Course Introduction and Landing-Page Video](modules/01/lessons/01-course-introduction-and-landing-page-video/README.md)

### 2. Tenant and test plan

- [2. Tenant inventory](modules/02/lessons/02-tenant-inventory/README.md)
- [3. Access roles](modules/02/lessons/03-access-roles/README.md)
- [4. Test accounts](modules/02/lessons/04-test-accounts/README.md)
- [5. Emergency access](modules/02/lessons/05-emergency-access/README.md)
- [6. Guided build: Tenant and test plan](modules/02/lessons/06-guided-build-tenant-and-test-plan/README.md)
- [7. Challenge and review: Tenant and test plan](modules/02/lessons/07-challenge-and-review-tenant-and-test-plan/README.md)

### 3. Identity lifecycle and authentication

- [8. User lifecycle](modules/03/lessons/08-user-lifecycle/README.md)
- [9. Groups](modules/03/lessons/09-groups/README.md)
- [10. Authentication methods](modules/03/lessons/10-authentication-methods/README.md)
- [11. Sign-in evidence](modules/03/lessons/11-sign-in-evidence/README.md)
- [12. Guided build: Identity lifecycle and authentication](modules/03/lessons/12-guided-build-identity-lifecycle-and-authentication/README.md)
- [13. Challenge and review: Identity lifecycle and authentication](modules/03/lessons/13-challenge-and-review-identity-lifecycle-and-authentication/README.md)

### 4. Conditional Access design

- [14. Policy scope](modules/04/lessons/14-policy-scope/README.md)
- [15. Report-only evaluation](modules/04/lessons/15-report-only-evaluation/README.md)
- [16. Exclusions](modules/04/lessons/16-exclusions/README.md)
- [17. Policy conflicts](modules/04/lessons/17-policy-conflicts/README.md)
- [18. Guided build: Conditional Access design](modules/04/lessons/18-guided-build-conditional-access-design/README.md)
- [19. Challenge and review: Conditional Access design](modules/04/lessons/19-challenge-and-review-conditional-access-design/README.md)

### 5. Device enrollment and ownership

- [20. Enrollment methods](modules/05/lessons/20-enrollment-methods/README.md)
- [21. Ownership](modules/05/lessons/21-ownership/README.md)
- [22. Profiles](modules/05/lessons/22-profiles/README.md)
- [23. Enrollment diagnostics](modules/05/lessons/23-enrollment-diagnostics/README.md)
- [24. Guided build: Device enrollment and ownership](modules/05/lessons/24-guided-build-device-enrollment-and-ownership/README.md)
- [25. Challenge and review: Device enrollment and ownership](modules/05/lessons/25-challenge-and-review-device-enrollment-and-ownership/README.md)

### 6. Compliance and application protection

- [26. Compliance rules](modules/06/lessons/26-compliance-rules/README.md)
- [27. Grace and remediation](modules/06/lessons/27-grace-and-remediation/README.md)
- [28. Application protection](modules/06/lessons/28-application-protection/README.md)
- [29. Access integration](modules/06/lessons/29-access-integration/README.md)
- [30. Guided build: Compliance and application protection](modules/06/lessons/30-guided-build-compliance-and-application-protection/README.md)
- [31. Challenge and review: Compliance and application protection](modules/06/lessons/31-challenge-and-review-compliance-and-application-protection/README.md)

### 7. Apps, updates and reporting

- [32. Application deployment](modules/07/lessons/32-application-deployment/README.md)
- [33. Update strategy](modules/07/lessons/33-update-strategy/README.md)
- [34. Reporting](modules/07/lessons/34-reporting/README.md)
- [35. Data handling](modules/07/lessons/35-data-handling/README.md)
- [36. Guided build: Apps, updates and reporting](modules/07/lessons/36-guided-build-apps-updates-and-reporting/README.md)
- [37. Challenge and review: Apps, updates and reporting](modules/07/lessons/37-challenge-and-review-apps-updates-and-reporting/README.md)

### 8. Safe changes and recovery

- [38. Staged rollout](modules/08/lessons/38-staged-rollout/README.md)
- [39. Rollback](modules/08/lessons/39-rollback/README.md)
- [40. Emergency exercise](modules/08/lessons/40-emergency-exercise/README.md)
- [41. Audit record](modules/08/lessons/41-audit-record/README.md)
- [42. Guided build: Safe changes and recovery](modules/08/lessons/42-guided-build-safe-changes-and-recovery/README.md)
- [43. Challenge and review: Safe changes and recovery](modules/08/lessons/43-challenge-and-review-safe-changes-and-recovery/README.md)

### 9. Capstone access proof

- [44. Scenario matrix](modules/09/lessons/44-scenario-matrix/README.md)
- [45. Lifecycle review](modules/09/lessons/45-lifecycle-review/README.md)
- [46. Handover](modules/09/lessons/46-handover/README.md)
- [47. Decision review](modules/09/lessons/47-decision-review/README.md)
- [48. Guided build: Capstone access proof](modules/09/lessons/48-guided-build-capstone-access-proof/README.md)
- [49. Challenge and review: Capstone access proof](modules/09/lessons/49-challenge-and-review-capstone-access-proof/README.md)
