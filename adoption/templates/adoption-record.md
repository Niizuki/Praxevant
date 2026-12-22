# Praxevant adoption record

The record is history, for people. What agents need during ordinary tasks goes in the short [status file](#status-file), which the main file names.

- Date and owner
- Target repository, services or domains and the repository topology decision
- Intent, scope, exclusions and existing obligations
- Umbrella revision with its exact commit, each selected pillar and profile, and the revision of any pillar a partial update left behind
- Applicable foundational requirements and evidence
- One row per pillar (grouped or labeled by set: **Agent OS Kernel** and **Engineering Pillars**) with its decision, who decided, the reason, what is left open and when to revisit, as [Deciding each pillar](../README.md#deciding-each-pillar) describes. For each pillar not fully adopted: the revision reviewed, proposed or approved, scope, the now-or-later trade-off, prerequisites, remaining work, owner and revisit trigger
- Owner settings: every setting in [owner settings](../owner-settings.md), each with what was installed and its scope, who chose it and when or that it is inferred, and the alternatives the owner could choose instead; and each pillar decision taken at its default, with its alternatives
- Project decisions and texts the adoption superseded or answered, each with its new status and successor
- Feedback to Praxevant: the level the owner chose, the date and who answered, or that the question is open
- Deviations: each Praxevant rule kept in the project’s own wording, with the file, the ID and the reason, and every other departure from the copied files. One that takes something away from a rule is an exception: give its date, who decided it and when it ends, as `CONCORD-EXCEPTION` says
- Each Opinionated ID with its [status](#statuses), its disclosure, user-authorized exclusions or replacements, source revision, rationale, dependencies and effect. Preserve unmapped prior choices for resolution during updates.
- Advocated items evaluated and proposed, Recommended items selected and why, Informative references independently evaluated
- The adoption [checklist](../README.md#checklist), then one section per selected pillar with its decisions about files, its general checklist and its own steps. Tick each item and write its evidence next to it, or mark it unexercised with the reason
- Instruction entry points and local authorities, and whether each agent tool the project uses loads them by itself
- Verification commands, outcomes, fresh-agent starting context and observed behavior, scenario limits and evidence links
- At the regular feedback level, the [in-use evaluation](../../modules/invariant/feedback.md#in-use-evaluation): the revision it started from and the checkpoints. The date and links of the last review are kept in the status file
- Conflicts, conformance gaps and disposition
- Latest scoped review, coverage limits and freshness triggers

## Status file

A short file, such as `docs/adoption/status.md`, that agents read during ordinary work. Agents consult it on tasks, so it is held to the length of installed instructions. Keep only what is live, each item a line or two with a link to its section of the record:

- Each pillar, file or rule not adopted, with what would bring it in and its revisit trigger
- Unmet requirements, with what would meet them
- Exceptions to a rule that are in force beyond one task, each with its reason, date, who decided it and when it ends, *permanent* where the owner chose that, or *no end recorded* for an older one. Remove one that has ended (`CONCORD-EXCEPTION`)
- The alignment item while the project is in alignment: that it is to be evaluated, or the alignment task with what is unaligned, pillar by pillar. Remove it once the project is aligned
- Questions and proposals awaiting the owner
- At the regular feedback level, the date and links of the last in-use review, and how many merged pull requests make the next one due. Only the reviewer changes this line

Remove an item once it is settled, and record the outcome in the record.

## Statuses

Give each requirement exactly one status for the project as it is now.

| Status | Use it when |
| --- | --- |
| Met | Evidence shows the project satisfies it. Name the evidence. |
| Unmet | It applies now and the project does not satisfy it. This is a conformance gap, even when work on it is planned. |
| Waiting | It cannot apply until a named event, such as adopting a tracker or publishing a package. |
| Inapplicable | It can never apply to this project. Give the reason. |
| Excluded | The owner excluded or replaced it. Record the scope and the dependent guarantees. Excluding a Foundational requirement leaves a conformance gap in that scope, so say so. |
| Unknown | Nobody has assessed it. Say what would assess it. |

A rule about the project’s state, such as where versions live, gets the status of the project as it is. A rule about how agents work, such as writing the test first, is met only when an agent was seen following it, for example in the fresh-agent trial, and unknown until then. Waiting is for a named event in the project, never for “the next task”. Installing a rule is not the same as meeting it, and instructions are never described as enforcement.
