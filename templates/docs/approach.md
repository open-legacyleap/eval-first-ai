# How we build <project name>

This document says *how we work* and *why*. The requirements (`docs/requirements.md`) say what
the system must do; the decision records (`docs/adr/`) record decisions. Read this before you plan
work, run an evaluation or make a claim about results.

## 1. The business outcome and the bet

- **Outcome:** <the business outcome, in plain words>.
- **Decision it supports:** <who decides what, using this system's output>.
- **The error that matters:** <which mistake is costly, and which trade-off we accept>.
- **The bet:** <why this approach should beat the alternatives>.

| Metric | What it shows | Target | Today |
|---|---|---|---|
| <primary metric> | <how it ties to the outcome> | <value> | not measured |

A metric never measured counts as failing.

## 2. Rules we do not bend

1. Requirements are binding; disagreement goes to `docs/open-questions.md`.
2. A skeleton is thin, not fake: cut depth, never invariants.
3. `[NEEDS INPUT]` means undecided: behind a setting, marked, linked to a decision record.
4. Every decision gets a decision record; requirements change in the same commit as the code.
5. Done means seen working on real input, with the readiness check (see `CLAUDE.md`) passing.
6. Customer data never enters git; made-up examples everywhere.
7. Describe only what is built and checked; everything else is planned.
8. Ask before an evaluation run expected to cost more than <threshold>, and before publishing anything.

## 3. How we build

- **Passes, not stages.** Pass 1 is a walking skeleton on one real case. Later passes deepen what
  the evaluations show is weakest.
- **Targets before work** (`evals/targets.yaml`), **evaluation before code.**
- **Beat the alternatives:**

  | Approach id | What it is |
  |---|---|
  | `baseline` | <no special context or tool> |
  | `<existing-tool>` | <the best existing alternative> |
  | `ours` | <this system> |

  Approach ids are part of each stored result's key: never rename them.

## 4. How we measure

- **Before a run:** questions and keys confirmed by a person; record what was built; pin models,
  harness, settings and prompts.
- **Measures:** <accuracy at the level the customer judges>, claim precision, reliability across
  repeats, cost per answer and per correct answer, duration (50th and 95th percentile), tool use.
- **Observability:** every run, stage, tool call and model call is traced under one run id with
  tokens, cost, duration, retries and errors. Traces live in <where traces are kept>.
- **Rules:** at least 3 repeats; state the aggregation rule (for example median per task, then mean
  over tasks); paired comparisons; separate significant from within-noise.
- **After a run:** every summary states unconfirmed keys, post-hoc questions, the judge's model
  family, what was built, significance and what was not evaluated.
- **Cost:** smoke, pilot, estimate, ask, full run.

### Datasets

| Set | Where it lives | Size | Last refreshed |
|---|---|---|---|
| Ground truth | <path or store> | | |
| Training and examples | | | |
| Evaluation set | | | |
| Locked test set | | | |
| Golden regression set | | | |

Sets never overlap; split by <entity>. Human reviews are captured in <where>, and reviewed
production cases are added <how often>.

## 5. Evidence

Results that leave the team are sealed in a dated bundle with a hash manifest and a trusted
timestamp (`/eval-first-ai:seal-evidence`). A sealed bundle is never modified.

## 6. How we use AI agents

- Agents propose, build, measure and report; people decide requirements, thresholds, spending and
  publishing.
- An agent's report is a claim; check the diff, numbers or file before calling it done.
- Narrow briefs: goal, files, constraints, what done looks like.

## 7. Lessons we learned the hard way

Each lesson cost us a run, a number or a correction. Add one line per lesson and the habit it
produced.

| What happened | Habit it produced |
|---|---|
| | |
