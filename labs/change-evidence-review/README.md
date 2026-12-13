# Review a rollout, assignment rollback, and emergency-access record

**Lessons 38–40 · 45–60 minutes · OFFLINE_SIMULATION**

You are taking over three change records from a fictional training shift. The
original worksheets tell you what to record, but they do not supply an evidence
packet with competing observations or a worked handoff. Your job is to decide
what the supplied records prove, what they do not prove, and who needs to act
next. These are **three separate changes**, not successive edits to one policy.

1. Read the [evidence packet](evidence-packet.md). Work on paper or use a local
   text editor. No packages, scripts, tenant, accounts, browser sign-ins, device
   commands or administrative actions are needed.
2. Complete the [starter record](starter.md), including the independent challenge
   overlays. Cite evidence IDs and times. Keep unknown data unknown. Use aliases only.
3. Compare to the [worked decisions and handoff](solution.md). If a finding differs,
   identify the specific evidence and explain which claim it can support.

Use the original lesson 38 gate worksheet and checklist, lesson 39 assignment
record, and lesson 40 emergency exercise record as field references. They remain
unchanged. Do not put the packet's fictional observations in live evidence fields.
A hypothetical **Expand** is a planning decision for the next lab gate only, not
an order to modify targeting. Neither successful simulated sign-in nor saved
policy state is live recovery certification. No part of this exercise requires
making a lockout, using real protected accounts, or collecting authentication
prompts, credentials, recovery codes, passkey details, or real event identifiers.

## Optional compact answer sheet and targeted self-check

Copy [decisions-starter.csv](decisions-starter.csv) to your own notes; fill its
13 case rows from the packet. `NA` means that this particular claim is not part
of that change; `Not observed` is an evidence gap, never a success. Compare to
[decisions-solution.csv](decisions-solution.csv) only after writing the explanation
in the full starter. CSV answers omit essential reasoning; use solution.md for
why each hold or finding matters. Evidence references identify the base rows or
the independently stated alternative that supplies the changed observations.

If Python 3.9+ is already installed, from this folder run only:

```sh
python3 -B -m unittest -v test_materials.py
```

Expect 4 passing test methods, including deliberate false-acceptance, missing-case
and unknown-evidence negatives. This checks the authored exercise and answer key,
not your tenant or the truth of a live observation. `grade()` inside the test file
is a fixed learning rubric, **not** a rollout/recovery engine or automatic tenant
acceptance tool. Paper completion is sufficient; no dependencies or old lab tests
are needed. Keep your notes separate from the baseline files.
