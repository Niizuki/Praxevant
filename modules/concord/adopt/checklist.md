# Concord adoption steps

The [general checklist](general-checklist.md) sends you here once files are installed. Copy these steps below it in the adoption record and tick each with evidence.

## Fill in

- [ ] Ask or infer the owner’s technical familiarity, desired involvement, and limits. Record owner-stated facts in `AGENTS.md` with dates, and inferred traits separately (marked *inferred*) in a [collaboration record](../templates/collaboration-record.md) for confirmation. [CONCORD-INVOLVEMENT]
- [ ] Match the conversation style to the owner (`Guided`, `Collaborative`, `Delegated`, or `User-defined`). [CONCORD-CONSULTATION-STYLE]
- [ ] Compile all eight chosen standing directives from [owner settings](../../../adoption/owner-settings.md) into `AGENTS.md`’s `## Owner` section (`Autonomy`, `Fan-out`, `Delivery`, `Merging` including branch deletion, `Outside the project`, `Defects outside the task`, `Rework depth`, and `Candor`), marking any unanswered setting *inferred*. Where the host auto-deletes merged branches, record that instead of asking; otherwise offer to turn it on unless the owner keeps merged branches.
- [ ] Fill in the leftover-branch check in `version-control.md`, whether the host or the agent deletes merged branches: it runs before every deletion of one. Run the reference script [`check_leftover_branch.py`](../tools/check_leftover_branch.py) from a Praxevant checkout, as with `compare_installed.py`, or keep a copy in the project and refresh it on each update. It needs Python 3 and Git; add `--no-gh` where the host has no `gh`, and then look for open pull requests on the host by hand.
- [ ] Where delivery pushes, record the remote and target branch; if there is no remote or write access, record local-only delivery until there is.
- [ ] Set the review round limit in Closing work (`<3>` by default, or risk-based if set by the owner).

## Where disagreements usually arise

Compare review, branching, PR/merge automation, force-pushing, autonomy windows, fan-out limits, outside-project changes, and out-of-task defect fixing against local habits.

Concord allows a safety-checked force push on a task’s own branch. If the project forbids every force push, keep that stricter rule (not a deviation): update step 3 of *Force pushing* in `version-control.md` and the main Git summary so all force pushes wait for the owner after reporting the safety check.

## Check the project

- [ ] List inherited template/project items awaiting confirmation (licence, CI workflows, deployment targets, ignore rules).
- [ ] Record whether a remote, branch protection, and required checks exist, and what “latest target branch” means without a remote. If the host has no branch protection, note that agent rules alone guard `main` and paying for protection is the owner’s call.
