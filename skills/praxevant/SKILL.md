---
name: praxevant
description: Installs Praxevant, a set of working rules for AI coding agents, into the current project, or updates a copy already installed there. Use when the user asks to adopt, install, set up, try or update Praxevant, asks for a light adoption of it, or asks whether a project's copy is current. Not for ordinary work in a project that already follows Praxevant.
license: CC0-1.0 OR MIT
---

# Praxevant: install or update

This skill gets the source and opens the right guide. The guides hold every step and rule, so follow them as written and do not work from this page alone.

## 1. Get the source

- Use the copy the user names, or one at `../praxevant`. Fetch its branches and tags, and leave its checked-out files as they are unless the user agrees.
- Without one, clone `https://github.com/Niizuki/Praxevant.git` into the system's temporary folder, with its full history, because an update compares two revisions. Use no other address unless the user gives it.
- Work from the newest release tag, such as `v0.2.5`, unless the user names another revision; a copy without tags is used as it is. In the user's own copy, read it through a separate worktree in the temporary folder if something else is checked out.

## 2. Choose the guide

Look in the project's main instruction file, usually `AGENTS.md`, for a `## Praxevant` section, which names the installed revision, and usually in `docs/adoption/` for the adoption record.

| The project | The user asked to | Follow in the source |
| --- | --- | --- |
| has no Praxevant | adopt, install, set up or try it | `adoption/README.md`, from the top |
| has no Praxevant | adopt it lightly | the same file, with its section *Light adoption* |
| has Praxevant | update it, or adopt it again | the same file, section *Updating an existing adoption* |
| has Praxevant | say whether it is current | Compare the installed revision with the newest release and sum up `CHANGELOG.md` between them in plain words. Change nothing. |
| either | explain or evaluate it | `README.md`. Change nothing. |

Read the guide to its end before you start. If the source does not hold the installed revision, ask the user which repository does.

## 3. Finish

Report as the guide says, in plain words. If the source's `skills/praxevant/SKILL.md` differs from this file, say so and offer to replace this one. Remove a temporary copy you made once nothing needs it.
