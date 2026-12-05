---
name: component-evals
description: Find where an AI pipeline fails by evaluating each stage and each tool on its own - map the stages and tools, add tracing of every input and output, write an evaluation at each stage boundary and for each tool (including MCP tools), and attribute every end-to-end failure to the first wrong stage. Use when an end-to-end score is poor and nobody knows why, when adding a stage or tool, or when an agent misuses its tools.
---

# Evaluate every component

Principles: `${CLAUDE_PLUGIN_ROOT}/PRINCIPLES.md` section 2 ("Evaluate every component, not only
the end").

1. **Map the pipeline from the code.** List each stage in order with its input and output (types
   and an example, made up if the real one is sensitive), and every tool an agent can call (MCP
   tools, functions, APIs) with its arguments and result. Read the code, not the docs.
2. **Trace.** Make sure each stage logs its input and output, and each tool call its arguments,
   result, error, tokens, cost and duration, under one run id. Traces of customer data go in the ignored folder.
   If tracing is missing, add the thinnest version first; nothing else works without it.
3. **Write a stage evaluation at each boundary.** For each stage: a few cases of "given this input,
   the output must ..." with keys grounded in the source (use the `eval-designer` agent). Put them
   in the task suite with `stage: <name>`. Prefer deterministic checks.
4. **Evaluate each tool on its own.** For each tool: known inputs give correct results; bad inputs
   give clear errors; output size and latency are within budget. Then from the agent's side: given
   a task, does it pick the right tool and pass valid arguments? Treat a change to a tool's
   description as a prompt change and re-run these.
5. **Attribute failures.** For each failed end-to-end case, replay its trace and mark the first
   stage whose output was wrong. Count failures per stage and per tool.
6. **Decide where to work.** The stage with the most first failures, weighted by the costly error,
   is the next pass. Fix upstream first. Wire the stage and tool evaluations into the check command
   so they run on every change; keep the end-to-end suite as the one that decides.

Output: the stage and tool map, what tracing exists or was added, the evaluations written (all
unconfirmed), and the failure counts per stage and tool with the recommended next pass.
