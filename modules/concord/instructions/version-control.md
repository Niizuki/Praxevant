# Git and publishing

Secondary · Concord. Open this before you commit, push, merge or make anything public, when you finish work, and in an audit of the whole repository or of more than one stage.

| When you | Do this |
| --- | --- |
| start | Fetch, and begin from the latest `<default branch>`. If the work joins another branch, merge the latest `<default branch>` into that branch first, then begin from it. [CONCORD-CHANGES] |
| find changes you did not make | Leave them alone. Do not commit, discard or stash them. [CONCORD-CHANGES] |
| commit or push | Look at what is staged first, such as `git status --short` and `git diff --cached --stat`, and leave out anything generated, built or binary: a pushed file stays in the branch’s history. When the work adds a build or output folder, add it to the ignore rules in the same change. [CONCORD-CHANGES] |
| would discard work, even your own | Prefer a commit, a branch or a revert to commands that discard or lose work, such as `reset --hard`, `checkout --`, `clean`, `branch -D` or dropping a stash (staging-only `git reset --soft` on unpushed local commits is fine). Worktrees of one repository share their stashes. [CONCORD-CHANGES] |
| finish verified work | Commit it and push its branch, as the owner section of the main file sets. Push a task branch rather than a shared one unless you may merge. Where the project uses pull requests, open one for it. Check that the remote holds the commit, and report the branch or pull request. If you cannot push, say where the work is saved. [CONCORD-DELIVER] |
| are ready to merge | Run the full check on the exact version you will merge. Read the whole diff, and check that no untracked file was left out. Never get around branch protection or a required review. [CONCORD-CHANGES] |
| have finished your own pull request | Merge it once it is ready if the owner section’s merge setting says so, or if you work autonomously and the owner did not keep merges for themselves. Otherwise report it as waiting for the owner, or ask, as the setting says. Never merge another person’s work or a pull request the owner asked to review. If a check fails, fix it rather than getting around it. [CONCORD-MERGE] |
| have merged your own work | Delete its branch unless the owner section says to keep it. Where the host deletes merged branches by itself, delete only what it leaves, such as a branch merged inside another. First check that the host shows it merged and that no other branch or open pull request builds on it, with `<command, such as python check_leftover_branch.py BRANCH>`. Delete as its output says: a plain `git push origin --delete`, never forced, or `git branch -d`, never `-D`, for a branch only in your clone. Report the commit that restores it. Then remove its local branch and its worktree. `git branch -d` checks the branch against the branch checked out where it runs, so run it where `<default branch>` is checked out and includes the merge. If you worked in the current checkout, delete the local branch only once that checkout is back on `<default branch>` with nothing uncommitted. Never stash or discard changes to get there. [CONCORD-MERGE] |
| audit the whole repository or more than one stage, or are asked to tidy it | Sweep stale branches and workspaces. List the branches, local and remote, the worktrees and other workspaces made for it, with whose each is, whether it is merged, whether it holds uncommitted or untracked changes, its last activity and any open pull request. In an audit, stop there and report the list with a recommendation, unless the task or the owner section’s `Reviews` setting allows fixes. Asked to tidy, or where fixes are allowed, remove agents’ worktrees that hold no uncommitted or untracked changes, are not locked, have had no file modified within a recent window (such as 7 days), and that no running or paused session works in, as far as your tool can show: a paused session finds its folder gone. Worktrees this session created and knows are finished need no window. Keep the branches of all of them, and delete agents’ merged branches unless the owner keeps them. Report the rest with a recommendation, in one question, and remove none of it without the owner. If your tool refuses a removal, stop and give the owner the command. [CONCORD-SWEEP] |
| report the work | Call it delivered only once it is merged, as the host shows where there is one. Otherwise say what blocks it and where it waits. [CONCORD-CHANGES] |
| would launch publicly, choose a license or change who can see the repository | Ask first. Permission to merge does not cover it. [CONCORD-PUBLIC] |

## Force pushing

A force push replaces what is on the server, so it can erase work. Use one only when an ordinary push will not do. [CONCORD-REWRITE]

1. **Report the need.** Say why, and which commits it would remove.
2. **Check that it is safe.** Fetch first. All of these must be true:
   - The branch is only for your task. Main, release and shared branches never qualify.
   - None of the removed commits holds someone else’s work.
   - No other person or agent is building on the branch.
   - The branch’s protection allows it.
3. **Decide.**
   - The owner is present: give them the result and wait for approval.
   - You are working on your own with their permission: if all four hold, go ahead and report it afterwards.
   - It is unsafe, or you cannot tell: do not push. Report it and carry on with other work.
4. **Push carefully.** Note the commit being replaced, so that it can be restored. Use `git push --force-with-lease=BRANCH:COMMIT origin BRANCH`, where COMMIT is the one you checked. Git then refuses if someone has pushed since.
