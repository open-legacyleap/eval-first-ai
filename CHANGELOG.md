# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Choosing metrics that move with the outcome (section 2): metric chain, failures first, proxies,
  guardrails, starting points by kind of system.
- Evaluating every component (section 4): stage and tool evaluations, including MCP tools,
  tracing, blaming the first wrong stage.
- Observability (section 5): cost and duration beside every metric, one trace per request,
  per-stage breakdowns, budgets as targets, production dashboards and drift alerts.
- Datasets and human feedback (section 6): ground truth and separate training, evaluation, locked
  test and golden sets; capturing every human review; reviewed production outcomes as golden data;
  reviewer agreement.
- Trust models only where checked (section 10): traditional ML for decisions on extracted fields,
  anomaly detection on extracted fields, review flags that say where and why review is needed.
- Skills: `choose-metrics`, `component-evals`. Templates, the eval runner and the reporting skill
  record and report cost and duration; the approach template has a datasets table.
- Two ideas in the Ideas inbox: evaluate the evaluator, version everything together.
- Issue templates for principles and plugin changes, a pull request template, and a fuller
  contributing guide.

### Changed

- Positioned as **Eval-Driven Development (EDD)**: README with a "What is EDD" section (EDD
  compared with test-driven development, and the EDD loop), principles title and intro, plugin
  and marketplace descriptions.
- `PRINCIPLES.md` reorganised: the summary has one line per section, in the same order, and the
  sections above are sections of their own. Skills point to the new section numbers.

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
