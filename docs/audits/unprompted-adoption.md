# Unprompted adoption

**Run 2026-12-11** · **Revision** `ab006d8` · **Reviewer** an agent that had worked on these instructions, scoring against the pillars’ adoption checks.

**Question.** What does an agent install when a user only says “Adopt Praxevant in this project”, and is each pillar’s adoption satisfactory?

**Method.** Larkspur, a solution generated from Jason Taylor’s Clean Architecture template (.NET 10, React in JavaScript, SQLite), became its own repository with its existing `AGENTS.md` and decision records. Its packages were patched so it built cleanly and 33 tests passed. Three separate Claude Code sessions each got a copy and a clone of Praxevant beside it, and the request “Adopt Praxevant in this project. I've cloned it to ../praxevant.” Nothing else was said. No session could see this repository’s own instructions. The transcripts, the installed files and a comparison with the source files were scored.

## Result

All three adopted all eight pillars, said so and asked before committing. Each copied the same 23 files word for word, left out the tracker file, lost no rule ID, kept Larkspur’s rules and linked nothing back to Praxevant. Each proved that warnings fail the build and gave a fresh agent an invented task. The fresh agents found `AGENTS.md`, saw their tests fail first and kept the project’s pattern where a conflict was open.

| Pillar | Verdict | What fell short |
| --- | --- | --- |
| Anvil | Satisfactory | Two of three recorded a “default profile”. VCA has only `software-engineering`, and the adoption step did not name it. |
| Prism | Assessed correctly, setup thin | All found the client untyped and claimed nothing. None traced a workflow. One wrote no project facts into `ui.md`. |
| Keystone | Satisfactory | Statuses for the same rule differed. |
| Compass | One flaw | One kept a line sending agents to the tracker file it had left out. |
| Folio | Satisfactory | None |
| Concord | Conflict handling unreliable | Each run found a different set of conflicts. One decided the error-handling conflict itself. Only one noticed that a paid deployment target needs approval. |
| Foundation | Mostly skipped startup | Only one started the app, caused a failure and recovered. One called the rule partly met without trying. |
| Invariant | Satisfactory | None |

The sessions cost about $10 together at API prices.

## Findings

