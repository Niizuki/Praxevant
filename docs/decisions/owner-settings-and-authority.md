# Owner settings and authority

**Date** 2026-12-12 · **Updated** 2026-12-31 · **Status** Accepted

## A briefed reviewer may correct wording

*Recorded 2026-12-31.*

Since 0.2.7 a reviewer another agent briefed changed nothing. The owner decided on 2026-12-26 that a reviewer may fix wording, and that this goes for all agents (#407). It holds in every project, under either *Reviews* option, for the briefing agent’s own unfinished work, because that agent could make the same correction itself. For work the owner asked to have reviewed, the *Reviews* setting still decides, so an owner’s *report only* keeps the meaning it had when they chose it. A change of meaning is always reported.

## Fan-out is a project-wide owner setting

*Recorded 2026-12-12.*

How many subagents agents may run at once is set by the owner, once per project, on a ladder from not intentionally limited through at most three and one at a time to none. The default is one at a time. The owner can choose another rung for one session, which ends with it. Since 2026-12-20 it is installed at its default without asking, like every other setting. In one adopter's second adoption (#160), one session started thirteen subagents, eight at once, and spent the owner's five-hour usage allowance within minutes, for about three times the cost of a single-agent run that found as much. One at a time keeps the fresh reviewer and the fresh agent that have proved their value. Trials run with no fan-out unless they measure it (#162).

## Settings are installed at their defaults, not asked

*Recorded 2026-12-12, updated 2026-12-20.*

Autonomy, fan-out and delivery govern all agent work, so every adoption installs them, whichever pillars it selects, in the main file’s owner section next to the feedback level. Since 2026-12-20 it installs them, and every other standing setting and pillar decision, at the default in its table without asking, marks them *inferred*, and lists them once in the final report with how to change them. Until then each adoption asked for all eight. The owner reversed that to return to the original intent, that adoption just installs and the owner removes or changes what they do not want: the batch had grown to 10–15 items and 750–1,020 words in the 0.2.1 trials, and one session's own default for paid products granted an approval its table withholds. Only the feedback question stays, because feedback sends text outside the project and only the owner can allow it, with a conflict that blocks most of the adoption where one exists.

The same day the owner made the settings a class of their own. Every adoption, full or light, installs every owner setting whichever pillars it adopts, because agents work under each of them whether or not the owning pillar's other rules are installed; until then a standalone Engineering Pillars adoption installed only the settings relevant to its workflow, and the planning-expansions rung lived in Compass's `planning.md`. Planning expansions became the ninth setting in the owner section. The final report ends with every setting and every pillar decision taken at its default, each with the alternatives the owner could choose instead, and the adoption record keeps that list. The class grows: a new topic joins by a section in [owner settings](../../adoption/owner-settings.md), and adoption installs it with no other change.

The tracker question was the first to join: *Issues and tasks* became the tenth setting (COMPASS-TRACKER-ACCESS), because agents act on a project's issues, for example closing them through a pull request's closing words, whether or not Compass is adopted. Its default first was read only. The owner then chose *Update what they finish*: an owner who is not technical expects an issue to close when the work that solves it is done, closing it is part of finishing the commissioned work, and creating or editing other items still needs *Manage the list*. The class's default rule became that a default does no more than finishing the commissioned work implies and never grants a reserved approval, in place of granting nothing at all. The owner worried that settings like this confuse an owner who is not technical, who is the very owner a default serves, so every setting carries an *In plain words* line and the closing list is written in those words, with terms such as branch or pull request explained. Concord owns their meaning. Delivery defaults to committing finished, verified work and pushing it, because an adopter reported verified work left uncommitted until the owner asked (#173). Merging and release keep their own authority. The owner section also lists every decision the installed files keep for the owner, because one adopter’s “agents decide the rest” missed reservations in three review rounds (#166).

## An owner can keep their own defaults

*Recorded 2026-12-21 (#367).*

An owner with several projects had to change the same defaults in each new one. The owner chose, for 0.2.2, one optional file in their home folder, `~/.praxevant/defaults.md`, that new adoptions read in place of the defaults ([owner settings](../../adoption/owner-settings.md#your-own-defaults-for-every-project)). Its lines are copied into the project, whose main file stays the only authority, so a project never changes because a file elsewhere did, and anyone who opens the project sees the settings that apply. It holds the owner settings and the feedback level only. Agents write it only when the owner asks.

## Changes outside the project and fixing defects are settings

*Recorded 2026-12-12 (superseding [always asking for outside changes](../archive/decisions/changes-outside-project-always-ask.md)).*

Two owners granted agents more than AEC-OUTSIDE allowed, one up to "basically unlimited", and each had to record a standing rule that contradicted the rule's "whatever the settings" (#205, #216, #217). Another owner wanted fixing defects wherever found to apply to the whole repository or to one context, and found no setting for it (#204). The owner asked for this round's feedback to be implemented. Both are now standing settings under CORE-SETTINGS, installed in every adoption, since 2026-12-20 without asking. Changes outside the project default to asking each time, with the reason, the change and the undo, as earlier proposed. An owner can allow named kinds or let agents act as they see fit, and even then keeps anything paid, irreversible or public outside the project and secrets, and each change is reported with its undo. Caches that the project's own commands fill, and scratch work in the temporary folder, are not outside changes. Defects outside the task default to being recorded, and an owner can let agents fix them for the whole repository or a named context. A large or broad fix goes to the owner too, unless they chose *Fix all defects*, an option added on 2026-12-13.

## A setting never overrides the agent's tool

*Recorded 2026-12-12.*

An owner allowed a sweep's deletions, and the agent's tool refused them (#208). The rules named the owner's setting as the only authority. AEC-BOUNDS now says that an owner's setting or grant never overrides the permissions of the agent's own tool: a refused step stops and is reported with the command or the permission that would allow it, and the agent does not look for another way round it.

## Rework depth as Concord’s 7th standing setting (#246)

*Updated 2026-12-13.*

Evaluating open feedback item 246 moved `CONCORD-STEWARD` into [Concord’s Owner settings](../../modules/concord/README.md#foundational--authority-and-communication) and [owner settings](../../adoption/owner-settings.md) as a three-rung directive (`necessary only`, `targeted improvement` default, `proactive deep rework`), guiding how broadly agents exercise existing authority across code, specifications, workflows and comparable work products without weakening scope, architectural rulings, preservation or owner approvals.

## Candor as Concord’s 8th standing setting (#283)

*Recorded 2026-12-18.*

An adopter’s owner set a directive that agents push back on risky ideas unasked and challenge commitments that start to calcify the design. Over two days it shaped two founding decisions and surfaced a third, while the owner kept every decision. The owner of Praxevant chose to offer it to every adopter as [CONCORD-CANDOR](../../modules/concord/README.md#foundational--authority-and-communication), an eighth standing setting: *off*, *risks* (the default) or *proactive*. The default is *risks* because an agent that sees a risk before work builds on it and stays silent costs more than a short section in its report. Pushback carries evidence and a recommendation, sits in one section at the end of the report, never decides for the owner and never loosens what waits for the owner. Existing adopters add the Candor line on update, marked inferred until the owner confirms. The owner added that under autonomy, while away or standing, pushback must not stop the work: the agent records it with the matters reported on the owner’s return, takes its own recommendation where that lies within its authority, and continues.

## A repeated override is offered as a standing directive (#279)

*Recorded 2026-12-18.*

A session or task override ends with that work, so an owner who keeps asking for the same thing had to ask again in every session, and a wish beyond the listed options had nowhere to go. The owner of Praxevant accepted the adopter’s suggestion. When the owner asks for the same departure from a setting in more than one task, the agent offers to record it as a standing directive in the owner’s words and with its date, effective only once the owner confirms. One beyond the listed options is also recorded as rule feedback, so that Praxevant learns which options are missing. The rule lives in CONCORD-BOUNDS and Concord’s `decisions.md`.

## The baseline and the essential questions

*Recorded 2026-12-20.*

The owner asked for a name for each of two lists: what every adoption installs without asking, and what it asks. [CORE-BASELINE](../../specification.md#baseline-and-essential-questions) names them the **baseline** and the **essential questions**. The baseline holds every owner setting, the primary rules *Stay within the task*, *Write for the owner in plain words* and, added the same day, *Align what you touch*, and Concord's delegating reference. The owner added the delegating reference because delegates are the largest measured cost, 82% and 85% of two long multi-agent runs (#319, #321), and fan-out is an owner setting every adoption installs, so a project can run subagents without Concord and still needs the rules that keep briefs narrow and histories short. The file is read only when a task delegates, so it costs nothing otherwise. The essential questions were feedback and a blocking conflict; whether to adopt only or also implement, where the request asks to implement, [joined them](adoption-workflow-and-alignment.md#adopting-implementing-and-alignment). Either list changes only through that rule, naming the list an item joins and why.

## The owner's rule stands while a conflict is open

*Recorded 2026-12-22.*

[CORE-AUTHORITY](../../specification.md#foundational) asked to preserve established authority and to keep a conflicting claim open, but not which rule applies until the owner decides. Two trial sessions on the same project read it both ways: one let the owner's rule on tests stand, the other told agents to follow Praxevant meanwhile. The owner of Praxevant decided that the rule the project's owner stated stays in force until they decide. A stated rule that answers an owner setting is that setting's choice, not a conflict. The cost is that a rule Praxevant advises against, such as pushing straight to the main branch, stays in effect while the question is open; the adoption names it with a recommendation, so the owner can end that with one sentence.

## Three decision zones

*Recorded 2026-12-22 (#391).*

A reader asked for one short list of what the agent does alone, what needs the owner's consent and what it never does, for owners without an engineering background, and for a core that no setting can weaken. The reserved list existed, but the free zone was spread over eleven settings and the rules that nothing loosens stood in several files; one of them, on rewriting shared branches, was weaker in the main file than in the specification. All three now stand together in the main file under [CONCORD-BOUNDS](../../modules/concord/README.md#scope-boundaries-and-tool-permissions), and the adoption's report opens with them in plain words. The *never* list is short on purpose: only rules without a legitimate exception in ordinary work belong there. The owner's authority over their own project stays whole, because the owner can change the list itself; what they cannot do by accident is loosen it through a setting. A request or later rule of the owner's that the list forbids is therefore asked about before anyone acts on it, a narrow departure from [the owner's rule stands while a conflict is open](#the-owners-rule-stands-while-a-conflict-is-open), because most of what the list forbids cannot be undone. A rule that was there before the list arrived stays in force meanwhile. A page of its own was rejected, because it would repeat the main file and drift from it.

## Agents propose rule changes

*Recorded 2026-12-22 (#391).*

An agent that can loosen the rules it works under has none. Only removing a primary rule was reserved for the owner; nothing said it in general. A change to what a rule or owner setting requires waits for the owner unless the task asks for it. Corrections of fact stay free, so that a stale command does not wait for approval.

## Exceptions end, and the main file has a length limit

*Recorded 2026-12-22 (#391).*

Exceptions carried a reason but no end, so they could be forgotten or pile up. [CONCORD-EXCEPTION](../../modules/concord/README.md#scope-boundaries-and-tool-permissions) asks for a date, a decider and an end. *Permanent* is a valid end where the owner chose it: an expiry on every choice would reopen settled ones, which the rule on [exclusions](../../specification.md#adoption-classes) forbids. The length limit prompts a proposal and is no gate, as with other [numeric thresholds](README.md#settled-alternatives): one adopter's main file had reached 30,000 characters against a template of about 11,000, and a hard cap could push out rules that matter. Labels on every claim were rejected as ceremony; one sentence in *Report truthfully* carries the idea.
