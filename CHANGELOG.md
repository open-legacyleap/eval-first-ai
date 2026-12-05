# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Principles 12 and 13: choosing metrics that move with the outcome (metric chain, proxies,
  guardrails, starting points by kind of system) and evaluating every component (stage and tool
  evaluations, tracing, blaming the first wrong stage).
- Skills: `choose-metrics`, `component-evals`.
- Principle 15, datasets and human feedback: ground truth and separate training, evaluation, locked
  test and golden sets; capturing every human review; reviewed production outcomes as golden data;
  reviewer agreement; review flags that say where and why review is needed. A datasets table in
  the approach template.
- Principle 14, observability: cost and duration beside every metric, one trace per request,
  per-stage breakdowns, budgets as targets, production dashboards and drift alerts. Templates,
  the eval runner and the reporting skill record and report cost and duration.
- Section 6: use traditional ML for decisions on extracted fields, and detect anomalies in extracted
  fields; matching rows in the metrics table.
- Two ideas in the Ideas inbox: evaluate the evaluator, version everything together.
- Issue templates for principles and plugin changes, a pull request template, and a fuller
  contributing guide.

## [0.1.0] - 2026-12-05

### Added

- `PRINCIPLES.md`: eval-first principles for building AI solutions.
- Skills: `start-project`, `iteration`, `run-eval`, `report-results`, `decision-record`,
  `seal-evidence`, `rescue-project`.
- Agents: `requirements-guardian`, `eval-designer`, `eval-runner`, `results-auditor`.
- Guard hook blocking edits to sealed evidence and `git add` of sensitive paths, with tests.
- Project templates: `CLAUDE.md`, `docs/approach.md`, `docs/requirements.md`, decision record, open questions, evaluation
  targets and tasks, tracker, guard configuration.
- Licensed under Apache-2.0.
