# 42. Guided build: Safe changes and recovery

[Course index](../../../../README.md)

## Learning objective

Execute and recover from a controlled restrictive-policy failure in the training tenant.

## Materials

- [safe-change-lab.txt](resources/01-safe-change-lab.txt) — Record the controlled change, independent recovery check, observed sign-ins, and audit trail without storing secrets.

## Offline exercise and evidence boundary

Use the [coherent offline lab](../../../../labs/access-proof/README.md) for
this stage's prerequisites, expected cases, exercise and solution checks. Reuse
the same synthetic persona/device labels and record `OFFLINE_SIMULATION` evidence.
No tenant calls, account changes, firewall changes or policy activation are needed.
Original worksheets are optional later live-track records: mark unperformed
observations `NOT OBSERVED — offline only`, never invent sign-in or audit IDs.

## Check your understanding

Can you explain C11/C14 and document a narrow rollback? Independent live recovery remains unverified on the offline route.

## Next lesson

Next, challenge an assumed recovery route that may not work from a fresh session.
