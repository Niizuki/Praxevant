# Adopter feedback, December 2026, second round

**Date** 2026-12-12 · **Revisions read by adopters** `0b83d29` to `f62109a` · **Sources** issues #47 to #150 and #160 to #162 in Niizuki/Praxevant-dev: #47 from an economy project, #160 to #162 from a tabletop combat system and its trial, the others from a Godot simulation game, sent through the [feedback channel](../../modules/invariant/feedback.md)

The owner asked for every open feedback issue to be acted on. The issues were split by pillar. Each pillar was changed in its own pull request, checked by CI and merged, and each row below records what was done. The [first round](adopter-feedback-2026-12.md) covered #22 to #45. Pull requests #63 and #134 were plain defects that an adopter fixed directly and are not listed.

## Invariant and adoption

Pull request #156.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #47 Reload instructions in the same session after adoption | problem | Changed. SIA-TRANSMISSION re-reads changed instructions from disk before going on; new adoption step 8 "Continue under the new instructions", separate from the fresh-session check. |
| #95 "Copy word for word" vs better local wording | problem | Changed. Step 4 and the general checklist keep one statement of each rule: Praxevant's wording unless the owner rules that the local wording stays, then carrying the ID and recorded as a deviation. Updates compare each file between revisions. |
| #135 Reason clause rules out agreement-only entries | positive | Adopted into SIA-FRICTION and rule-feedback.md. |
| #136 A rule that fires mid-task stays in the main file | positive | Adopted. SIA-INS-PLACE places a rule by the moment it fires. |
| #137 Edit wrapped prose by hand | positive | Adopted. SIA-INS-TRACE and Writing instructions: re-read each changed paragraph whole; grepping proves nothing. |
| #138 Write each issue to be read alone | positive | Adopted in the feedback guide's Channel section and rule-feedback.md. |
| #139 One procedure for local and Praxevant rules | positive | Adopted. SIA-FRICTION covers the project's own rules; rule-feedback.md has two destinations, and local entries never go to Praxevant. |
| #140 Code in issues: the two files disagree | problem | Changed. rule-feedback.md follows the guide: quote code only where the project may be named, and only a few lines. |
| #141 A delegate given a stale main file | problem | Changed. SIA-TRANSMISSION, step 8 and Writing instructions tell each later delegate to read the main file from disk; SIA-INS-VERIFY gains a probe. |
| #142 In-use evaluation needs an exception to "no trigger, no entry" | problem | Changed. SIA-FRICTION and the guide name the in-use evaluation as the one exception. |
| #143 rule-feedback.md opened before every task | problem | Changed. The short per-task note moved into the main file's Praxevant section; rule-feedback.md is opened only when an entry, load line or summary is due. |
| #144 No search before writing, by owner's ruling | problem | Changed. The guide's Channel section lists defaults and the standing rulings an owner may set instead, recorded in rule-feedback.md; one is writing without searching. |
| #145 Posting without a draft under standing autonomy | problem | Changed. A standing ruling may post each issue as soon as it is written. |
| #146 A plain defect fixed by pull request | problem | Changed. A standing ruling allows a pull request for a plain defect in the same format; a change to what a rule requires stays an issue. |
| #147 Agents miss rows the task reaches later | problem | Changed. The template's task table says to open files again when the task reaches work another row names; SIA-INS-PLACE and a SIA-INS-VERIFY probe follow, and step 6's trial task reaches later work. |
| #148 The adoption record becomes a file every task reads | problem | Changed. Live items go in a short status file the main file names; the record is history for people. SIA-INS-AUDIENCE holds a record agents read during tasks to the length of installed instructions. |

## Anvil

