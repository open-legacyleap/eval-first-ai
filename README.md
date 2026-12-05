<div align="center">

# eval-first-ai

### Eval-Driven Development (EDD) for AI solutions

**Business outcome → metrics → measure → improve.**
The principles of EDD, packaged as a Claude Code plugin.

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.1.0-informational.svg)](CHANGELOG.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](https://docs.claude.com/en/docs/claude-code/plugins)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](hooks/guard.py)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](hooks/guard.py)
[![CI](https://github.com/open-legacyleap/eval-first-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/open-legacyleap/eval-first-ai/actions/workflows/ci.yml)
[![EDD](https://img.shields.io/badge/method-Eval--Driven%20Development-8A2BE2.svg)](#what-is-eval-driven-development)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Overview](#overview) · [What is EDD](#what-is-eval-driven-development) · [Principles](#the-principles-of-edd) · [Quick start](#quick-start) ·
[What's inside](#whats-inside) · [How it works](#how-it-works) · [Contributing](#contributing)

</div>

---

## Overview

Most AI projects fail quietly: a demo looks good, a number goes into a slide, and nobody can say
whether the system actually moves the business outcome it was built for. **Eval-Driven Development
(EDD)** is a way of working that prevents that, and **eval-first-ai** is the toolkit that makes AI
coding agents work the same way.

- **Outcome first.** Write down the business outcome and the decision it supports, then the
  metrics that show it, before any code.
- **Measure, then improve.** Every change is judged by whether it moves those metrics, compared
  against a plain baseline and the best existing alternative.
- **Honest evidence.** Results carry their aggregation rule, significance and caveats; anything
  that leaves the team is sealed and reproducible.
- **People decide, agents work.** Agents build, measure and report; requirements, spending and
  publishing stay human decisions, and guard rails are enforced by hooks rather than memory.

## What is Eval-Driven Development?

Test-driven development writes the test before the code. **Eval-Driven Development writes the
evaluation before the AI system,** and lets measurements, not demos, decide what gets built next.

| | Test-driven development | Eval-Driven Development |
|---|---|---|
| Starts from | A failing test | A business outcome, its metrics and a failing evaluation |
| Checks | Pass or fail on exact behaviour | Scores on real tasks: quality, cost and duration, against baselines |
| Handles | Deterministic code | Models that are probabilistic, drift and can be confidently wrong |
| Done when | Tests pass | Targets pass on a locked test set, seen working on real input |

The EDD loop:

1. **Outcome.** Write down the business outcome and the decision the system supports.
2. **Metrics.** Choose metrics that move with the outcome, each with a guardrail, and set targets.
3. **Evaluate first.** Build the evaluation (end to end and per component) and measure the
   baselines before writing the system.
4. **Build thin.** Build the thinnest version that works end to end.
5. **Measure.** Re-run the evaluations: quality, cost and duration, against the baselines.
6. **Improve.** Work on whatever the measurements show is weakest; human reviews feed the
   datasets. Repeat in measured iterations.

## What ships

| | |
|---|---|
| 📘 **[PRINCIPLES.md](PRINCIPLES.md)** | The principles, each with what to do and why |
| 🧩 **9 skills** | Repeatable workflows: set up a project, choose metrics, evaluate each component, run an iteration, run an evaluation, report, decide, seal evidence, rescue a project |
| 🤖 **4 agents** | Requirements guardian, evaluation designer, evaluation runner, results auditor |
| 🛡️ **1 guard hook** | Blocks edits to sealed evidence and `git add` of sensitive data |
| 📁 **Templates** | `CLAUDE.md`, an approach document, decision records, evaluation targets and tasks, a tracker |

## The principles of EDD

1. **Start from the decision and the measurement.** Business outcome, metrics, measure, improve.
2. **Choose metrics that move with the outcome,** each paired with a guardrail.
3. **Evaluate honestly.** Like for like against baselines, with the rule and caveats.
4. **Evaluate every component, not only the end,** including every tool an agent calls.
5. **Observe everything.** Cost and duration beside every metric, in evaluation and production.
6. **Human review builds the datasets; keep them apart.**
7. **Spend deliberately.** Pilot, estimate, then ask.
8. **Decide in writing; keep undecided things undecided.**
9. **Thin, not fake.** End to end early, in passes.
10. **Trust models only where checked.** Language models extract; rules or traditional ML decide;
    anomaly detection flags what looks wrong; review is flagged where it is needed.
11. **Protect data,** with guard rails enforced by tools.
12. **Done means seen working on real input.**
13. **AI agents as a team; people decide.**
14. **Architecture habits.**
15. **Working with AI agents.**

Read the full text, with the reasons behind each, in **[PRINCIPLES.md](PRINCIPLES.md)**.

## Quick start

**Requirements:** [Claude Code](https://docs.claude.com/en/docs/claude-code) and Python 3.10+ (for
the guard hook; standard library only).

### 1. Install the plugin

From GitHub:

```text
/plugin marketplace add open-legacyleap/eval-first-ai
/plugin install eval-first-ai@eval-first-ai
```

From a local clone:

```text
/plugin marketplace add /path/to/eval-first-ai
/plugin install eval-first-ai@eval-first-ai
```

Or try it for one session without installing:

```bash
claude --plugin-dir /path/to/eval-first-ai
```

### 2. Set up your project

In the repository you want to work this way:

```text
/eval-first-ai:start-project
```

It asks, in one numbered round, what you are building, the business outcome and the decision it
supports, the costly error, the metrics and targets, the baselines, the spend limit, who decides,
which folders hold sensitive data, and the check command. Then it adds the templates, filled in,
without overwriting existing files.

### 3. Work in iterations

```text
/eval-first-ai:iteration       # targets first, evaluation before code, build thin, re-measure
/eval-first-ai:run-eval        # smoke → pilot → estimate → ask → full run
/eval-first-ai:report-results  # honest summary with rule, significance and caveats
```

## What's inside

### Skills

| Skill | Use it to |
|---|---|
| `start-project` | Set up a repository for EDD: outcome and metrics first, then templates |
| `choose-metrics` | Build the metric chain from business outcome to components, with guardrails |
| `component-evals` | Trace each stage and tool (including MCP tools), evaluate each, find the first failing stage |
| `iteration` | Run one iteration: targets, evaluation before code, build thin, re-measure, close |
| `run-eval` | Compare approaches on the same tasks: keys, smoke, pilot, estimate, ask, full run |
| `report-results` | Write results with the aggregation rule, significance and caveats |
| `decision-record` | Record a decision (ADR) and change the requirements with the code |
| `seal-evidence` | Produce a dated, hashed, timestamped evidence bundle |
| `rescue-project` | Turn around a struggling AI project: as-is deep dive, two tracks, failure process |

### Agents

| Agent | Role | Tools |
|---|---|---|
| `requirements-guardian` | Reviews a change against requirements, decisions and rules before commit | read-only |
| `eval-designer` | Writes questions and answer keys grounded in the source, blind to results | read, write |
| `eval-runner` | Runs evaluations within approved spend and reports with caveats | read, shell |
| `results-auditor` | Challenges any claim before it is shared | read-only |

### Templates

| File | Purpose |
|---|---|
| `CLAUDE.md` | The rules every agent session follows |
| `docs/approach.md` | The outcome, metrics, method, evidence rules and lessons |
| `docs/requirements.md` | What the system must do, each with its *Why* |
| `docs/adr/0000-template.md` | Decision record template |
| `docs/open-questions.md` | Undecided points, each with an owner |
| `evals/targets.yaml` | Target metrics per iteration |
| `evals/tasks.example.yaml` | The task format: Q&A, trap and classification examples |
| `NEXT_STEPS.md` | A temporary tracker with statuses and dates |
| `.claude/eval-first.json` | Guard hook configuration |

## How it works

```text
 business outcome ─► metrics & targets ─► evaluation tasks (keys confirmed by a person)
        ▲                                              │
        │                                              ▼
 decision record ◄── honest report ◄── measure vs baselines ◄── build the thinnest faithful version
```

Each pass deepens whatever the measurements show is weakest. The points where a person decides
(confirming keys, approving spend, accepting decisions, publishing) are built into the skills and
agents.

### The guard hook

Runs before every `Edit`, `Write` and `Bash` call and blocks:

- edits inside a sealed evidence bundle (`bundle-YYYY-MM-DD/` with a `MANIFEST.sha256`) and changes
  to existing seal files;
- `git add` of anything under the sensitive paths in `.claude/eval-first.json`, and any forced
  add (`git add -f data`, `git add -A -f`, `git -C dir add -f …`) that would sweep them in. Plain
  `git add .` relies on `.gitignore`, which `start-project` sets up:

```json
{ "sensitive_paths": ["data/customer", ".evals"] }
```

Everything else is allowed. The hook uses only the Python standard library.

## Use without the plugin

Copy `templates/` into your repository, `agents/` into `.claude/agents/`, and each
`skills/<name>/` into `.claude/skills/<name>/`. Point a `PreToolUse` hook in
`.claude/settings.json` at `hooks/guard.py`. In the skills, replace `${CLAUDE_PLUGIN_ROOT}` with
the folder that holds `PRINCIPLES.md` and `templates/`.

## Development

```bash
python3 -m unittest discover -s tests   # guard hook tests
claude plugin validate .                # plugin and marketplace manifests
```

## Contributing

eval-first-ai grows from what practitioners learn the hard way, and contributions are very welcome.

- 💡 **Propose a principle:** [open a principle issue](https://github.com/open-legacyleap/eval-first-ai/issues/new?template=new-principle.yml)
  or add it to the **Ideas inbox** at the end of [PRINCIPLES.md](PRINCIPLES.md) in a pull request.
- 🧩 **Improve a skill, agent, template or the guard hook:**
  [open an issue](https://github.com/open-legacyleap/eval-first-ai/issues/new?template=improvement.yml)
  or a pull request.
- 🗣️ **Tell us how you used it,** on what kind of system, and what didn't work.

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the steps and checks.

## License

[Apache License 2.0](LICENSE) © 2026 Rajat Singhal, Legacyleap. See [NOTICE](NOTICE).
