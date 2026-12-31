# Git and publishing

Secondary · Concord. Open this before you commit, push, merge or make anything public, when you finish work, and in an audit of the whole repository or of more than one stage.

| When you | Do this |
| --- | --- |
| start | Fetch, and begin from the latest `<default branch>`. If the work joins another branch, merge the latest `<default branch>` into that branch first, then begin from it. [CONCORD-CHANGES] |
| find changes you did not make | Do not commit, discard or stash them. [CONCORD-CHANGES] |
| commit or push | Look at what is staged first (`git status --short`, `git diff --cached --stat`) and leave out anything generated, built or binary: a pushed file stays in the history. Add a new build or output folder to the ignore rules in the same change. [CONCORD-CHANGES] |
| would discard work, even your own | Prefer a commit, a branch or a revert to commands that lose work, such as `reset --hard`, `checkout --`, `clean`, `branch -D` or dropping a stash (staging-only `git reset --soft` on unpushed local commits is fine). Worktrees of one repository share their stashes. [CONCORD-CHANGES] |
| finish verified work | Commit and push as the main file’s *Delivery* setting says, to a task branch unless you may merge, with a pull request where the project uses them. Check that the remote holds the commit, and report the branch or pull request. If you cannot push, say where the work is saved. [CONCORD-DELIVER] |
| are ready to merge | Run the full check on the exact version you will merge, once its reviews are settled: a fix for a finding makes an earlier run stale. Read the whole diff, and check that no untracked file was left out. [CONCORD-CHANGES] |
| have finished your own pull request | Merge it once it is ready if the *Merging* setting says so, or if you work autonomously and the owner did not keep merges for themselves. Otherwise report it as waiting, or ask, as the setting says. Never merge another person’s work, a pull request the owner asked to review, or one with a failing check. [CONCORD-MERGE] |
| have merged your own work | Clean up its branch as [After a merge](#after-a-merge) says. [CONCORD-MERGE] |
| audit the whole repository or more than one stage, or are asked to tidy it | Sweep stale branches and workspaces as [Sweeping](#sweeping) says. [CONCORD-SWEEP] |
| report the work | Call it delivered only once the host shows it merged. Otherwise say what blocks it and where it waits. [CONCORD-CHANGES] |
| would launch publicly, choose a license or change who can see the repository | Ask first. Permission to merge does not cover it. [CONCORD-PUBLIC] |

## After a merge

Delete the branch you merged unless the owner section says to keep it. [CONCORD-MERGE]

1. **Remote.** Where the host deletes merged branches by itself, delete only what it leaves, such as a branch merged inside another. Check that the host shows it merged and that no other branch or open pull request builds on it, with `<command, such as python check_leftover_branch.py BRANCH>`. Delete as its output says: a plain `git push origin --delete`, never forced, or `git branch -d`, never `-D`, for a branch only in your clone. Report the commit that restores it.
2. **Local.** Remove its worktree and its local branch. `git branch -d` checks against the branch checked out where it runs, so run it where `<default branch>` is checked out and includes the merge. In the current checkout, wait until that is so with nothing uncommitted, and never stash or discard changes to get there.
3. **Using the name again,** as where your tool assigns one branch name for several pull requests: finish step 1 first, then start from the latest `<default branch>` and push normally. After a squash merge the old remote branch would refuse an ordinary push, and a force push is not needed. Where the branch is kept, use a new name.

## Sweeping

List the branches, local and remote, the worktrees and other workspaces made for the repository, with whose each is, whether it is merged, whether it holds uncommitted or untracked changes, its last activity and any open pull request. [CONCORD-SWEEP]

- **In an audit,** stop there and report the list with a recommendation, unless the task or the owner section’s `Reviews` setting allows fixes.
- **Asked to tidy, or where fixes are allowed,** remove agents’ worktrees that hold no uncommitted or untracked changes, are not locked, have had no file modified within a recent window (such as 7 days), and that no running or paused session works in, as far as your tool can show: a paused session finds its folder gone. Worktrees this session created and knows are finished need no window. Keep the branches of all of them, and delete agents’ merged branches unless the owner keeps them.
- **The rest** goes into one question with a recommendation; remove none of it without the owner. If your tool refuses a removal, stop and give the owner the command.

## Force pushing

A force push can erase work on the server. Use one only when an ordinary push will not do. [CONCORD-REWRITE]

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
