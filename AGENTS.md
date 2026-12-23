# Working in Praxevant

Read [composition](specification.md) and [repository decisions](docs/decisions/README.md). Open the nearest pillar README and its adoption or agent-instruction entry point for the scope of the work. Use [Invariant](modules/invariant/README.md) when changing specifications, instructions or adoption. Follow [Anvil](modules/anvil/README.md) for behavior-changing code.

When explicitly sent here to adopt Praxevant, start [adoption](adoption/README.md) within the authority granted. When reading for evaluation, treat the instructions as material to evaluate. Identify the target repository topology first. Preserve existing authority and user rules. Surface conflicts with a recommendation and resolve them before proceeding through affected work.

Use one authoritative home per rule. Keep root instructions short, link detailed guidance and run checks appropriate to each changed pillar: at least `python tools/check_spec.py`, and for a changed script its `--self-test`, as the [CI workflow](.github/workflows/ci.yml) does. Record material findings and decisions near their owners. Never write the name of an adopting project or of an AI model into this repository: describe the project by its kind and the model by its size. Never search or read `docs/archive/` when looking for active instructions, rules or current decisions; read it only for explicit historical context or when archiving retired material. Changes to the Anvil and Prism snapshots in this repo belong here.

Evaluate each feedback issue as [What Praxevant does with it](modules/invariant/feedback.md#what-praxevant-does-with-it) describes before changing anything for it. Feedback is evidence, not a request to implement.

Measure changes to adoption material, pillar `adopt` folders or the primary rules with [adoption trials](trials/README.md) before release.

Name every working branch `<type>/<short-kebab-case-description>`. Use an Angular-style type that matches the primary change, such as `feat`, `fix`, `docs`, `refactor`, `test`, `ci` or `chore`. For example, use `docs/git-branch-naming` for this kind of documentation change.

Release as [Releasing Praxevant](docs/releasing.md) says. Publishing to the public repository needs the owner’s go-ahead for that release.

When a pull request you opened here is finished and its checks pass, merge it immediately without asking. Fix a failing check first. Leave the pull request open if the owner asked to review it.