Pull request #157.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #48 A reason for test-first | positive | Adopted. Testing opens with the reason: a test written against finished code asserts what the code does, not what it should do. |
| #49 A baseline scoped to reachable tests | positive | Adopted. Testing step 1 runs the tests the change can reach and notes failures by name; step 5 runs the wider suite. |
| #50 One proving trigger, unchanged test, right reason | positive | Adopted. The "passes at once" row is folded into step 4, which requires the unchanged test to fail for the right reason in a throwaway copy. |
| #51 Pin a defect, and read why the test fails | positive | Adopted. SE-TDD-5 and the bug-fix row: the regression test fails for the diagnosed reason, and a defect that can recur across a set is covered as a class. |
| #52 Name the triggers that oblige a test | positive | Adopted. SE-SEL-1 and Good tests require a nameable reason for each added test. |
| #53 A pin must run but not land under another reader | positive | Adopted. A special case in Testing: write and run the failing test in your own worktree; whoever commits it must have seen it fail. |
| #54 State the gate scope; a documentation change has a gate | positive | Adopted. Testing step 5 states the scope run, when a result goes stale, and that a document-only change still needs the checks that read documents. |
| #55 Concrete evidence traps | positive | Adopted. Testing has an Evidence traps section. |
| #56 The short proving file lost the carry-over commands | positive | Adopted. Proving tests names the commands that carry staged, unstaged, binary and new files into the copy, verified in a scratch repository. |
| #57 SE-LIF-6 reworded without a new version string | problem | Changed. Released as VCA 0.1.5-draft. |
| #58 Endings without a verdict; a green run hid five tests | problem | Changed. SE-LIF-6 counts an inconclusive or failed-assumption outcome as a skip; an adoption step lists skipped and verdict-less tests from detailed results. |
| #59 "Each test file alone" in .NET; NUnit cannot reorder | problem | Changed. The step runs each file or class alone, whichever the runner can isolate; an order check the runner cannot do is recorded as unexercised. |
| #60 testing.md drops "keep the dependent evidence open" | problem | Changed. The SE-REL-1 row keeps open every claim that rests on an unreliable test; the standalone template and example match. |
| #61 P8 and EXE-GEN-4 in no installed file | problem | Changed. Both are in Testing: only the owner can switch off the steps or grant review-time changes and destructive or outside checks. |
| #62 "Primary artifact" needs a guess | problem | Changed. Checking claims is installed when the project has prose that code, tests or readers are built from, even where code is the main artifact. |
| #149 Breaking the code caught weak new tests twice | positive | Kept, with an example. Proving tests names the kind of break new tests miss; the field notes record the incident. |

## Prism

Pull request #153.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #64 Behaviour to headless tests, appearance by eye | positive | Adopted. TSUI-17 keeps human judgment for legibility, proportion, motion and visual direction and moves behavioural decisions out of rendering code; Using Prism has a "test a screen" row. |
| #65 One pure resolver for two renderers | positive | Adopted. TSUI-02 has a paragraph on several renderers: presentation logic decides each visible fact once for every renderer. |
| #66 ui.md drops what TSUI-08 and TSUI-09 require | problem | Changed. The finish row names keyboard, visible focus, labels, contrast, colour not alone, text scaling and reduced motion; a new row covers focus through a rebuilt view. |
| #67 Refusal text a GUI and a CLI share | problem | Clarified. TSUI-13 lets a service supply display text that presentation may show unchanged, when no decision depends on it and every behaviour-changing case is a typed outcome. |
| #68 Keyboard and focus checks assume the UI runs | problem | Changed. Prism's step allows reading the code instead, marked "read from code, not run", with the status left unknown unless a violation is found. |
| #69 TSUI-18 paragraph installed into projects with a UI | problem | Changed. The decision table replaces the development-frontend paragraph with one sentence naming the project's own interface. |
| #70 "TSUI v0.1 draft" names two texts | problem | Changed. Released the text as TSUI v0.2 draft; each version now names one text, and a requirement change ships under a new draft version. |
| #71 The source-form list matched the guard | positive | Kept, no change. |
| #150 No typed reason to use instead of message text | problem | Changed. Using Prism has a row for existing code that matches message text: add none, replace with a typed reason, or pin the match with a test and record the gap. |

## Keystone

