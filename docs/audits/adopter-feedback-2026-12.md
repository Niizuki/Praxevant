# Adopter feedback, December 2026

**Date** 2026-12-12 · **Revision read by adopters** `6578ad2` · **Sources** issues #22 to #41 in Niizuki/Praxevant-dev, from two adopting projects, an economy project and a Godot simulation game, and #43 and #45, the first sent through the feedback channel (read against `0b83d29`)

The owner asked for every open feedback issue to be acted on. Each row records what was done. The feedback channel itself came out of #34 and is now the [feedback guide](../../modules/invariant/feedback.md).

| Issue | Kind | Disposition |
| --- | --- | --- |
| #22 Prism should require a lightweight frontend | problem | Changed. Added [TSUI-18](../../modules/prism/specification/conformance.md) and Prism's [adoption section](../../modules/prism/adopt/README.md#a-project-without-a-user-interface). Retired Foundation's EI-DEV-UI so that the rule lives only in Prism. |
| #23 Rationale for every pillar | problem | Changed. [Deciding each pillar](../../adoption/README.md#deciding-each-pillar) asks for one row per pillar with its decision, who decided and why. |
| #24 Persist deferred and limited pillars | problem | Changed. The adoption record keeps each pillar not fully adopted with its trigger, and the main file's new Praxevant section points to it. |
| #25 Retrofit costs before deferring | problem | Changed. Deciding each pillar compares now with later and recommends small steps that avoid rework. |
| #26 Anvil examples carry the older wording | problem | Changed. Anvil's adoption folder, upstream guide and examples now say which form to install in Praxevant. |
| #27 SE-LIF-6 and tests that skip themselves | problem | Changed. SE-LIF-6 and Changing tests cover a skip on a missing prerequisite. |
| #28 Briefing a reviewer with a claim to falsify | positive | Adopted. SIA-AUD-INDEPENDENCE, SDP-ROUNDS, Larger audits and Closing work use claims to falsify and pins. |
| #29 TSUI-16 and language-level paths | problem | Changed. TSUI-16 asks which language forms a source check covers and prefers types and the compiler. Prism's adoption steps say so. |
| #30 Reading Prism found missing accessibility | positive | Adopted. Prism's steps check UI plans for accessibility, and Deciding each pillar runs a pillar's checks before leaving it out. |
| #31 A guarded index against a short root map | problem | Clarified. EKA-PROXIMITY accepts an index as the map but not a crowded root. Folio's steps count root documents. |
| #32 Documentation claims checked by tests | positive | Adopted as EKA-CHECK. |
| #33 Force-pushing contradicts an adopter’s rule | problem | Changed. Concord's steps name force-pushing as a likely disagreement. The decision to allow checked force pushes stands. |
| #34 No route for an outside adopter's entries | problem | Changed. Added PX-FEEDBACK, SIA-FEEDBACK and the feedback guide. SIA-FRICTION entries carry the revision read. |
| #35 Pillars left out at first evaluation | positive | Used as evidence for Deciding each pillar. No rule changed on its own. |
| #36 Ask for a visual direction | problem | Changed. Prism's steps ask one question or record an assumption. |
| #37 Thesis-first repositories | problem | Changed. Added [prose-first repositories](../../adoption/README.md#repositories-whose-main-artifact-is-prose), Anvil's Checking claims in prose, and rows in Closing work and Documentation. |
| #38 Folio's checklist found four gaps | positive | Used as evidence for running a pillar's checks before leaving it out. Folio's steps now also count root documents. |
| #39 Keystone mostly held already | positive | No change. The checklist step on version locations worked as intended. The rules not yet weighed remain the adopter's to evaluate. |
| #40 Local verification before metered CI | problem | Changed. Added EI-PIPELINE. EI-WARNINGS asks for the same setting locally and in any CI. |
| #41 Links are required but not checked | problem | Adopted. EKA-CHECK carries the adopter's contract for a link check, and Folio's steps check links during adoption. |
| #43 The regular level does not evaluate rules in real work | problem | Changed. The regular level adds a continuous [in-use evaluation](../../modules/invariant/feedback.md#in-use-evaluation) of real tasks, summarized after the first three and then every ten as a problem and a positive issue. The owner asked for it to run continuously rather than end after three tasks. |
| #45 Nothing checks in use which task files agents load | problem | Changed. The in-use evaluation adds a load line on a sample of real tasks, from the agent’s tool calls: files opened, needed, missed and mostly unneeded, with the likely cause. It is sent with the periodic summary. |

## Limits

The adoption trials were not run for these changes. The [trials](../../trials/README.md) require them before the next release, because the adoption procedure, the primary template and several `adopt` folders changed. Praxevant’s own link check now requires tracked targets with exact case and reports destinations with a raw space. It still reads Markdown with regular expressions rather than a maintained CommonMark parser, and its self-test was not compared with GitHub’s renderer, so it meets EKA-CHECK only in part.
