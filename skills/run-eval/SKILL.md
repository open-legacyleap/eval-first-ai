---
name: run-eval
description: Run an evaluation that compares approaches (baseline, existing tools, ours) on the same tasks, model and harness - check keys and setup, smoke test, pilot, cost estimate, ask, then the full run and report. Use whenever someone asks to evaluate, benchmark or compare an AI system, or before any paid model run.
---

# Run an evaluation

Principles: `${CLAUDE_PLUGIN_ROOT}/PRINCIPLES.md` sections 3, 5 and 7. The project's own commands are
in its `CLAUDE.md` or `docs/approach.md`.

## 1. Before spending anything

1. **Keys.** Count unconfirmed tasks. Unconfirmed keys make every score provisional. If the
   results will be shared, get the keys confirmed first. New questions come from the
   `eval-designer` agent, never written after looking at results.
2. **Like for like.** Same tasks, harness, model, settings and prompts for every approach. Record
   model ids and harness versions; a different served model fails the run.
3. **What was built.** Record which parts of the system exist for this run. A partial build is
   stated in every result.
4. **Isolation.** Each approach gets only its own tools and data; nothing leaks between them.

## 2. Smoke, pilot, estimate, ask

1. Smoke: one task, one repeat, each approach.
2. Pilot: 5–10 answers. Check each approach actually used its tools.
3. Estimate: cost per answer (from the records) × tasks × approaches × repeats, plus judge cost.
4. **Ask** before anything above the project's spend threshold. State the estimate and what it
   buys. Stop here without a yes.

While iterating, run only the approaches you are improving; baselines join the full evaluation.

## 3. Full run

- At least 3 repeats per task. Run long jobs in the background with a log; don't poll in a loop.
- Never overwrite stored results or edit run records.

## 4. Report

Use `/eval-first-ai:report-results`. Always include: the aggregation rule, significance (paired
comparison), cost and latency, tool use per approach, total spent, errors and refused tool calls,
and the caveats.
