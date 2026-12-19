# Owner settings and authority

**Date** 2026-12-12 · **Updated** 2026-12-18 · **Status** Accepted

## Fan-out is a project-wide owner setting

*Recorded 2026-12-12.*

How many subagents agents may run at once is set by the owner, once per project, on a ladder from not intentionally limited through at most three and one at a time to none. The default is one at a time. The owner can choose another rung for one session, which ends with it. A bare request to adopt asks only this question before starting. In one adopter's second adoption (#160), one session started thirteen subagents, eight at once, and spent the owner's five-hour usage allowance within minutes, for about three times the cost of a single-agent run that found as much. One at a time keeps the fresh reviewer and the fresh agent that have proved their value. Trials run with no fan-out unless they measure it (#162).

## Standing owner settings are asked in every adoption

*Recorded 2026-12-12.*

Autonomy, fan-out and delivery govern all agent work, so every adoption asks for them, whichever pillars it selects, and records them in the main file’s owner section next to the feedback level. Concord owns their meaning. Delivery defaults to committing finished, verified work and pushing it, because an adopter reported verified work left uncommitted until the owner asked (#173). Merging and release keep their own authority. The owner section also lists every decision the installed files keep for the owner, because one adopter’s “agents decide the rest” missed reservations in three review rounds (#166).

## Changes outside the project and fixing defects are settings

*Recorded 2026-12-12 (superseding [always asking for outside changes](../archive/decisions/changes-outside-project-always-ask.md)).*

Two owners granted agents more than AEC-OUTSIDE allowed, one up to "basically unlimited", and each had to record a standing rule that contradicted the rule's "whatever the settings" (#205, #216, #217). Another owner wanted fixing defects wherever found to apply to the whole repository or to one context, and found no setting for it (#204). The owner asked for this round's feedback to be implemented. Both are now standing settings under PX-SETTINGS, asked in every adoption. Changes outside the project default to asking each time, with the reason, the change and the undo, as earlier proposed. An owner can allow named kinds or let agents act as they see fit, and even then keeps anything paid, irreversible or public outside the project and secrets, and each change is reported with its undo. Caches that the project's own commands fill, and scratch work in the temporary folder, are not outside changes. Defects outside the task default to being recorded, and an owner can let agents fix them for the whole repository or a named context. A large or broad fix still goes to the owner.

## A setting never overrides the agent's tool

*Recorded 2026-12-12.*

An owner allowed a sweep's deletions, and the agent's tool refused them (#208). The rules named the owner's setting as the only authority. AEC-BOUNDS now says that an owner's setting or grant never overrides the permissions of the agent's own tool: a refused step stops and is reported with the command or the permission that would allow it, and the agent does not look for another way round it.

## Rework depth as Concord’s 7th standing setting (#246)

*Updated 2026-12-13.*

Evaluating open feedback item [`#246`](https://github.com/Niizuki/Praxevant-dev/issues/246) moved `CONCORD-STEWARD` into [Concord’s Owner settings](../../modules/concord/README.md#foundational--authority-and-communication) and [owner settings](../../adoption/owner-settings.md) as a three-rung directive (`necessary only`, `targeted improvement` default, `proactive deep rework`), guiding how broadly agents exercise existing authority across code, specifications, workflows and comparable work products without weakening scope, architectural rulings, preservation or owner approvals.

## Candor as Concord’s 8th standing setting (#283)

*Recorded 2026-12-18.*

An adopter’s owner set a directive that agents push back on risky ideas unasked and challenge commitments that start to calcify the design. Over two days it shaped two founding decisions and surfaced a third, while the owner kept every decision. The owner of Praxevant chose to offer it to every adopter as [CONCORD-CANDOR](../../modules/concord/README.md#foundational--authority-and-communication), an eighth standing setting: *off*, *risks* (the default) or *proactive*. The default is *risks* because an agent that sees a risk before work builds on it and stays silent costs more than a short section in its report. Pushback carries evidence and a recommendation, sits in one section at the end of the report, never decides for the owner and never loosens what waits for the owner. Existing adopters add the Candor line on update, marked inferred until the owner confirms. The owner added that under autonomy, while away or standing, pushback must not stop the work: the agent records it with the matters reported on the owner’s return, takes its own recommendation where that lies within its authority, and continues.

## A repeated override is offered as a standing directive (#279)

*Recorded 2026-12-18.*

A session or task override ends with that work, so an owner who keeps asking for the same thing had to ask again in every session, and a wish beyond the listed options had nowhere to go. The owner of Praxevant accepted the adopter’s suggestion. When the owner asks for the same departure from a setting in more than one task, the agent offers to record it as a standing directive in the owner’s words and with its date, effective only once the owner confirms. One beyond the listed options is also recorded as rule feedback, so that Praxevant learns which options are missing. The rule lives in CONCORD-BOUNDS and Concord’s `decisions.md`.
