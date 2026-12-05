# Eval-Driven Development (EDD): principles for building AI solutions

Eval-Driven Development (EDD) writes the evaluation before the AI system: start from the business
outcome, define the metrics, measure, then improve in measured iterations. These are its principles,
written so they apply to any project: products, client engagements, internal tools. They are meant
to grow.

**How to add to it.** One principle per bullet: a short bold claim, then one or two sentences on
what to do and why. New ideas go into the [Ideas inbox](#ideas-inbox) first; move them into a
section once they have proved themselves.

## The principles in short

Each line summarises the section of the same number below.

1. **Start from the decision and the measurement.** Write down the business outcome and the
   decision it supports, define the metrics, measure, then improve: Eval-Driven Development.
   Targets and evaluations come before the code, and you choose which error is the costly one.
2. **Choose metrics that move with the outcome.** Read real failures first, link each metric to
   the outcome in a chain, check that proxies really move it, and pair every target with a
   guardrail so it can't be gamed.
3. **Evaluate honestly.** Like for like against a plain baseline and the best existing
   alternative; repeats and significance; measure at the level the customer judges. Every number
   comes with its rule and caveats, and what is built is kept apart from what is planned.
4. **Evaluate every component, not only the end.** An evaluation at the input and output of each
   stage and for each tool, including MCP tools, so a failure points to the first stage that went
   wrong.
5. **Observe everything.** One trace per request through every stage, tool and model call, with
   cost and duration beside every metric, in evaluation and in production. Budgets are targets.
6. **Human review builds the datasets; keep them apart.** Capture every review and its corrected
   outcome as ground truth. Training, evaluation, locked test and golden sets never overlap, so
   the signals stay true.
7. **Spend deliberately.** Smoke, pilot, estimate, ask, then run. Cost is a first-class measure;
   the cheapest option that works comes first, and training comes last.
8. **Decide in writing; keep undecided things undecided.** Every decision gets a short record and
   requirements carry their "why". An open question stays visible and configurable, never answered
   quietly in code.
9. **Thin, not fake.** Get the whole flow working end to end early, in passes. Cut depth, never
   the rules that make the system trustworthy.
10. **Trust models only where checked.** Deterministic first. Language models turn documents into
    fields; rules or traditional ML decide; anomaly detection flags fields that look wrong. What a
    model produces is verified, and every output shows where review is needed and why.
11. **Protect data.** Customer data stays out of shared places; made-up examples everywhere;
    guard rails enforced by tools, not memory.
12. **Done means seen working on real input,** and readiness gates say it is fit to use. Never
    claim done while a target fails.
13. **AI agents as a team; people decide.** One concern per agent, skills as checklists, hooks for
    the non-negotiables. Requirements, thresholds, spending and publishing are human calls, and an
    agent's report is a claim until checked.
14. **Architecture habits.** Components behind published contracts, interfaces over storage, API
    first, and a clear boundary between what is fixed and what varies.
15. **Working with AI agents.** One decision per turn, one change per review, questions in one
    numbered round, and plain language.

Sections 16 to 18 hold the lessons behind these habits, how to start a new project, and how to
rescue a struggling one.

## 1. Start from the decision and the measurement

- **Business outcome, metrics, measure, improve.** Write down the business outcome in plain words.
  Define the metrics that show it. Measure where you are today. Then improve the system against
  those metrics and measure again. This is Eval-Driven Development: the system evolves in measured
  iterations, and every change is judged by whether it moves the metrics.
- **Targets before work.** Each iteration starts by writing its target metrics: a metric, an
  operator, and a value or a threshold relative to a baseline. A metric never measured counts as
  failing.
- **Evaluation before code.** Write the evaluation for a capability and run it (failing, or on the
  baselines) before writing the code that should pass it.
- **People confirm the answer keys before any run.** Keys are grounded in the source material, and
  whoever writes them doesn't see results. Questions written after seeing which approach fails are
  the weakest evidence; label them if you add them.
- **Cover what users really ask,** including traps (questions about things that don't exist) and
  questions a simple search can't answer reliably. Keep some easy ones as a floor.
- **Prove the core small before going wide.** One small, real case end to end first; scale,
  integrations and the expensive full build wait until the core is proven.
- **Don't lose what was learned the hard way.** Before replacing a system that works in production,
  audit it from its code, not its docs: keep, adapt or drop each capability, with a reason and an
  owner.
- **Reuse what the organisation already has.** If a team already runs cost tracking, observability
  or an intake pipeline, plug into it. Ask for access; never guess endpoints or keys.
- **Account for every input.** No silent information loss: each input is processed, kept whole, or
  excluded with a stated reason.
- **Define the output before optimizing any stage.** List what each decision needs (fields,
  evidence, where it comes from), then work out what each stage of the pipeline must get right.
  Until the output is defined, no stage can be tuned.

## 2. Choose metrics that move with the outcome

- **Build the metric chain.** Start from the business metric (for example time to first response),
  then the system metric that drives it (for example recall on urgent tickets), then the component
  metrics that drive that. Write down how each link moves the one above. A number you can't link to
  the outcome is a diagnostic, not a target.
- **Read failures before choosing metrics.** Look at 50 to 100 real outputs, label what went wrong,
  and group the failures. Choose metrics that count the failure types that matter. Generic scores
  (similarity to a reference, "helpfulness") rarely measure the costly error.
- **Check that the proxy moves the outcome.** Before optimising an offline metric hard, show on
  past data, in a shadow run or in a small trial that improving it improves the business metric.
- **Pair every target with a guardrail.** Recall with precision, automation rate with error rate,
  accuracy with cost and latency. A target alone gets gamed, by people or by an optimiser.
- **Leading and lagging.** Business metrics move slowly. Track a leading system metric each
  iteration and the lagging business metric on a schedule, and check that they still agree.
- **Cost, latency and consistency are always on the list,** whatever the task.
- **Starting points by kind of system** (adapt them; don't copy them blindly):

  | System | Typical metrics |
  |---|---|
  | Classification and routing | Precision and recall per class, above all on the costly class; confusion between classes that matter |
  | Extraction | Exact match per field; coverage (no field silently missing); values that contradict each other; share of anomalies that were extraction errors |
  | Decisions on extracted fields | Precision and recall of the decision on the costly side; calibration of the scores; agreement with past human decisions |
  | Retrieval | Recall at k of the evidence needed; rank of the first relevant item; share of answers that cite retrieved evidence |
  | Question answering and generation | Task success at the level the user judges; precision of claims; validity of citations; refusal when the answer isn't there |
  | Agents and tool use | Task success; right tool chosen; valid arguments; steps and cost per task; recovery after a tool error |
  | Any system | Cost per correct result; latency at the 50th and 95th percentile; agreement across repeats |

## 3. Evaluate honestly

- **Like for like.** Same tasks, harness, model, settings and prompts for every approach compared.
  Pin and record model and harness versions per run; changing any of them is a new configuration.
- **Know what you measured.** Record which parts of the system existed at test time. A score from a
  partial build is a score of that build, not of the product.
- **Check the tool was actually used.** A configuration's name is not evidence. Report each
  approach's tool use beside its score, and keep the approaches isolated from each other.
- **Repeats and significance.** At least three repeats per task. State the aggregation rule with
  every headline number. Use paired comparisons, and separate "significant" from "better in the
  data, within noise".
- **More than accuracy.** Precision of claims, validity of citations, reliability across repeats
  (the worst repeat), cost per answer and per correct answer, latency, effort.
- **Caveats come unasked:** unconfirmed keys, questions added after the fact, a judge from the same
  model family, partial builds, the tested path versus the deployed path, what wasn't evaluated,
  what the cost includes.
- **"Provisional" is a label, not an apology.** Report results on unconfirmed keys, marked
  provisional.
- **Built versus planned.** Describe only what exists and has been checked; everything else is
  planned.
- **Seal results that leave the team:** raw runs, inputs and a script that recomputes every number,
  with a hash manifest and a trusted timestamp. Never edit a sealed bundle; a new evaluation gets a
  new one.
- **Be willing to throw a result away.** When the method turns out flawed, set the report aside, fix
  the evaluation and produce a fresh one.
- **Review automatic checkers too.** Look at what a new measure flags before trusting it.
- **An adversarial reviewer reads every claim before it is shared,** and offers the strongest
  wording the data supports.
- **Measure at the level the customer judges.** If a result is right only when every part is right,
  per-part accuracy hides the truth: 90% per check across 10 checks is about 35% of results fully
  correct.
- **Target the costly error explicitly.** Decide which mistake is expensive (a wrong "pass" versus
  an extra review), set a target on it, and accept the trade-off on the other side.
- **Consistency before accuracy.** If the same input gives different answers across runs, the
  instructions contradict each other. Resolve the rules with the domain owner first; they outlast
  any pipeline.
- **Always include a plain baseline.** Keep models swappable in the evaluation harness, and always
  compare against a strong general model given only the domain guidelines.

## 4. Evaluate every component, not only the end

- **End to end says that it failed; component evaluations say where.** Write an evaluation at each
  stage boundary: for this input, what must this stage output? A pipeline with only an end-to-end
  score can't tell a retrieval miss from a reasoning error.
- **Trace every stage.** Log each stage's input and output, and each tool call's arguments and
  result, with a run id, so any failure can be replayed and inspected.
- **Blame the first wrong stage.** For each end-to-end failure, find the earliest stage whose output
  was wrong and count failures per stage. Fix upstream first; later stages can't recover what an
  earlier one lost. The counts decide where the next pass goes.
- **Evaluate each tool on its own.** Every tool an agent can call (an MCP tool, a function, an API):
  correct results for known inputs, clear errors for bad ones, output size and latency. Then from
  the agent's side: does it pick the right tool, and pass valid arguments? A tool's description is
  a prompt; evaluate changes to it like any prompt change.
- **Component evaluations are cheap; run them on every change.** Keep them deterministic where you
  can and run them in CI. Run the end-to-end suite less often, on the locked set.
- **Components passing alone is not enough.** Stages that pass one by one can still fail together,
  and the customer judges the end result. Keep the end-to-end score as the one that decides.

## 5. Observability: cost and duration beside every metric

- **Every score travels with its cost and duration.** For each run, task, stage and tool call,
  record tokens (input, cached, output), money, wall-clock time, retries and errors. A quality gain
  that doubles cost or latency is a trade-off for someone to decide, not a win.
- **One trace per request.** Carry one run id through every stage, tool call and model call, with
  the model and prompt versions. Use the same trace shape in evaluation and production, so an
  evaluation failure and a production incident read the same way.
- **Break cost and duration down by stage.** The total says how much; the breakdown says where to
  cut. Report the 50th and 95th percentiles, not the mean: retries and timeouts hide in the tail.
- **Budgets are targets.** Put cost and latency budgets in the targets next to the quality
  targets, per request and per stage. A run over budget fails like a run below accuracy.
- **Watch production, not only the test set.** Show the core metric, cost per correct result,
  95th-percentile latency, error and retry rates and the share sent to review on one dashboard.
  Score samples of live traffic with the same component evaluations, and alert when the input mix
  or a metric drifts.
- **Use standard tooling.** Emit standard traces (for example OpenTelemetry) and plug into the
  tracing and cost tools the organisation already runs before building a dashboard of your own.
- **Traces hold data too.** Traces of customer requests follow the same rules as the data: kept
  where it is allowed to live, sensitive fields masked, with a retention period.

## 6. Datasets and human feedback

- **Ground truth first, then separate sets, each with one job.**

  | Set | Its job | Rules |
  |---|---|---|
  | Ground truth | The confirmed correct answers every other set is drawn from | Each label records who confirmed it, when, and from what source |
  | Training and examples | What the system learns from or is prompted with | Never overlaps the evaluation, test or golden sets |
  | Evaluation (development) set | Compare and tune during iterations | Tune against it freely; expect it to flatter you over time |
  | Locked test set | The numbers you decide on and report | Run rarely; never inspected case by case while tuning; replaced, not edited |
  | Golden regression set | Hard cases and past failures that must keep passing | Grows with every fixed failure; runs on every change |

- **Keep them apart, or the signal lies.** Tuning prompts, thresholds or examples on the test set
  turns it into an evaluation set, and its numbers then overstate. When that happens, say so and
  build a new test set. Split by entity (the same document, customer or case never in two sets),
  remove near-duplicates across sets, and check for leakage before each run.
- **Cover every pattern,** including the rare and costly ones, and say how many cases of each the
  targets need.
- **Capture every human review automatically.** Record the system's output, what the reviewer
  changed, the final corrected outcome, a reason code, who and when, and the time it took. Build
  the capture into the review screen, not as an extra step.
- **Production reviews become the golden data.** The final corrected outcome is the label. On a
  schedule, add reviewed production cases: past failures to the golden set, most of the rest to the
  evaluation and training sets, and a held-back sample towards the next test set. Record the
  source and date of every case, and remove duplicates.
- **Measure the reviewers too.** Have two people review a sample independently. Their agreement is
  the ceiling for the system; where they disagree, the rules are unclear, so resolve them with the
  domain owner before tuning anything.
- **Weak signals are not ground truth.** Thumbs, edits and overrides from users are useful for
  finding problems; they become labels only after a review.
- **Version the datasets** with the results, and watch the key metric in production every day.

## 7. Spend deliberately

- **Smoke, pilot, estimate, ask, full run.** One item, then five to ten; cost per item from the
  records; extrapolate; ask before anything beyond a small trial.
- **Cost is a first-class measure.** Count input, cached and output tokens; report judges,
  embeddings and build cost apart from answer cost; say whether it is list price or the real bill.
- **Look at what is slow or expensive before scaling it.** A slow trial usually has one cause.
- **Spend only where it buys evidence.** While iterating, run only what you are improving;
  baselines join the full evaluation.
- **Prefer cheaper interfaces.** An API with a thin local client first; heavier agent protocols as
  a thin wrapper when needed.
- **Private model endpoints for customer data:** managed private endpoints or local models, not
  public APIs.
- **Train last, cheapest first.** Prompts and routing, then supervised fine-tuning, then preference
  tuning on human corrections, then reinforcement learning with rewards that can be checked
  automatically, asymmetric penalties, and a reward for saying "not sure".

## 8. Decide in writing

- **Every decision gets a decision record (ADR)** in a fixed shape: status, date, who decides,
  related requirements; then context with evidence, options, the decision (numbered and specific),
  and consequences (measured cost, what is still open). Agents may propose; a person accepts.
- **Requirements change in the same commit as the code.** If the code does something the
  requirements don't describe, the requirements are behind; fix them in that change.
- **Requirements carry their "Why".** Nobody replaces one with a "simpler equivalent". If you
  disagree, raise it in an open-questions list.
- **Undecided means undecided.** Keep the choice behind an interface or a setting, mark it
  `[NEEDS INPUT]`, and link the open question.
- **Enforce structure, don't hope for it.** Module boundaries are checked in the build; changing one
  needs a decision record.
- **Ideas are inputs, not decisions.** New thinking goes into notes with an honest assessment (what
  exists, what it would take). It becomes a decision record when decided, and a tracker item when it
  becomes work.
- **Options, a recommendation, then a choice.** Present a few options with a recommendation and the
  principle behind it.
- **Platform over product.** Publish contracts others can build against, and keep storage and
  models behind interfaces so they can be swapped.

## 9. Build in thin, real passes

- **Passes, not stages.** Pass 1 is a walking skeleton: every part thin but working, end to end, on
  one real case. Later passes deepen whatever the evaluations show is weakest. Design flaws show up
  early.
- **Thin, not fake.** Cut depth, never invariants. A behaviour not yet built is left out with its
  test skipped, not imitated by a shortcut.
- **Visible from day one.** You should be able to watch the working system grow, and see a long
  job's progress stage by stage, with cost so far.
- **One case end to end, then generalise.** Fully working on one pattern beats slightly better on
  all of them.

## 10. Trust models only where checked

- **Deterministic first.** Use rules, parsers and plain code wherever they can do the job; they are
  complete, repeatable and free.
- **Use models where judgment is needed, and verify what they produce.** Nothing a model says enters
  the system of record unless it passes a check against the source.
- **Unverified output is flagged, not trusted.** What fails verification is kept out of decisions
  and sent for review.
- **Human review is part of the product.** Design it against review fatigue: route people to where
  the risk is, and sample the rest.
- **Models structure, rules decide.** Use models mainly to turn unstructured input into structured
  data; make the decision with rules or classic ML, and use models again as reviewers.
- **Use traditional ML for decisions on structured data.** Once the fields are extracted, a
  decision such as approve or reject, a risk score or a routing choice is usually better made by a
  traditional model (logistic regression, gradient-boosted trees) trained on past decisions. It is
  cheaper, faster and repeatable, gives calibrated probabilities you can set thresholds on, and its
  reasons can be inspected. Compare it with rules and with a language model deciding directly, on
  the same cases; keep the language model where the decision really needs reading the text.
- **Detect anomalies in extracted fields.** Learn what normal looks like from past data, per field
  and across fields: values out of their usual range, rare categories, unusual combinations (an
  amount far above what this supplier usually bills), and shifts in the mix over time. Start with
  simple statistical bounds; use a learned detector (for example an isolation forest) when the
  combinations matter. Route anomalies to review rather than dropping them, and record whether each
  was an extraction error or a real outlier: the first improves the extractor, the second may be
  exactly what the business needs to see.
- **Keep the model's uncertainty.** Don't force yes or no: add a "needs review" state and route low
  confidence or high risk to people.
- **Show where review is needed, and why.** Every output carries a review flag with its reason:
  low confidence, failed verification, an anomaly, a high-stakes decision or an input unlike
  anything seen before. Highlight the exact field or claim and the source evidence behind it, so
  reviewers check what is uncertain instead of redoing everything. Track how often review changes
  the outcome, per reason: where it rarely does, sample less; where it often does, fix the stage
  upstream.
- **A refuter, not a judge.** A model asked to judge tends to agree. One asked to prove an answer
  wrong raises precision, and when it errs it only sends more cases to review.
- **Sanity-check the data itself.** Flag extracted values that don't fit together (rules you can
  write down, such as line items that don't add up to the total), and check structural invariants
  such as full coverage of the input and no overlaps.

## 11. Protect data

- **Customer data never enters shared repositories.** Customer inputs, run records and built
  artefacts live in ignored, local folders. Docs, tests and commit messages use made-up examples.
- **Never reproduce credentials** found in customer material.
- **Anonymise anything that leaves the team** ("application A"). Evidence that quotes customer
  material stays internal, with people cleared for that customer, in an access-controlled place.
- **Narrow access for sensitive work.** Unfiled inventions and similar material get their own
  private repository, not the one everyone clones.
- **Never overwrite a version** of a sensitive document; add a new one.
- **Enforce with tools, not reminders:** hooks, ignore files, a scan before moving material.

## 12. What done means

- **Done includes seeing it work** on real input, on a screen, report or command, with a note of
  what works and what is still to come.
- **Readiness gates.** A built system is ready only when named gates pass. A gate with nothing to
  check is reported as vacuous, not as passed.
- **Never claim done while a target fails.** Close an iteration with a short status: met, failing,
  what we learned.
- **Never delete an invariant test.** Skip it until its stage lands, then un-skip it.
- **The tested path must be the deployed path** before making claims about deployment.
- **Judge by the quality of the final output** when comparing an old system with a new one.

## 13. AI agents as a team

- **Put the method in the repository, not in people's heads.** A short rules file for the agent
  (`CLAUDE.md`), an approach document with the method and its reasons, and agent definitions,
  skills and hooks, so every person and every AI session works the same way.
- **One concern per agent, with narrow tools.** Reviewers are read-only. A typical set: a
  requirements guardian that reviews each change before commit, an evaluation designer who never
  sees results, an evaluation runner that never exceeds approved spend, and an adversarial results
  auditor.
- **Skills are checklists for recurring work,** in order and with the commands: run an iteration,
  run an evaluation, add a capability end to end, change the requirements, report results.
- **Hooks enforce the non-negotiables,** such as blocking edits to sealed evidence or staging
  customer data, with a reason the agent sees.
- **Narrow briefs:** goal, files, constraints, what done looks like. Separate or long-running work
  gets its own session; follow-ups go to the session that has the context.
- **Verify before reporting.** An agent's report is a claim. Check the diff, the numbers or the file.
- **Review gates before commit:** the checks pass and the guardian has reviewed changes to core code.

## 14. Architecture habits

- **External components behind a published contract.** Specialist pieces live in their own
  repositories and conform to a contract you publish, so improvements land once and partners can
  contribute.
- **Storage-agnostic behind interfaces,** with one conformance suite every backend passes.
  Conformance is not quality at scale, so measure on real data too.
- **API first.** A local client and any agent protocol are thin layers over the same core.
- **One interface, no privileged path.** Your own agents use the same interface as any consumer.
- **Compute whole-system answers; don't sample them.** Questions about "everything" are answered
  over the whole model, the same way every time.
- **State the non-functional requirements up front:** resumable, resilient, scalable, low latency,
  consistent.
- **Find the boundary of change.** Separate what is fixed (the questions) from what varies (by
  customer, source, format). Share the fixed core; put the variation in a rules layer on top.
- **Use the source's own structure.** Split and link inputs along their real structure, and treat
  embeddings as one retrieval signal among several (keywords, structure, known anchors).

## 15. Working with AI agents

- **One decision per turn.** An agent ends each step with one clear decision and a recommended
  default, so a short reply moves the work on.
- **Review one change at a time.** Don't batch ten changes into one review.
- **Commit often, and in order.** Docs first, then code. Conventional Commits.
- **Recommend before building** when asked: refine the requirements and decisions first, code
  later.
- **Ask what matters, in one numbered round,** so the answer can be "1. yes 2. no 3. later".
- **Say what is next, in priority order,** and keep a tracker with statuses and dates.
- **Capture thinking as input, not as decisions.** When someone thinks aloud, the agent writes it
  down with an honest assessment of what exists and what it would take.
- **Answer checks from the records** ("is it fully built?", "what does the cost include?", "which
  harness is this?"), never from memory.
- **Plain language:** short sentences, what and why, made-up examples.

## 16. Lessons that became habits

| What happened | Habit it produced |
|---|---|
| A tool missing from the agent's allowlist was refused silently | A test keeps the allowlist equal to the tools the server offers |
| A partial build looked like a full one | Every run records what was built |
| Two aggregation rules were quoted for the same number | The rule is stated with every headline number |
| The first automatic checker flagged correct answers | Look at what a new measure flags before trusting it |
| A cache kept serving results computed before a fix | Restart caches after changing what they compute |
| Matching on text created false facts | Resolve facts the way the system really runs |
| An agent had its tools connected and never used them | Report tool use beside every score |
| A small trial ran far too long because of thousands of failed calls | Look at what is slow before scaling it |

## 17. Starting a new project

1. A short rules file for AI agents (`CLAUDE.md`), pointing to the approach document.
2. An approach document: the bet, the rules you don't bend, how you build, how you measure, the
   evidence rules, how you use agents, lessons learned.
3. A decision-record template and an open-questions list.
4. Requirements, each with a "Why".
5. An evaluation folder: tasks with answer keys (unconfirmed until reviewed) and target metrics.
6. Agents: requirements guardian, evaluation designer, evaluation runner, results auditor.
7. Skills: run an iteration, run an evaluation, report results, change the requirements.
8. A guard hook for sealed evidence and sensitive data.
9. A place to see it working, and a readiness command.
10. A temporary next-steps tracker with statuses and dates.

The `/eval-first-ai:start-project` skill in this repository does these steps for you.

## 18. Rescuing an AI project that is struggling

- **As-is deep dive before opinions.** Reproduce the pipeline end to end, map the real flow from the
  code, and list the gaps with evidence.
- **Two tracks, with dated milestones.** Tactical: fix the top one or two pain points within days.
  Strategic: the foundation (evaluation pipeline, per-component evals, golden dataset) so
  improvement becomes systematic. Make each tactical fix a piece of the foundation.
- **Agree the success metric with the business owner on day one,** and confirm the pain points
  before solving.
- **Have a Plan B, validated first.** If the foundation can't land in time, use a stopgap on the
  hard steps (for example a stronger model or a simpler method), measured on the golden set for
  accuracy and cost before production.
- **A repeatable failure process.** Log every failure in one place, tag its cause, fix the pattern
  (not the case), add it to the golden set, re-run the evals, and release on a schedule.

## Ideas inbox

New ideas land here first, one bullet each, with the date. Move them into a section once they have
proved themselves.

- **Evaluate the evaluator.** Before trusting a model as a judge, measure its agreement with people
  on a sample, and re-check it when the judge model changes. (2026-12-05)
- **Version everything a result depends on together.** Prompts, models, tool descriptions,
  datasets and code get one version id, stored with every result, so any number can be
  reproduced. (2026-12-05)