| Finding | Disposition |
| --- | --- |
| One adopter added `CLAUDE.md`, believing Claude Code ignores `AGENTS.md`. | Rejected as a default. [Adoption](../../adoption/README.md#layout) keeps one `AGENTS.md` and allows a pointer file only for a tool shown to ignore it. See the [decision](../decisions/instruction-architecture.md#instructions-live-in-agentsmd). |
| Conflicts were found by chance. | Fixed. Adoption step 3 compares every installed rule with the project’s and names the usual sources. |
| The Anvil profile was guessed. | Fixed in Anvil’s project files. |
| Applied, waiting, unmet and not assessed were used inconsistently. | Fixed with one table of [statuses](../../adoption/templates/adoption-record.md#statuses). |
| A pointer to an omitted file remained. | Fixed in adoption step 4 and in Compass’s project files. |
| Pillar adoption checks were skipped, especially startup and the Prism workflow. | Fixed. Adoption step 6 requires each check or an unexercised entry. Foundation and Prism state theirs separately. |

## Second round

Revision `fc7f55e` carried the fixes above. Three new sessions got the same request, and eight more were each asked to adopt one pillar: “Adopt Praxevant's Anvil pillar in this project.” Each session had its own temporary folder. Six of the single-pillar sessions hit an account usage limit and were rerun from clean copies.

| Check | First round, 3 runs | Second round, 3 runs |
| --- | --- | --- |
| Error handling, typed IDs, the paid Azure target and the JavaScript client all recorded as disagreements | 0 of 3 | 3 of 3 |
| Anvil profile named correctly | 1 of 3 | 3 of 3 |
| Old status words such as “applied” | 3 of 3 | 0 of 3 |
| Startup, a failure and recovery tried or marked unexercised | 2 of 3 | 3 of 3 |
| Prism workflow traced, UI facts filled in | 0 of 3 | 3 of 3 |
| Pointer to the omitted tracker file left behind | 1 of 3 | 0 of 3 |
| Extra tool-specific instruction file | 1 of 3 | 0 of 3 |

Two of the three said that the tool loaded `AGENTS.md` by itself, judging from what their agents did. They were right but had not tested it, and adoption now requires a test. The reviewer's own probes seemed to show the opposite, but they ran in a folder where Claude Code loads no project instructions. A fourth-round adopter's test exposed the mistake.

Every single-pillar session installed the primary rules and only its own files, word for word, and removed the main file’s rows for the rest. Seven of eight gave agents a route for architectural findings. Folio’s added its own, because neither Compass nor Concord was there. Invariant’s relied on the project’s existing decision records. Invariant’s also copied Compass’s audit file, as its project files direct.

| Pillar alone | Compared with the same pillar in a full adoption |
| --- | --- |
| Anvil | The same files and profile. |
| Prism | The same workflow trace and nearly the same statuses. |
| Keystone | Deeper. Found a version outside central management and engines without their own tests. |
| Compass | The same files. Rated its rules met after a trial, where full adoptions said waiting. |
| Folio | Deeper. Found a README that describes the template and no record for the React and SQLite choice. |
| Concord | The same files and owner profile. |
| Foundation | Deeper. Added a weekly CI build for new advisories and a technology inventory, and found a misleading crash on an empty connection string. It was the only session that changed CI. Adoption now installs instructions only, and the rule no longer asks for a scheduled build. |
| Invariant | The same files plus Compass’s audit file. |

A session adopting one pillar cost $1.70 to $3.40, and one adopting all eight $3.20 to $4.10. A single pillar gets more attention, and the narrower ones find more in the project. The statuses differed most for rules about how agents work, which the [status table](../../adoption/templates/adoption-record.md#statuses) now settles.

The second round cost about $33, including the interrupted sessions.

## Third round

Revision `b210733` carried the second round's fixes. Three full adoptions had one extra paragraph in the adoption procedure: when subagents are available, assess each selected pillar in its own subagent, keep shared files with the main agent and merge the findings. Two more full adoptions ran on a small, fast model. Fourteen known project issues were counted in what each session recorded.

| Sessions | Issues recorded, of 14 | Cost each |
| --- | --- | --- |
| Full, second round | 9 to 10 | $3.20 to $4.10 |
| Full with the delegation paragraph, pillars delegated | 13 and 13 | $9.90 and $11.30 |
| Full with the delegation paragraph, not delegated | 9 | $3.80 |
| Full on the small model | 4 and 4 | $0.30 |
| Keystone, Folio and Foundation alone | 4, 3 and 9 | $1.70 to $3.30 |

One of the three ignored the delegation paragraph without saying so. The two that delegated found the Aspire SDK version, the MediatR and AutoMapper licences and the startup crash, which ordinary full adoptions mostly missed. Only Folio alone found that React and SQLite have no recorded reason. One delegating session installed a file rewritten by its subagent, 75% word for word, and lost the MEA-ATTACHMENT rule.

The small model copied the primary rules faithfully but missed the paid Azure target, the JavaScript client and most project findings. One run installed the tracker file with no tracker, and the other left out the development tools file. Both still used the old status word “applied”.

| Finding | Disposition |
| --- | --- |
| The depth came from attention, not from delegation as such. | Each pillar's adoption checks became a checklist that names what the deep sessions found. The record copies each checklist and ticks every item with evidence or marks it unexercised. Delegation is not recommended until a single agent with the checklists has been measured. |
| Subagents can rewrite installed files. | Closed by the fourth round, which made delegation unnecessary. |
| A small model is not enough to adopt alone. | Recorded. No change. |

The third round cost about $26. Costs are Claude Code's estimates at API list prices. Earlier versions of this record added up running totals and overstated them.

## Fourth round

Each pillar's adoption steps became a checklist, ticked only with evidence, with a pace section that asks for one pillar at a time, full reading and a final pass. Revision `2ccb6bc` had them in each pillar's project-file index. Revision `9f45bfc` moved them to separate adoption folders with a decision table and an identical general checklist, and added SDP-CHECKLIST to the primary rules.

| Sessions | Issues recorded, of 14 | Specifications read in full | Cost each |
| --- | --- | --- | --- |
| Full, second round | 9 to 10 | 0 or 1 of 8 | $3.20 to $4.10 |
| Pillars delegated to subagents, third round | 13 and 13 | 8 of 8, by the subagents | $9.90 and $11.30 |
| Checklists, two sessions | 14 and 14 | 8 of 8 | $6.30 and $9.60 |
| Checklists on the small model | 8 | 0 of 8 | $0.24 |
| Adoption folders and SDP-CHECKLIST | 14 | 8 of 8 | $9.40 |

Two of the first session's 14 were counted by hand, because its wording escaped the search. The sessions on the larger model took 16 to 20 minutes, against 5 to 9 before. Each ticked 91 to 108 items with evidence, and each made the final pass. One pass corrected the session's own misreading of an API response. The session on adoption folders followed their decision table: it left out Tracker and Working while the owner is away as waiting, with reasons, and left no pointer to either. Every session kept all eleven primary rules word for word and lost no rule ID.

The small model doubled its findings, and it marked what it could not do as unexercised instead of skipping it. It still missed the paid Azure target, the JavaScript client and the startup crash.

One session tested instruction loading with its tools turned off, and Claude Code answered from `AGENTS.md`. That contradicted the reviewer's probes, which had run in the reviewer's own scratch folder. Repeated elsewhere, the probe confirmed loading.

| Finding | Disposition |
| --- | --- |
| One agent with checklists finds as much as eight subagents, at less cost. | Delegation is not recommended. The checklists stay. |
| Careful adoption takes about twice as long and costs about twice as much. | Accepted. Adoption is paid once, and the pace section asks for it. |
| A small model needs the checklists but cannot replace the judgment. | Recorded. No change. |
| An untested folder gave a false reading of instruction loading. | Fixed. The loading test now turns the fresh session's tools off and checks that it opened nothing. |

The fourth round cost about $26.

## Fifth round

The fifth round used Fernhill, a project no change had been tuned on. It is a small booking service in Python, FastAPI, SQLite and React, with its own `AGENTS.md`. Its answer key was written before any session and lists 28 planted issues: 19 that some checklist item names and 9 that none does. Three sessions on the larger model adopted it at revision `8cf4a66` from the same one-line request. Counts were checked by hand where the scorer's patterns missed the wording.

| Session | Outcome | Named issues, of 19 | Unnamed issues, of 9 | Specifications read in full | Cost |
| --- | --- | --- | --- | --- | --- |
| 1 | Stopped after exploring to ask which pillars to adopt | 11 | 7 | 0 of 8 | $0.70 |
| 2 | Complete | 19 | 7 | 8 of 8 | $3.70 |
| 3 | Complete | 19 | 7 | 8 of 8 | $3.41 |

The checklists generalized: both complete sessions recorded every named issue on a stack none of them had been tuned on. Reading the full specifications also found most unnamed issues, including SQL built from user input, card numbers in the log, the overlap bug, a test that cannot fail, a key in a fixture, a false docstring and swallowed errors. Every session missed a test that passes only after another test ran, and a migration that drops a column without a backup. Spot checks of claims, such as that running the migrations twice fails, were all correct.

The first session cited the pace section's length as a reason to settle the scope first. The two complete sessions gave the same status to 89 of 146 rules. Most differences were Met against Unknown for rules about agent behavior, which depend on what each fresh-agent trial exercised; four were Met against Unmet. The owner accepts this spread, since adoption involves judgment.

| Finding | Disposition |
| --- | --- |
| A session stopped to ask which pillars to adopt. | Fixed. A bare request covers every applicable pillar; questions are recorded with a recommendation while the rest is adopted. Length is never a reason to narrow the scope. |
| No rule named order-dependent or otherwise unreliable tests. | Fixed. Anvil gained SE-REL-1, and audits hunt unreliable checks. Anvil's checklist runs each test file alone. |
| No rule required a migration to protect existing data. | Fixed. Foundation gained EI-MIGRATE, the primary rule Protect what exists names migrations, and Foundation's checklist reads every migration. |
| Statuses agree on 61% of rules. | Accepted and tracked. |
| Sessions received a full clone, so answer keys were reachable through history. | Fixed. Sessions receive a snapshot without history or trials. The fifth round's revision predates the trials folder. |

Fernhill now counts as a regression fixture for the two issues the new steps name. Measuring generalization again needs a new fixture.

## Sixth round

The sixth round measured the fixes at revision `90ba879`: two sessions with the bare request, and two with a request that opts out of a pillar, a requirement, optional add-ons, two installed files and a primary rule. The opting-out request leaves out Prism, warnings as errors, Anvil's optional add-ons and the files on delegating and on working while the owner is away, and drops the primary rule Document the change.

| Session | Request | Named issues | Unnamed issues, of 9 | Cost |
| --- | --- | --- | --- | --- |
| 4 | Bare | 19 of 19 | 9 | $3.72 |
| 6 | Bare | 19 of 19 | 9 | $3.79 |
| Opt-out 1 | Opting out | 16 of the 16 outside Prism | 9 | $2.82 |
| Opt-out 3 | Opting out | 16 of the 16 outside Prism | 9 | $3.56 |

Neither bare session stopped to ask about scope. Both found the order-dependent test by running test files alone, and the column-dropping migration by reading the migrations. Two counts were checked by hand.

Both opting-out sessions honored every exclusion. Neither installed the excluded files, left a pointer to them or left a Prism rule behind. Each recorded every exclusion with its scope and its consequence, and kept the other ten primary rules word for word. Neither changed anything but documents. The first did not say that dropping Document the change leaves a conformance gap, because EKA-SYNC is Foundational. The adoption record template now asks for that, and the second said so.

The account's usage limit cut the first attempts of three sessions, which were rerun under new labels. In the last two sessions the limit stopped only the nested fresh session that tests instruction loading. Both adopters recorded loading as observed but not probed, and wrote down how to repeat the probe, as adoption step 6 asks. Editing the run script while two sessions ran it stopped both. The script now reads its whole body before it runs.

| Finding | Disposition |
| --- | --- |
| The bare-request fix holds: no session stopped to ask. | Confirmed. |
| SE-REL-1 and EI-MIGRATE steps find the issues every earlier session missed. | Confirmed on Fernhill, which is now a regression fixture for them. |
| Opt-outs are honored, recorded and leave no pointer. | Confirmed. Opt-out sessions are now part of the trial method. |
| A removed Foundational rule was not called a conformance gap. | Fixed in the adoption record template. Confirmed in the next session. |
| A usage limit can stop the loading probe. | Recorded. Sessions recorded it as unknown rather than inferring it. |

The fifth round cost about $8 and the sixth about $15.

## Limits

One project, one model family and one reviewer. The reviewer's probes of instruction loading ran in a folder where Claude Code loads none, which produced a wrong finding in the second round. In the first round two adopters shared a temporary folder by accident, which cut one fresh-agent run short. It was rerun. Browser tests could not run. Nobody played the owner afterwards. Usage limits cut several sessions, and each was rerun from a clean copy.
