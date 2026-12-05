---
name: report-results
description: Write a summary of evaluation results in an honest, reviewable form - one-line finding stated only as strongly as the data supports, setup, tables with the aggregation rule, significance, and the required caveats. Use whenever results are summarised for the team, a customer, an investor or anyone outside.
---

# Report results

Numbers come from the run records or a recompute script, never from memory. Principles:
`${CLAUDE_PLUGIN_ROOT}/PRINCIPLES.md` sections 3 and 5.

## Structure

1. **One-line finding**, only as strong as the data supports. "Scores higher on these tasks"
   rather than "is better".
2. **Setup:** application or dataset, number of tasks and repeats, approaches compared, model and
   harness versions, what was built at test time, run dates.
3. **Results:** accuracy at the level the customer judges, reliability (right in every repeat;
   worst repeat), claim precision, cost per answer and per correct answer, duration p50/p95 (by
   stage where traced), tool use. State the aggregation rule (for example median per task, then mean over tasks).
4. **What holds:** paired differences with confidence intervals. Separate "significant" from
   "better in the data, within noise".
5. **Caveats, always:**
   - whether the answer keys are confirmed;
   - questions written after seeing results;
   - the judge's model family versus the agent's;
   - what was built and what was missing;
   - the tested path versus the deployed path;
   - what was not evaluated;
   - what the cost includes (agent only? list price?).
6. **Next steps** that would firm up the result.

## Before it leaves the team

- Run the `results-auditor` agent on the draft and apply its corrections.
- Remove customer names, code and file names; call them "application A".
- Seal the evidence (`/eval-first-ai:seal-evidence`).
- Ask the decision owner before sending or publishing.
