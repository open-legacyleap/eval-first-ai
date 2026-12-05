---
name: decision-record
description: Record a decision as an ADR and update the requirements in the same change as the code - find the requirement, never weaken it silently, write the record (context with evidence, options, numbered decision, consequences), mark undecided points [NEEDS INPUT], and keep open questions current. Use when code adds or changes behaviour, when a choice is made between options, or when an open question is settled.
---

# Record a decision

Template: `docs/adr/0000-template.md` (or `${CLAUDE_PLUGIN_ROOT}/templates/docs/adr/0000-template.md`).
Principles: `${CLAUDE_PLUGIN_ROOT}/PRINCIPLES.md` section 4.

1. **Find the requirement** the change touches, and read its *Why*.
2. **Never weaken a requirement silently.** If the change departs from one, stop and add it to
   `docs/open-questions.md` for the decision owner. Don't rewrite the requirement to fit the code.
3. **Present options with a recommendation** and the principle behind it, if the decision isn't
   made yet. The person chooses.
4. **Write the record** `docs/adr/NNNN-<slug>.md` (next number): Status, Date, Deciders,
   Requirement refs, Related; Context (the problem, with evidence); Options; Decision (numbered,
   specific); Consequences (measured cost, what is still open). Use made-up examples; no customer
   names or code. Agents write `Proposed`; a person accepts.
5. **Update the requirements** in the same change: what the capability does, its rule, and *Why*.
   Mark undecided points `[NEEDS INPUT]` and keep them behind a setting in code.
6. **Check claims against the code.** Anything described as built must exist; quote only measured
   numbers.
7. **Bookkeeping:** tick the item in `docs/open-questions.md`; un-skip any invariant test whose
   stage has landed.
