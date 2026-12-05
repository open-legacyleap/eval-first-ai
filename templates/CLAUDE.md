# Working on <project name>

<One or two sentences: what this project builds, for whom, and the business outcome it must move.>

**What the system must do** is in `docs/requirements.md`. **How we work** is in
`docs/approach.md`: the bet, the evaluation method, the evidence rules and the lessons learned.
Read it before planning work, running an evaluation or stating results.

## Rules

- **Business outcome and metrics first.** The outcome and its metrics are in `docs/approach.md`
  section 1 and `evals/targets.yaml`. Every change is judged by whether it moves them.
- **Evaluations before code.** Questions, answer keys and targets are written (and the keys
  confirmed by a person) before the code and before any run. Compare approaches on the same tasks,
  harness and model.
- **Report honestly.** State the aggregation rule, significance, unconfirmed keys, what was built
  at test time and what was not evaluated (`/eval-first-ai:report-results`).
- **Ask before spending or publishing.** Pilot, estimate and ask before any evaluation run
  expected to cost more than <$ threshold>. Never create or push repositories, or send anything
  outside, without a yes from <spend and publishing owner>.
- **Cost and duration beside every score.** Every result reports cost and duration (50th and 95th
  percentile) next to the quality metrics, broken down by stage.
- **Requirements are binding.** Don't replace a required behaviour with a "simpler equivalent".
  Read its *Why* in `docs/requirements.md`. If you disagree, add it to `docs/open-questions.md`.
- **`[NEEDS INPUT]` means undecided.** Keep the choice behind an interface or a setting, mark it,
  and link the decision record. Never silently pick an answer in code.
- **Every decision gets a decision record** in `docs/adr/`, and the requirements change in the same
  commit as the code (`/eval-first-ai:decision-record`).
- **Thin, not fake.** Cut depth, never invariants. Invariant tests are never deleted; skip them
  until their stage lands.
- **Done means seen working** on real input, and the readiness check passes: `<check command>`
  plus one end-to-end run on a real case.
- **Customer data never enters git.** <List the ignored folders, e.g. `data/customer/`>, and
  `.evals/` (run records and task suites built from sensitive data). Use made-up examples in docs, tests and commit messages. Never reproduce credentials.
- **Sealed evidence is never modified.** A new evaluation gets a new dated bundle.
- **Built versus planned.** Describe only what exists and has been checked in the code.

## Before committing

`<check command>` passes, and the `requirements-guardian` agent has reviewed changes to
`<core paths>`. Commit messages use Conventional Commits: `type(scope): subject`.

## Evaluation

Task suite: `<evals/tasks.yaml, or .evals/tasks.yaml if it quotes sensitive data>`. Targets:
`evals/targets.yaml`. Requirements owner: <requirements owner>.

## Tracker

Open work and its status: `NEXT_STEPS.md`. Keep statuses and dates current.
