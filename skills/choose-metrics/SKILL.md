---
name: choose-metrics
description: Choose the metrics for an AI system from its business outcome - read real failures, build the metric chain from business metric to system and component metrics, check proxies, pair each target with a guardrail, and write them to evals/targets.yaml as proposals. Use when starting a project, when the metrics feel wrong or gameable, or when someone asks "what should we measure?".
---

# Choose the metrics

Principles: `${CLAUDE_PLUGIN_ROOT}/PRINCIPLES.md` section 1 ("Choosing the metrics") and section 2.

1. **Start from the outcome.** Read `docs/approach.md` section 1. If the business outcome, the
   decision or the costly error is missing, ask for them first; don't choose metrics without them.
2. **Read failures before choosing.** Take 50 to 100 real outputs (or as many as exist), label what
   went wrong in a few words each, and group them. Keep sensitive examples in the ignored folder.
   If there are no outputs yet, say so and use the decision and the costly error instead.
3. **Build the chain.** Write a short table: business metric → system metric → component metrics,
   with one line on how each moves the one above. Use the starting points in the principles for the
   kind of system, adapted to the failures found in step 2.
4. **Check the proxies.** For each system metric, say how you will show it moves the business
   metric (past data, a shadow run, a small trial) and when. Until then, mark it unproven.
5. **Add guardrails.** Pair every target with the metric that would get worse if someone gamed it.
   Always include cost per correct result, latency and agreement across repeats.
6. **Propose targets.** Write them to `evals/targets.yaml` under `success`, with `group` for pairs
   that must hold together, all `proposed: true`, and add a row per metric to the table in
   `docs/approach.md` section 1 ("Today": not measured).

Output: the chain table, the failure groups that shaped it, the proposed targets, and the question
for the owner: confirm, change or drop each target. Don't mark any target confirmed yourself.
