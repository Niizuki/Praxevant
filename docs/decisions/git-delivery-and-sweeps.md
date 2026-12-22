# Git delivery and workspace sweeps

**Date** 2026-12-11 · **Updated** 2026-12-22 · **Status** Accepted

## Force pushing is checked, not forbidden

*Recorded 2026-12-11.*

A force push is sometimes necessary. Agents report the need and verify that it is safe. With the owner present they wait for approval. Working on their own, they go ahead once it is verified safe. Main and shared branches stay off limits; since 2026-12-22 that is on the [never list](owner-settings-and-authority.md#three-decision-zones), which only the owner can change. A project that forbids force pushing outright keeps its rule, which is stricter and conforms.

## Merging is a setting of its own, and autonomy merges by default

*Recorded 2026-12-12.*

Delivery stopped at pushing, and merging fell back to the general authority of AEC-CHANGES, so whether an agent merged its finished work depended on reading two rules together, and an autonomous run left finished work as stacked, unmerged branches. The owner chose to make merging a fourth standing setting (AEC-MERGE): merge when ready, leave for the owner or ask each time. With the owner, the default leaves the merge to them, as before. Under autonomy the default merges the agent’s own work once its checks pass, unless the owner kept merges for themselves. Another person’s work, a pull request the owner asked to review, failing checks and protection never qualify, and release keeps its own authority. This repository’s own rule to merge a finished pull request once its checks pass is the “merge when ready” choice.

## The sweep removes clean worktrees, and a host's deletion counts as the choice

*Recorded 2026-12-12.*

A sweep in one project found 121 agent worktrees, most of them reviewers' worktrees whose branches are never merged (#209), and another found that a host's automatic deletion left stacked and local branches behind (#210). Removing a worktree that holds nothing uncommitted loses nothing, so the sweep removes agents' clean worktrees that no running session uses and keeps their branches. Branches are still deleted only when merged and allowed, which [became the default the next day](#merged-branches-are-deleted-by-default-and-pull-requests-opened). A host that deletes merged branches by itself is recorded as the choice to delete, and agents remove what it leaves.

## An audit lists workspaces and removes none

*Recorded 2026-12-22 (#390, changing part of the sweep above).*

A review or audit changes nothing by default, yet the sweep that belongs to an audit removed clean worktrees after 24 hours, so the two rules contradicted each other. A clean worktree loses no work when it goes, but a paused session finds its folder gone. An audit now lists what is stale and recommends, and removes only where its task or the *Reviews* setting allows fixes. When asked to tidy, agents still remove clean worktrees, after 7 days and never where a running or paused session works, as far as the harness can show.

## Merged branches are deleted by default, and pull requests opened

*Updated 2026-12-13 (superseding [keeping merged branches by default](../archive/decisions/merged-branches-kept-by-default.md)).*

The owner of one adopting project ruled that merged task branches should be deleted and asked for that as the default (#227). Owners in two other projects had chosen the same when asked (#208, #210). The owner here agreed, reversing the default of 2026-12-12. Without a recorded choice, agents delete their own merged branch once the host shows it merged and nothing builds on it, and owners can still choose to keep. Where the host does not delete merged branches by itself, the adoption offers to have the owner turn that on. In the same project an agent pushed under "merge when ready" and left the work unmerged, because nothing told it to open a pull request (#228). Delivery now opens one where the project merges through pull requests. Merging with the owner present still defaults to leaving the merge to the owner.
