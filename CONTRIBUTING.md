# Contributing

Thanks for helping improve eval-first-ai. Principles get better when people who build AI systems
add what they learned the hard way, so contributions of every size are welcome: a new principle, a
sharper example, a fix to a skill, or a test for the guard hook.

## Ways to contribute

- **Propose a principle.** Open a [principle issue](https://github.com/open-legacyleap/eval-first-ai/issues/new?template=new-principle.yml), or
  send a pull request that adds it to the **Ideas inbox** at the end of `PRINCIPLES.md`.
- **Improve the plugin.** Skills, agents, templates and the guard hook: open an
  [issue](https://github.com/open-legacyleap/eval-first-ai/issues/new?template=improvement.yml) or a pull request.
- **Share how you used it.** An issue describing what worked and what didn't, on what kind of
  system, helps more than you'd think.
- Issues labelled `good first issue` are a good place to start.

## Adding a principle

1. Add it to the **Ideas inbox** at the end of `PRINCIPLES.md`: one bullet with a short bold claim,
   then one or two sentences on what to do and why, and the date.
2. Once it has proved itself in real work, it moves into the section it belongs to, and into
   *The principles in short* if it is one of the main ideas.
3. If it can be enforced or made repeatable, say how: a skill step, an agent rule, a template field
   or a hook check.
4. Keep it about building AI solutions, not general team behaviour. Use made-up examples; never
   include customer material, names or credentials.

## Changing skills, agents or the hook

- Keep each skill a checklist for one recurring piece of work, and each agent to one concern with
  the narrowest tools it needs.
- Try a skill change on a small made-up project before opening the pull request, and say what you
  tried.
- Hook changes need tests in `tests/test_guard.py`. The hook uses only the Python standard library.

## Pull requests

1. Fork the repository and create a branch from `main`.
2. Make the change, then run:

   ```bash
   python3 -m unittest discover -s tests
   claude plugin validate .
   ```

3. Add an entry to `CHANGELOG.md` under *Unreleased*.
4. Open the pull request and fill in the template. Small, focused pull requests are reviewed
   fastest.

Commits follow [Conventional Commits](https://www.conventionalcommits.org): `type(scope): subject`,
for example `feat(skills): add a regression-check skill` or
`docs(principles): clarify paired comparisons`.

## Licence

By contributing, you agree that your contributions are licensed under the
[Apache License 2.0](LICENSE), as section 5 of the licence describes.