Pull request #151.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #72 Name the four jobs a wrapper must do | positive | Adopted. The "need a capability" row in Code boundaries lists the four jobs (express policy, translate failures, manage lifecycle, share one integration) and calls a one-for-one copy of the API a second contract to keep in step. |
| #73 Write the contract before creating a public surface | positive | Adopted. MEA-ENGINE and the engine row ask for the contract first (observable capability, failure behavior, the evidence each needs), then the smallest surface. Scoped to an engine's public contract. |
| #74 Where primitives may stay, and how they migrate | positive | Adopted. MEA-TYPES and the types row keep bare primitives at parsing, serialization and external systems, ask for a reason elsewhere, and migrate one whole identity space at a time through every layer. |
| #75 No installed file carries MEA-VERSIONS | problem | Changed. Packaging and versions gained a versions row carrying MEA-VERSIONS, including SDK and tool versions and roll-forward settings. Its trigger covers adding a dependency or changing a version. |
| #76 "Check the project" has no cycle or bypass check | problem | Changed. Keystone's steps fix what an engine is (project, package or domain folder) and list cycles and access to another engine's internals, including internal-visibility grants and reflection. |
| #77 Checking cycles and bypassing callers found real gaps | positive | Kept and made explicit. MEA-PUBLIC-CONTRACT names grants and reflection and says a guard over project references alone cannot see them. |
| #78 files-and-queries.md drops the "file is present" check | problem | Changed. The EI-ARTIFACT-CHECK line again asks that each shipped file is present, and says a fallback to defaults hides its absence. |
| #79 The library row says nothing about who decides | problem | Changed. The row says passing the checks does not decide whether to add a library; the project's rule on who chooses technology does. MEA-BUILD-OR-ADOPT links EI-CONSULT. |
| #80 The trigger matches almost every C# code task | problem | Changed. The Code boundaries trigger and its template row are phrased by boundary crossing. |

## Compass

Pull request #152.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #81 Two-brief review doctrine | positive | Adopted. SIA-AUD-INDEPENDENCE, Closing work's Audit and Larger audits brief two claims in order where the author's reasoning carries the work: the work's claim cold, then the reasoning's claim with the reasoning attached. Going past the round limit needs a named reason, and the report gives rounds and reviewers. |
| #82 Finalization rule has no counterpart | positive | Adopted as SDP-READY (Opinionated): judge readiness at finalization, also when only "open the PR" is asked; fix findings within authority, blocking or not; check the PR title and description against the final branch. Closing work has a "Before you call it ready" section. |
| #83 Land nothing partial as done | positive | Adopted. SDP-WHOLE asks to split work into pieces that are each whole and never mark a partial capability done. |
| #84 Resolved list instead of delete | positive | Adopted. SDP-INDEX and Planning move an answered question to a resolved list with date and ruling, and delete only records whose purpose has ended. |
| #85 Retain/improve/replace dispositions | positive | Adopted. SIA-AUD-CONSTRUCTIVE gives each system in a design audit retain, improve or replace, and each governing decision retain, revise or supersede. |
| #86 Checks caught stale states and an invisible gate | positive | Kept, no change. SDP-STATE, SDP-GATES and SDP-INDEX did what they are for. |
| #87 SIA-AUD-* carry Invariant's prefix | problem | Clarified, not renamed. The audit method and Compass's adoption folder say these rules belong to Compass and keep their IDs because an ID outlives a move (decision of 2026-12-10); they are adopted with Compass. |
| #88 "Finishing a task" row matches every task | problem | Changed. Closing work's trigger and template row say to open it when finishing work (reviewing, auditing, opening or merging its PR), not at the start. |
| #89 Phase "review it yourself" vs fresh reviewer | problem | Changed. SDP-CLOSURE gives a phase delivered on its own a fresh reviewer; other phases are reviewed by their author, and the phase row checks its promises. |
| #90 One file per kind of record | problem | Changed. Compass's steps use the homes the project already has for each kind of record plus an index, and create a file only for a kind with no home. |
| #91 One reviewer's "holds" ends the loop | problem | Changed. SDP-ROUNDS stops on "the claim holds" only when every reviewer of the round says so. Also fixed "which of the two" after three stop conditions. |
| #92 Fix defects where the owner authorized it | problem | Changed. SDP-OBSERVATION and Planning fix an out-of-scope defect where the owner's standing instructions authorize it; Compass's steps ask the owner. |
| #93 One round ceiling for all work | problem | Changed. The round limit is three unless the project sets another, possibly by risk; Closing work has a placeholder that adoption fills in. |
| #94 "Kept as an idea" offered for a defect | problem | Changed. SIA-AUD-FINDINGS separates defect dispositions (fixed, routed with an owner, blocked on a named owner decision, rejected with evidence) from opportunity dispositions. |

