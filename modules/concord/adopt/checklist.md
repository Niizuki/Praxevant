# Concord adoption steps

The [general checklist](general-checklist.md) sends you here once files are installed. Copy these steps below it in the adoption record and tick each with evidence.

## Fill in

- [ ] Infer the owner’s technical familiarity, desired involvement, and limits, without asking. Record owner-stated facts in `AGENTS.md` with dates, and inferred traits separately (marked *inferred*) in a [collaboration record](../templates/collaboration-record.md), where the owner can correct them. Name its path in `decisions.md`. [CONCORD-INVOLVEMENT]
- [ ] Match the conversation style to the owner (`Guided`, `Collaborative`, `Delegated`, or `User-defined`). [CONCORD-CONSULTATION-STYLE]
- [ ] Where the host auto-deletes merged branches, record that; otherwise propose turning it on in the final report. In a project that squash- or rebase-merges, the leftover-branch check below keeps every merged branch, because it cannot prove such a merge, so there only the host’s deletion makes the default *Merging* setting work.
- [ ] Fill in the leftover-branch check in `version-control.md`, whether the host or the agent deletes merged branches: it runs before every deletion of one. Run the reference script [`check_leftover_branch.py`](../tools/check_leftover_branch.py) from a Praxevant checkout, as with `compare_installed.py`, or keep a copy in the project and refresh it on each update. It needs Python 3.10 and Git; add `--no-gh` where the host has no `gh`, and then look for open pull requests on the host by hand.
- [ ] Fill in where open questions and observations are recorded, in Decisions: the open-records index, or the status file where Compass is not adopted.
- [ ] Set the review round limit in Closing work (`<3>` by default, or risk-based or set per area by its role if the owner sets it).

## Where disagreements usually arise

Compare review, branching, PR/merge automation, force-pushing, autonomy windows, fan-out limits, outside-project changes, and out-of-task defect fixing against local habits.

Concord allows a safety-checked force push on a task’s own branch. If the project forbids every force push, keep that stricter rule, which conforms, and list the changed lines under `--deviations`: update step 3 of *Force pushing* in `version-control.md`, the main Git summary and the *Git & public* line of the main file’s waiting list so all force pushes wait for the owner after reporting the safety check.

## Check the project

- [ ] List inherited template/project items awaiting confirmation (licence, CI workflows, deployment targets, ignore rules).
- [ ] Record whether a remote, branch protection, and required checks exist, and what “latest target branch” means without a remote. If the host has no branch protection, note that agent rules alone guard `main` and paying for protection is the owner’s call.
