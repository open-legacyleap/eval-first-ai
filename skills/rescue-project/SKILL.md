---
name: rescue-project
description: Turn around an AI project that is struggling - an as-is deep dive from the code, the success metric agreed with the business owner, a tactical track for the top pain points and a strategic track for the evaluation foundation, a validated Plan B, and a repeatable failure process. Use when joining or reviewing a project whose accuracy, cost or reliability is in trouble.
---

# Rescue a struggling AI project

Principles: `${CLAUDE_PLUGIN_ROOT}/PRINCIPLES.md` section 14, with sections 1 and 2.

1. **As-is deep dive before opinions.** Reproduce the pipeline end to end. Map the real flow from
   the code, not the docs. List the gaps, each with evidence (a failing case, a log line, a
   measurement).
2. **Agree the success metric with the business owner on day one.** Write down the business
   outcome, the costly error and the one metric everything is measured against. Confirm the top
   pain points before solving anything.
3. **Two tracks, with dated milestones:**
   - *Tactical:* fix the top one or two pain points within days.
   - *Strategic:* the foundation: a golden dataset, per-component and end-to-end evaluations
     (`/eval-first-ai:component-evals`), a plain-model baseline.
   Make each tactical fix a piece of the foundation (its case goes into the golden set).
4. **Plan B, validated first.** If the foundation can't land in time, use a stopgap on the hard
   steps (for example a stronger model or a simpler method), measured on the golden set for
   accuracy and cost before production.
5. **A repeatable failure process.** Log every failure in one place, tag its cause, fix the pattern
   (not the case), add it to the golden set, re-run the evaluations, and release on a schedule.

Output: a short written assessment (as-is flow, gaps with evidence, agreed metric, the two tracks
with dates, Plan B and how it will be validated). Ask before sending it to anyone outside the team.
