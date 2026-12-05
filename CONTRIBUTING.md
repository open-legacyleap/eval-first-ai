# Contributing

Thanks for helping improve eval-first-ai.

## Adding a principle

1. Add it to the **Ideas inbox** at the end of `PRINCIPLES.md`: one bullet, with a short bold claim,
   then one or two sentences on what to do and why, and the date.
2. Once it has proved itself in real work, move it into the section it belongs to.
3. Keep it about building AI solutions. Use made-up examples; never include customer material,
   names or credentials.

## Changing skills, agents or the hook

- Keep each skill a checklist for one recurring piece of work, and each agent to one concern with
  the narrowest tools it needs.
- Hook changes need tests in `tests/test_guard.py`.
- Before opening a pull request:

  ```bash
  python3 -m unittest discover -s tests
  claude plugin validate .
  ```

## Commits

[Conventional Commits](https://www.conventionalcommits.org): `type(scope): subject`, for example
`feat(skills): add a regression-check skill` or `docs(principles): clarify paired comparisons`.
Add an entry to `CHANGELOG.md` under *Unreleased*.
