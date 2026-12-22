# Adopter feedback, December 2026, eighth round

**Date** 2026-12-21 · **Sources** issues #355 to #359 and #361 to #370 in Niizuki/Praxevant-dev, from four adopting projects (a .NET simulation game with a Godot client, a combat design guide with a .NET simulator, a Markdown-only tactical RPG design repository, and a Python-tooled tactical ARPG design repository), read at `415cc53` (0.2.1) · **Method** each issue evaluated as [What Praxevant does with it](../../modules/invariant/feedback.md#what-praxevant-does-with-it) describes, against the rules at `5f5ea06`, before anything changed

## Reviews that found what passing checks missed

Five issues from one project report a fresh reviewer finding a real defect after every check had passed. The project's own reproductions confirm #355, #358, #359, #357 and #368. Their common cause is that each step was checked alone.

| Issue | Evaluation and disposition |
| --- | --- |
| #355 A refusal was overwritten by a pending success; the two scenarios had passed separately (positive) | **Changed differently.** Step 2 of `closing-work.md` now lists two actions that passed alone run back to back among the counterexamples to ask for. The issue asks for one specific sequence, which fits latest-request-wins interfaces only; the general form costs a few words and covers #357 too. |
| #357 A cancelled edit applied the wrong preset on the next action (positive, in-use evaluation) | **Changed differently,** as #355. Its T1, T3 and T4 findings are rules working as written. |
| #358 A clearance check never measured the tyres (positive) | **Already covered.** The same step hands the reviewer the artifact and its contract and asks which cases a measurement leaves out. |
| #359 A collision at an intermediate angle, with both ends passing (positive) | **Changed differently.** The same list now names the states between two checked ones, in place of advice about moving assemblies only. |
| #368 Editing an unrelated field on an older preset moved its attachment points (positive) | **No change.** One occurrence, and asking every reviewer for a legacy case would cost all adopters. Look again if a second project reports it. |

## Instructions and checks

| Issue | Evaluation and disposition |
| --- | --- |
| #356 One of four report-only reviewers in a shared checkout did not open the delegating or version-control rules | **Declined.** The reviewer edited nothing, the issue reports no defect or cost, and one session in four is weak evidence. Every brief already carries the line that sends a delegate to the task table for rows its brief does not name. |
| #361 `ui.md` leaves out the advice against scanning source text; a text check failed three review rounds on one screen | **Changed as suggested.** Confirmed: only the specification and the adoption checklist said it, and agents building a check open `ui.md`. The *finish* row now says it, single screens included. PRISM-ENFORCEMENT and the checklist name compiled output beside the semantic model, and the checklist names code embedded in templates. The issue's longer list of template forms is left out, because the advice is to avoid parsing them. |
| #362 The installed feedback file leaves out the early first review | **Changed as suggested.** Confirmed: only the guide and the adoption checklist said three merges, and a project that raises its level later follows neither. The installed file now says it. |
| #363 Two sections of the feedback file each have a step 6 | **Declined.** Numbering restarts in each section throughout the instructions, and a citation names the section, as #369 does. Changing the numbers would break the citations adopters already have. |
| #364 The comparison script passed although the filled-in command named a script that was not installed | **Changed differently.** Confirmed: with `--ignore-placeholders` the script omits placeholders by design, as its help says. It cannot tell which fills are paths, and a script that exists may still not read the harness's transcripts. The adoption step now runs the filled-in command once on a real transcript, which catches both of the issue's findings. |
| #365 The read lister ships with an adapter for one harness only | **Changed as suggested, in a change of its own.** On 2026-12-21 the owner asked for every open issue to be settled before 0.2.2. The script now also reads Codex CLI transcripts, in the flat format of older sessions and the enveloped one of newer sessions, whose scripted call may run several commands. It tells the harness from the records instead of assuming one, and a transcript it does not know ends with an error, because an empty list would read as if no file had been opened. Both formats were checked against real transcripts and are pinned by self-test cases. |
| #366 No link checker ships for adopters | **Already covered** by [`check_links.py`](../../modules/folio/tools/check_links.py), added after 0.2.1 and part of 0.2.2. |
| #367 No way to reuse an owner's preferences across projects | **Changed as suggested, by the owner's decision.** An optional file in the owner's home folder holds their choices, and new adoptions copy them into the project in place of the defaults ([decision](../decisions/owner-settings-and-authority.md#an-owner-can-keep-their-own-defaults)). |
| #369 No transcript in a remote harness; a mutant that never ended; nested values not validated | Finding 1, **already covered:** step 4 of the in-use evaluation says to use the agent's own account, marked self-reported, where the harness keeps no transcripts, which is what the project did. Finding 2, **changed as suggested:** `proving-tests.md` asks for a time limit where the mistake can stop a loop from ending. Finding 3, **changed as suggested:** `reliable-code.md` says that values outside their limits are refused in nested records too. Both are a few words and hold in any project. |
| #370 Claims to falsify, throwaway mutants and a parsed link check caught defects (positive) | **Already covered.** No change. |

## Owner decisions

- **Reusing an owner's preferences (#367).** It adds a source of authority outside the repository, so it went to the owner with the recommendation to do it, limited to the owner settings and the feedback level and copied into each project. **Decided 2026-12-21:** yes, in 0.2.2.

## Not feedback

#360 is a standing procedure for triaging the public repository's issues. On 2026-12-21 that repository had none, open or closed, so there was nothing to triage.

## Limits

All changes are wording, which no check pins; the repository checks pass. They reach five installed files and two adoption checklists, so the [adoption trials](../../trials/README.md) before 0.2.2 measure them. Six of the fifteen issues come from one project and one kind of work, interactive modelling tools.
