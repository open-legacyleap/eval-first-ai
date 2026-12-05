---
name: start-project
description: Set up a new or existing repository for Eval-Driven Development (EDD) - write the business outcome and metrics, then add CLAUDE.md, docs/approach.md, a decision-record template, open questions, evaluation targets and tasks, a guard config and a tracker from this plugin's templates. Use when starting an AI project, adopting EDD in an existing repo, or when someone asks to "set up eval-driven development".
---

# Start a project with Eval-Driven Development (EDD)

Principles: `${CLAUDE_PLUGIN_ROOT}/PRINCIPLES.md`. Templates: `${CLAUDE_PLUGIN_ROOT}/templates/`.

## 1. Outcome first: ask, in one numbered round

Before writing any file, ask the person these, numbered, so they can answer in one message:

1. What is the project called, and in one sentence what are you building?
2. What business outcome must this system move, in plain words?
3. Which decision does its output support, who makes it, and what are the possible outputs (for
   example the labels, or the kind of answer)?
4. Which mistake is costly (for example a wrong "pass") and which trade-off is acceptable?
5. Which metrics show the outcome, and what targets would count as success? (If unsure, say so:
   `/eval-first-ai:choose-metrics` can propose them after setup.)
6. What is the plain baseline, and the best existing alternative, to compare against? Why should
   your approach beat them (the bet)?
7. How much may one evaluation run spend before an agent must ask?
8. Who decides requirements, spending and publishing?
9. Which folders will hold customer or other sensitive data (to keep out of git)?
10. Which command runs the project's checks (tests, lint), and which paths are its core code?

Then stop and wait for the answers. Don't invent answers. Where the person doesn't know yet, write
`[NEEDS INPUT]` and add the item to `docs/open-questions.md`.

## 2. Copy the templates, without overwriting

For each file below, create it only if it does not exist; if it exists, show the person what the
template would add and ask before merging.

| Template | Goes to |
|---|---|
| `templates/CLAUDE.md` | `CLAUDE.md` |
| `templates/docs/approach.md` | `docs/approach.md` |
| `templates/docs/requirements.md` | `docs/requirements.md` |
| `templates/docs/adr/0000-template.md` | `docs/adr/0000-template.md` |
| `templates/docs/open-questions.md` | `docs/open-questions.md` |
| `templates/evals/targets.yaml` | `evals/targets.yaml` |
| `templates/evals/tasks.example.yaml` | `evals/tasks.example.yaml` |
| `templates/NEXT_STEPS.md` | `NEXT_STEPS.md` |
| `templates/eval-first.json` | `.claude/eval-first.json` |

Fill every `<placeholder>` from the answers in step 1. In `evals/targets.yaml`, replace the example
`success` metrics with the person's own: targets they stated are `proposed: false`; any you add
stay `proposed: true` until they confirm them. Leave iteration-1 as the walking skeleton. Write the first requirements in `docs/requirements.md`
from the answers, each with its *Why*, and mark them for the owner to confirm.

The real task suite goes in `evals/tasks.yaml`, or in `.evals/tasks.yaml` if its questions or keys
quote sensitive data; name its path in `CLAUDE.md` either way. `evals/tasks.example.yaml` only
shows the format; delete it once the real suite exists.

## 3. Protect sensitive data

- Add the sensitive folders, and `.evals/`, to `.gitignore`. `.evals/` holds run records and any
  task suite built from sensitive data.
- List them in `.claude/eval-first.json` under `sensitive_paths`, so the plugin's guard hook blocks
  `git add` of anything inside them, even when forced. Plain `git add .` relies on `.gitignore`.

## 4. Record the first decision

Write `docs/adr/0001-eval-driven-development.md` from the template: the outcome, the metrics, the approaches to
compare, and that the project builds in passes with evaluations before code. Status: Proposed.

## 5. Report

List the files created or merged, the open questions, and the first three tracker items. Don't
commit unless the person asks.