## Folio

Pull request #158.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #96 Local wording kept for DOMAIN and PROXIMITY | positive | Adopted. Documentation's placement bullets give the reasons and allow grouping by role inside a domain. |
| #97 No row for creating, moving or retiring a document | positive | Adopted. A new row and EKA-SYNC: repair links and the index in the same change. |
| #98 No row for claims a machine could check | positive | Adopted. Documentation has an EKA-CHECK row. |
| #99 "Not recorded" rather than a guess | positive | Adopted. EKA-INVENTORY and the technology row write "not recorded" when the reason is unknown; recording a choice does not authorize it. |
| #100 Self-contained across repositories; the PR description named | positive | Adopted. EKA-REPOSITORY carries what is relied on from other repositories; a PR description, issue or chat is never the only record of a decision. |
| #101 A deletion test for comments | positive | Adopted into EKA-CLARITY. |
| #102 "Before you finish" says what to do when the change cannot be found | positive | Kept and extended: link it from the document that owns its area. |
| #103 API guidance sits in the decision row | problem | Changed. A separate row for defining or changing a contract or API. |
| #104 EKA-INVENTORY's adoption class not stated | problem | Clarified. It is listed among the Foundational rules. |
| #105 The comment rule sits in a file agents do not open while coding | problem | Changed. The comment rule is a primary line in the project template. |
| #106 A broken path in backticks escapes the link check | problem | Changed. EKA-CHECK covers heading anchors and paths written as code. Praxevant's checker had the same gap and now reports PATH-UNTRACKED, pinned by self-test cases. |
| #107 "Tidy what you touch" against reviewable diffs | problem | Changed. Consolidation is split out as EKA-CONSOLIDATE; where the owner keeps each diff to its task, agents tidy only inside their diff and propose the rest. |
| #108 Owner approval for every new check | problem | Changed. After adoption a new check follows the project's recorded authority; only what the owner reserves waits. |
| #109 "Near the code" against one table for repository-wide choices | problem | Changed. Inventory goes where readers of the affected code find it, and one central inventory is allowed for repository-wide choices. |

## Concord

Pull request #155.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #110 Merge row: untracked files, delivery reported after the merge | positive | Adopted. AEC-CHANGES and the merge row check that no untracked file was left out; a "report the work" row calls work delivered only once the host shows it merged. |
| #111 Effort and budget passed through, cost disclosed, loops capped | positive | Adopted. AEC-DELEGATE and Delegating pass effort and budget on unchanged, state the cost before an expensive run and give every loop a ceiling. |
| #112 Mid-run messages: stop, steer or wind down | positive | Adopted. AEC-ABSENCE and Working unattended classify a message that arrives during a run. |
| #113 Commands that discard work, whoever it belongs to | positive | Adopted. AEC-CHANGES and a Version control row prefer a commit, branch or revert to commands that discard work, even the agent's own, and note that worktrees share stashes. |
| #114 Repeated-failure rule behind a trigger that does not fire mid-task | problem | Changed. "Fail twice at the same step" is in the trigger of Decisions and in its template row. |
| #115 decisions.md asks approval for any large change | problem | Changed. AEC-STEWARD lets a large change go ahead when the task, an approved stage, an audit or the owner's standing delegation covers it. |
| #116 Standing autonomy has no home | problem | Changed. AEC-ABSENCE covers autonomy as the standing mode; Working unattended's trigger, the decision table, a checklist step and the template row follow. |
| #117 No guidance without branch protection | problem | Changed. AEC-CHANGES and Concord's steps record that agents' rules are the only guard on main, and that paying for protection is the owner's decision. |
| #118 Owner example leaves out familiarity | problem | Changed. The template's Owner example names technical familiarity. |
| #119 Does an existing CLI count as exposing a tool | problem | Clarified. Yes: AEC-TOOL covers an operation agents are meant to use through a protocol or a documented native interface such as a command line or API. |
| #120 "Latest main branch" vs "the branch your work will join" | problem | Changed. Both say "the latest version of the branch your work will join". |
| #121 A project rule forbidding every force push | problem | Changed. AEC-REWRITE treats such a rule as stricter and conforming; the agent reports the need and the owner decides. Concord's steps record it as a stricter variant. |

