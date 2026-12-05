---
name: iteration
description: Run one Eval-Driven Development (EDD) iteration - read where we are, write target metrics first, write and run the evaluation before the code, build the thinnest faithful version, review, re-measure, and close only when targets pass. Use when planning the next piece of work, starting or closing an iteration, or when someone asks "what should we build next?".
---

# One iteration

Sources of truth: `evals/targets.yaml` (the `success` targets, the `current:` iteration and its
targets), `NEXT_STEPS.md`, `docs/approach.md`. Principles: `${CLAUDE_PLUGIN_ROOT}/PRINCIPLES.md`
sections 1, 3, 9 and 12.

1. **Read where we are.** The current iteration and its targets; the last measured value of each
   metric, with its date and source. A metric never measured counts as failing. If a score is
   failing and nobody knows which stage causes it, run `/eval-first-ai:component-evals` first.
2. **Outcome and targets before work.** If the work has no target tied to the business outcome,
   write one first: a metric, an operator, and a value or a threshold relative to a baseline.
   Mark new thresholds `proposed: true`; a person confirms them. If the right metric is unclear,
   use `/eval-first-ai:choose-metrics`.
3. **Evaluation before code.** Write or extend the evaluation that will show the improvement and
   run it: see it fail, or record the baseline. Paid runs follow `/eval-first-ai:run-eval`.
4. **Build the thinnest faithful version.** Thin, not fake: cut depth, never invariants. A
   behaviour not built yet is left out with its test skipped, not imitated. Make it visible on real
   input.
5. **Review.** Run the project's checks and the `requirements-guardian` agent on the change.
6. **Re-measure.** Free measurements always; paid ones only as approved. Record the results and
   the date.
7. **Close** only when the targets pass: move `current:` on and write a short status: met,
   failing, what we learned. Never call an iteration done while a target fails.

Decisions made along the way go into a decision record (`/eval-first-ai:decision-record`).
Update `NEXT_STEPS.md` statuses as you go.
