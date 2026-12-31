# Invariant

![Invariant](../../identity/invariant.svg)

**Specification Integrity Architecture** is part of Praxevant’s [**Agent OS Kernel**](../../specification.md#two-sets). It is a peer pillar governing the integrity of the umbrella, each pillar and itself. Other specification ecosystems can adopt it independently. The ecosystem sets its conventions and each domain owner sets its technical guarantees. Invariant tests whether those choices are expressed, composed and followed faithfully.

## Foundational · Specification integrity

| Aspect | What to establish |
| --- | --- |
| **INVARIANT-STRUCTURE** Structure | Require explicit purpose, scope, exclusions, prerequisites, terms, rationale, normative rules, exceptions, adoption path, verification, relationships and change history — plus operational agent instructions and counterexamples where interpretation matters — organized proportionately to the reader. |
| **INVARIANT-MEANING** Meaning | Trace each requirement to its real guarantee: triggers, strength, scope, exceptions, edge cases, loopholes and observable completion checks, separating normative rules from illustrative examples. |
| **INVARIANT-COMPOSITION** Composition | Verify both standalone use and cross-pillar composition, linking shared contracts to their owners and resolving authority conflicts through the [composition specification](../../specification.md). |
| **INVARIANT-EVOLUTION** Evolution | Track changed guarantees, adoption classes, compatibility, effective revisions, migration notes and disclosure of new defaults; update downstream instructions, examples, links and dependent pillars together. |
| **INVARIANT-LOADING** Loading | An installed rule binds only once it is read. An agent reads the main file whole, opens the task files its work matches before starting and again whenever the work reaches a new kind, and reads each to its end. |
| **INVARIANT-RELOAD** Reloading | After a context compaction an agent opens the task files its remaining work needs, and the references they send it to, before its next edit, commit or delegate, and says in one line which. Reviews in several projects found that agents reload where a step visibly starts and miss it where work simply continues, because a harness restores the main file by itself and nothing shows that the task files are gone. |
| **INVARIANT-TRANSMISSION** Transmission | Follow [instruction authoring and verification](instructions.md) from entry point to project files to observable session behavior. When instructions change mid-session, re-read changed files from disk before continuing and tell subsequent delegates to read `AGENTS.md` from disk because preloaded session copies go stale. |

Apply the same checks to changes in Invariant. Define scope, evidence and completion once for the review. Record failures as findings and use the normal remediation path.

## Review classification

**INVARIANT-CLASSIFY** Use the [composition classes](../../specification.md#adoption-classes) at the scope of each guarantee. Ask what would fail if the rule were removed. Test whether a concrete alternative preserves the same purpose and guarantees. A preference needs a rationale, benefits, trade-offs and circumstances favoring the alternative. If reasonable doubt about necessity remains, presume Foundational and record what would resolve it. Review for both inflated necessity and weakened guarantees when the specification evolves.

**INVARIANT-IDENTITY** Give every obligation an ID of its own, one obligation to an ID, as [FOLIO-NAME](../folio/README.md#opinionated--organize-by-domain-and-proximity) says of names in general; an obligation without one is a defect, because no check can miss what has no name. Split an ID that holds several when a change next touches it. Check each excludable requirement’s stable ID, scope and dependencies. Carry the identity through renames and splits by recording the mapping and reviewing the change with affected adopters. Verify that a persisted user exclusion affects only its intended scope. A change to one preference cannot silently break another adopted guarantee. A project-specific gap belongs in its adoption record.

INVARIANT-IDENTITY was an unnamed paragraph under INVARIANT-CLASSIFY until 2026-12-23. A profile that met or excluded INVARIANT-CLASSIFY before then covered both.

## Review pillar boundaries

**INVARIANT-BOUNDARY** Revisit distinctiveness when new capabilities or recurring overlap emerge. Identify the purpose, cohesive body of requirements, independent utility and boundary of a proposed pillar. Compare the cost of separation with the cost to an existing pillar’s cohesion. Favor extending an existing owner when separation lacks a clear benefit. Reach a reasoned decision to retain, refine, transfer, consolidate or retire responsibilities.

Different guarantees may govern one capability. For example, a diagnostic operation can involve an application contract, an authorization decision and a verification obligation. Trace each once. Link legitimate dependencies. Consolidate duplicate rules and escalate competing ownership. During a specification audit also test whether a stronger default or a missing responsibility would make the pillar more useful in practice. Present material additions for decision with their rationale, trade-offs and composition effects.

## Advocated · Feedback on rules

**INVARIANT-FRICTION** Record when a rule could not be applied without guessing, contradicted another rule, cost work without visible benefit, or caught a real mistake, and when a practice of the project worked that the rules lack or hold in a weaker form. This covers the project’s own rules as well as those it adopted. Give the date, the revision of the rules read, the rule’s ID and whether it is a problem or positive. Describe the situation rather than rating the rule, because an agent tends to agree with the rules it works under and never sees what would have happened without them, so a bare rating tells the owner nothing. Without one of these triggers, write nothing. The one exception is the [in-use evaluation](feedback.md#in-use-evaluation) under INVARIANT-IN-USE at the regular level, whose reviews are written at checkpoints rather than on a trigger. The owner of the rules reviews the entries and records what was done about each.

## Feedback to Praxevant

**INVARIANT-FEEDBACK** Send feedback on Praxevant’s rules to Praxevant only at the level the owner chose under [CORE-FEEDBACK](../../specification.md#feedback-to-praxevant), through the channel and in the format of the [feedback guide](feedback.md), each issue marked as a problem or positive. This applies in every adoption that chose a level, whether or not Invariant is adopted.

**INVARIANT-IN-USE** At the regular level, review a sample of finished work at each checkpoint for as long as the level stays regular: whether the installed rules helped or hindered, and whether agents opened the instruction files their work needed. Take both from the sessions’ tool calls, not from the agents’ own accounts, and send each review as a summary. Its [installed file](instructions/reference/in-use-review.md) is left out below the regular level.

INVARIANT-IN-USE was part of INVARIANT-FEEDBACK until 2026-12-31, and INVARIANT-LOADING and INVARIANT-RELOAD were an unnamed paragraph of the main file. A profile that excluded INVARIANT-FEEDBACK before then excluded INVARIANT-IN-USE too.

## Conformance

**INVARIANT-DECLARE** A declaration identifies scope, revision, applicable rules, exclusions, deviations, verified outcomes, review date and confidence limits. Use evidence from the target system and behavior. Record actual reviewer independence and any outstanding migration. The [adoption record](../../adoption/templates/adoption-record.md) captures the result. See the [audit method](../compass/audits.md) and [adoption entry point](adopt/README.md). For this distribution, the [repository adoption record](../../docs/adoption.md) and [change history](../../CHANGELOG.md) identify the revision.

Licence: part of Praxevant, under [CC0 1.0 or MIT](../../README.md#licence).