## Foundation

Pull request #154.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #122 Why typed failures, and catch-alls | positive | Adopted. EI-ERRORS and Reliable code give the reason and forbid a catch-all that reports a fault as a refusal or expected outcome. |
| #123 Guards that fail open, and the stored-state check | positive | Adopted. EI-REFUSE says why refusals need tests and where identity comes from; a new row asks to find the code that acts on a stored state before exempting it from a guard. |
| #124 Committed placeholder configuration | positive | Adopted. EI-CONFIG-BIND and the "add a setting" row treat a committed placeholder as missing. |
| #125 Fixtures and seed data ship with the feature | positive | Adopted. EI-REPRODUCE and a "finish a feature" row in Reliable code. |
| #126 Versioned snapshots, split-run evidence, refusing other versions | positive | Adopted. EI-MIGRATE and its row give the three as examples. |
| #127 EI-WARNINGS in no installed file | problem | Changed. Reliable code carries EI-WARNINGS. A check of every EI- ID found EI-REPRODUCE and EI-SLICE also only in the checklist; they now have installed rows. |
| #128 Rows that assume a production environment | problem | Clarified. Foundation defines production as whatever reaches users and says what applies before anything ships; EI-TRUST, EI-OPERATE, EI-CONSOLE and EI-DEV-IDENTITY rows follow, and EI-CONFIG-TARGET is not needed with a single target. |
| #129 Six specification clauses missing from installed files | problem | Changed. Three clauses added (EI-REFUSE formats, versions and limits; EI-VERSION; EI-SELECT exit); three were already present. Unknown or misspelt keys are covered in EI-CONFIG-BIND. |
| #130 A user's own preferences file | problem | Changed. Refusal applies to operator and developer configuration; a user's preferences are corrected visibly to safe defaults, never towards weaker security. |
| #131 Early integration where the owner keeps technology choices | problem | Changed. EI-ANTICIPATE needs the choice to be delegated under EI-CONSULT; otherwise early integration is a proposal. |
| #132 EI-PIPELINE offers options already decided | problem | Changed. Where checks run is a fill-in recording the owner's decision; options are offered only when nothing is decided. |
| #133 Shipped tuning files in a game client | problem | Changed. EI-CONFIG-BIND: check every shipped file in a test or build; development builds refuse, releases fall back visibly to safe defaults or refuse; record the choice per loader. |

## Fan-out and fresh sessions

Three issues from a tabletop combat system's second adoption and the trial that followed it, acted on in one pull request after the rest of the round.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #160 An unprompted adoption fanned out to 13 subagents and spent the owner's allowance | problem | Changed, as the owner proposed. Added AEC-FANOUT with the ladder, one at a time by default, a session override and inheritance by delegates (AEC-DELEGATE). The main file's owner section records the rung, adoption step 2 asks for it even under a bare request, and Pace has adoption work as one agent. AEC-COORDINATE now bounds concurrency by the setting. |
| #161 A subagent is not a fresh agent | problem | Clarified. Step 6 already asked for a fresh agent where feasible, with a walk-through as fallback, and SIA-INS-VERIFY already had a new-session probe. The gap was that its reviewer rule, SIA-AUD-INDEPENDENCE, counts a subagent as fresh. SIA-INS-VERIFY now says a subagent does not qualify when a probe tests what a later session receives, and step 6 points to it and adds the command for the owner to the existing fallback. |
| #162 Limit subagent fan-out in run.sh | problem | Changed. `run.sh` takes `FANOUT`. The default, `none`, removes the subagent tool, which a session's startup log confirmed. Other rungs add the rung to the session's instructions. The rung is written beside the log for the write-up. |

## In-use evaluation, third round

