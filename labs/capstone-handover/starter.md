# Review starter — all exercise findings OFFLINE_SIMULATION

Reviewer __; initial cutoff 2026-10-22 10:10 UTC; supplement cutoff 10:30 UTC.

1. Trace each initial matrix row to the register, scenario, index entry and JSON
   record. Record `expected | actual packet evidence | governing control |
   supported/open | reason | original ref | new ref | revision reason`.
2. Keep original I1–I4/R1 and initial claims; add S1/S2 only in the second review.
   Does S1 support a CA block, an app-assignment denial, both, or neither?
   Does S2 prove restored access because CA-PILOT is satisfied?
3. Complete a final matrix for ALLOW, UNAUTH, DEVICE, RESTORE, RECOVERY with
   separate expected and observed fields, device/context, refs and limits.
4. Review all six lifecycle connections. Separate keep/proposed removal/hold and
   distinguish proposed cleanup, actual save/readback and endpoint effects.
5. Complete the eight checks: inventory/authority; personas/lifecycle; independent
   recovery; policy interactions; device evidence; app/update reporting;
   change/revision trail; every final allow/block claim. For each write
   `supported-in-packet or Open | section | evidence/ref | owner | next gap`.
6. Write an operating handoff and decision with dependencies, owners/backups,
   first support checks, exception review, protected recovery pointer, licensing
   and role unknowns, monitoring/support/stop-and-revert ownership, and approval.
   Prioritize recovery and missing/contradicted access outcomes; reject immediate
   expansion. Could a later limited pilot be considered without fresh gates?

Failures to find deliberately: a well-formed file pointing to the wrong event;
a report-only result incorrectly called enforcing; device status standing in
for access; an old ordinary session called independent recovery; a satisfied
policy hiding another block; missing actual approval or entitlement.
