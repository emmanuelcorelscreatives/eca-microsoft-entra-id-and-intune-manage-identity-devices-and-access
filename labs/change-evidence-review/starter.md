# Starter record — OFFLINE_SIMULATION

Use only the [evidence packet](evidence-packet.md). Add references, time and
reason to every finding. Leave real tenant evidence **NOT OBSERVED**. Do not
invent a missing event. Use the decision owner and cutoff in the packet.

## A · Rollout gate

| Check | Required result | Evidence and time | Finding and reason |
| --- | --- | --- | --- |
| Scope | | | |
| Allow | | | |
| Block | | | |
| Operational | | | |

Record counts: qualifying allows __/2; qualifying blocks __/2; matching events
__/4. For an event with the wrong cause, explain why it may match the attempt
but does not qualify. Separate sign-in result from device freshness. Decision
(Expand/Pause), owner/time and precise retest: __. Provide R1 and R2 planned
cumulative includes, persona counts and thresholds, with status at cutoff.
Repeat the decision for A-Clean, A-Missing and A-Scope; what action is *not*
authorized by any of them?

## B · Controlled assignment reversal

Record the profile, before/expanded/restored scope with save and readback times,
unchanged fields, reason for rollback, pilot/expansion status and check-in times,
and audit support. Distinguish observation from suspected cause.

| Claim | At 10:40: status and evidence | At 11:00: status and evidence |
| --- | --- | --- |
| Saved assignment restored exactly | | |
| Pilot device report current after rollback | | |
| Expansion device checked in after rollback; targeting evidence | | |
| Expansion device setting returned to baseline | | |

What does the stale row show? What does the later missing row not prove? For
B-Wrong and B-Alternate, which parts of the claim can still stand? Assign the
next check; no profile deletion, additional targeting or device remediation.

## C · Independent recovery exercise

| Claim | Recovery-A: result, time and refs | Recovery-B: result, time and refs |
| --- | --- | --- |
| Independent fresh sign-in and correct identity | | |
| Off saved and verified | | |
| Report-only restored and verified | | |
| Matching audit and sign-in evidence | | |
| Outcome and stopping point | | |

Record initial/final verified state, closure between sessions and at end,
exercise status and follow-up owner. Repeat for C-Clean, C-Reused, C-Audit-Wait
and C-Start. Which evidence is missing vs contradicts the claim? What must not
be captured or shared, even in a later authorized real exercise?

## Handoff

Deliver three rows: `change | cutoff UTC | supported finding | unsupported
claim | references | hold/next action | accountable role`. State which action is
an evidence request versus a separately authorized operational decision. Do not
turn any simulation into an audit, sign-in or device-state claim about a tenant.