Four issues from a Godot simulation game, written against `c68f54d` and acted on in one pull request. Their headers name `0b83d29` by a script error that each issue corrects.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #164 A per-task in-use evaluation failed five review rounds, and c68f54d's design shares most of its failure modes | problem | Redesigned. Ordinary tasks and delegates no longer note, count or report anything. At checkpoints chosen with the owner (events such as closing a stage, and every ten merged pull requests, the first after three) the coordinating agent, or the agent that finds a review due, samples up to five sessions of different kinds, one a delegate, reads their loading and rule effects from the transcripts and sends one summary. A session replaces "task", so long autonomous runs and delegates are covered. The status file keeps one line, the last review and the next merge count, written only by the reviewer before its pull request opens. Where no transcript exists, a fresh agent on an invented task stands in, and self-reports are marked. |
| #165 Reading loads from transcripts with a small script beat agents' own accounts | positive | Adopted and brought upstream. The guide names where Claude Code keeps transcripts and delegates, and Invariant ships [list_instruction_reads.py](../../modules/invariant/tools/list_instruction_reads.py), whose self-test, run in CI, holds the read forms that must and must not count. It also skips files outside the session's checkout, a miss found on a real transcript. SIA-INS-VERIFY takes what an agent opened from its tool calls, read by whoever checks. |
| #168 "No task file is open at that moment" stopped being true | problem | Changed. SIA-INS-PLACE gives the reason as no row of the task table naming that moment, so nothing brings a task file in when it fires. The guide's step that repeated the old reason was rewritten. |
| #169 Union merges for feedback folders | positive | Adopted. Invariant's adoption steps mark feedback files that parallel branches append to `merge=union`, and keep counts, markers and anything order-dependent out of them; rule-feedback.md ends each entry with a newline and refers to no entry by position. |

## Owner settings, link parser and installed wording

