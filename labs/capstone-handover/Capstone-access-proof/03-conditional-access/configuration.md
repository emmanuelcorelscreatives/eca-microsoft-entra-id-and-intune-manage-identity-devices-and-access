# Stage 03 — Configuration register (OFFLINE_SIMULATION)

Seeded capture, 09:40 UTC; supplied state only, not a tenant inspection.

| Key | Record and state | Included scope, resource and control | Exclusions and owner |
| --- | --- | --- | --- |
| P1 | CA-PILOT, On | SG-Capstone (Pilot-A); Notes API; require compliant device | Protected route excluded from this policy; Identity Owner |
| P2 | CA-REPORT-DENY, Report-only | Reader-X; Notes API; proposed block | No additional exercise exclusion; Identity Owner |
| P3 | CA-MAINT, On in supplement 10:20 snapshot | SG-Capstone; Notes API; temporary entrance block | Scoped to pilot; Identity Owner. No evidence of removal. |
| A1 | APP-ASSIGN, assignment required Yes | Notes App / Notes API; SG-Capstone grants Pilot-A; Reader-X no direct/qualifying group path in supplied lookup | App Owner; distinct from an enforced CA block |
| E1 | EX-RECOVERY documented, not a test | P1 exclusion for protected aliases; admin center is not Notes API | Recovery Custodian; no universal exemption or recovery validation implied |

P3's 10:20 snapshot is later evidence; do not attribute it to a 09:50 event.
Report-only is evaluation, not enforcement. Match the actual evaluated control
and overall result before accepting a row. Scope or policy changes need separate
approval, not adjustment to force a test to pass.