Eleven issues that arrived after the third round, mostly from a Godot simulation game and an economy project, acted on in three pull requests: owner settings (#174), the link parser (#183) and the rest (#176 to #181).

| Issue | Kind | Disposition |
| --- | --- | --- |
| #166 A list of the owner's decisions, declared complete, kept missing reservations | problem | Changed. The template's owner section lists what waits for the owner, pre-filled from Praxevant's files, and a rule that keeps a decision for the owner adds it there in the same change. Adoption fills the list from every installed line that reserves a decision. |
| #167 Superseded local decisions and answered questions still read as current | problem | Changed. Adoption step 4, and an update, re-status each project decision or text the adoption supersedes or answers, link it to its successor and fix text that still reads as current or open. |
| #171 Check links with a real GFM parser | positive | Adopted. EKA-CHECK says a link check parses documents with a CommonMark or GFM parser, preferably the host's own, and walks its links. `tools/check_spec.py` now uses cmark-gfm and catches reference links, HTML links, undefined labels and a space before the destination, which the patterns missed. |
| #172 Ask and persist the owner's autonomy setting in every adoption | problem | Changed. PX-SETTINGS asks for autonomy, fan-out and delivery in every adoption, whichever pillars, and records them in the owner section. AEC-ABSENCE defaults to working with the owner. |
| #173 Push completed work by default | problem | Changed. AEC-DELIVER commits finished, verified work and pushes its branch unless the owner or the task says otherwise. Merging and release keep their own approval. |
| #176 Checking claims names the project's own kinds of prose | positive | Adopted. The opening line of `checking-claims.md` and its row in the main file hold a placeholder for the project's kinds of prose, and Anvil's adoption steps fill both with the same words. |
| #177 “Not when you start it” pulls against listing a feature's parts first | problem | Changed. Closing work's trigger and template row no longer discourage an early read. Planning's “take on work” row lists the parts a feature or task needs, with what will show each is done, at the start. |
| #178 “Start from the latest master” in the primary rule | positive | Adopted. Keep Git safe names the default branch. The case of work joining another branch is in `version-control.md`'s start row: merge the latest default branch into it first. |
| #179 Inferred familiarity in the owner section reads as the owner's words | problem | Changed. The owner section holds only what the owner stated, with dates. AEC-INVOLVEMENT keeps inferred familiarity apart, marked inferred, in the collaboration record with a question for the owner, until confirmed. The standing settings, which are marked chosen or inferred, stay in the owner section. |
| #180 Clauses whose condition never holds were installed anyway | problem | Changed. The install steps leave out a line or clause whose condition cannot hold and list it as waiting with its condition. Foundation's steps name the thin-slice paragraph (EI-SLICE) and Keystone's the published-package clauses (MEA-VERSIONS) and the pre-1.0 row (MEA-PRESTABLE). |
| #181 Production stated in the project's own terms | positive | Adopted. Reliable code's definition of production is a placeholder, and Foundation's steps fill it with what reaches users here, the aids that must stay out of it and what separates them, or when each check is due. |

## Conformance checks and updates

Three issues from an I/O streaming protocol, which checked its conformance and then updated from `05cb869a` to `25113c1`. They were acted on in one pull request.

| Issue | Kind | Disposition |
| --- | --- | --- |
| #186 An exact commit pin made a line-by-line conformance check scriptable | positive | Adopted. The main file and the adoption record pin the exact commit, released or not. Invariant ships `compare_installed.py`, which lists each source line an installed file lacks, marks lines with placeholders, lists the project's own files, and with `--to` lists the lines changed upstream since the pin. Its self-test runs in CI, and each case fails when its behaviour is removed. Adoption step 7 says to account for each difference as a filled placeholder, a recorded deviation or a gap. |
| #187 Unclear whether an owner-requested check of the repository is an audit | problem | Changed. Closing work's trigger and template row name existing work the owner asks you to check. Its Audit section says such a check is an audit: state the question, the scope and whether a report will be saved before starting, and save it even when nothing needs fixing. If the owner asked only for an answer, give it and offer to save it. |
| #188 The complete owner list and the supersede step surfaced a stage-rule conflict | positive | Confirmed, no change. On its first update after #166, #167 and #172, the autonomy question, the search for superseded text and the complete list of what waits for the owner worked as intended. |

## Decisions for the owner

These were settled by default so that the work could land. Each can be reversed.

- **Primary rules.** The comment rule (EKA-CLARITY) is now a primary line in the project template (#105). EI-WARNINGS (#127) and AEC-STUCK (#114) stay secondary, with triggers that fire mid-task. Making either primary would lengthen every adopter's main file.
- **Strengthened rules.** MEA-ENGINE now asks for a contract before an engine's public surface grows (#73), scoped to engines rather than every public type. SDP-READY is new and Opinionated (#82).
- **Defaults chosen.**
  - Shipped client configuration is refused in development builds and falls back visibly in releases (#133).
  - TSUI-13 lets presentation show service-written text unchanged when nothing branches on it (#67).
  - A kept local wording of a Praxevant rule needs the owner's ruling and is recorded as a deviation (#95).
- **Feedback rulings.** Pull requests for plain defects are an opt-in that the adopting owner grants (#146), not the default. The asking script in the feedback guide does not yet mention standing rulings.
- **IDs kept.** The `SIA-AUD-` rules keep their IDs in Compass (#87), following the decision of 2026-12-10. EKA-PROGRESSIVE was split rather than retired: the consolidation half is the new EKA-CONSOLIDATE (#107).

## Limits

The [adoption trials](adoption-trials-2026-12-12.md) were run for these changes at `915e2ba`, after the last of them merged, and met every gate.

Each pillar's pull request was written by a separate agent from the issues and the pillar's files. The coordinator then reviewed every diff, resolved overlaps in the shared project template and `docs/adoption.md`, and ran both checkers on main after the last merge. Most changes are wording, which no automated check can pin. The exceptions are:

- MEA-VERSIONS, EI-WARNINGS, EI-REPRODUCE, EI-SLICE, P8 and EXE-GEN-4 now have installed carriers, which ID-UNCOVERED and ID-PRIORITY enforce.
- The new PATH-UNTRACKED check (#106) is pinned by self-test cases that fail without it.

Prism moved to TSUI v0.2 draft and Anvil to VCA 0.1.5-draft. Neither has been reassessed against its sample.
