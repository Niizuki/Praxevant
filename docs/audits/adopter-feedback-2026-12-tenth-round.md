# Adopter feedback, December 2026, tenth round

**Date** 2026-12-22 · **Sources** issues #384, #385, #387, #388, #390 and #391 in Niizuki/Praxevant-dev: in-use evaluations by two adopting projects (a database specification with two .NET engines, and a .NET simulation game with a Godot client), read at 0.2.1, 0.2.2 and 0.2.4, and two sets of comments by a reader of the public release, translated from Czech · **Method** each finding evaluated as [What Praxevant does with it](../../modules/invariant/feedback.md#what-praxevant-does-with-it) describes, against the rules at `0e2adf0`, before anything changed

## Contradictions a reader found (#390)

| Finding | Evaluation and disposition |
| --- | --- |
| An audit “changes nothing”, yet deletes clean worktrees after about a day | **Confirmed and fixed.** CONCORD-REVIEW-FIX and CONCORD-SWEEP contradicted each other. An audit now lists and recommends, and removes only where fixes are allowed. Asked to tidy, the window is 7 days, and a workspace that a paused session uses stays ([decision](../decisions/git-delivery-and-sweeps.md#an-audit-lists-workspaces-and-removes-none)). |
| The default merge mode is called “leave it to the owner”, yet agents working alone merge; history rewrites are “if safe, do it and report” | **Name changed, rule kept.** The compiled line already said both halves; the option's name did not, and is now *Leave for owner while present*. Autonomy is off by default. The force-push rule covers only the agent's own task branch under four conditions, and now stands beside a *never* for main, release and shared branches. |
| “Prefer English unless the user chooses otherwise” became “write in English” | **Confirmed and fixed** in `documentation.md`, which had also lost the other half of FOLIO-LANGUAGE, on documents for users. |
| A stub's failure is not enough as proof, softened to “proves little” | **Clarified.** The specification says what such a failure does show, that the test runs, so “proves little” was close. The installed step now says both and sends the reader to the check in step 4. |
| Say how much text an adoption adds | **Added** to the front page, measured on ten trial adoptions by `wc`, with tokens estimated at four characters each. |

## Suggestions by the same reader (#391)

| Suggestion | Evaluation and disposition |
| --- | --- |
| Three decision zones, understandable without an engineering background | **Adopted** in the main file and, in plain words, at the head of the adoption's closing list. Not a page of its own, which would repeat the main file ([decision](../decisions/owner-settings-and-authority.md#three-decision-zones)). |
| A hard core that no setting or exception weakens | **Adopted** as the *never* zone. The owner can still change the list, because the project is theirs. |
| Exceptions expire | **Adopted with one change** as CONCORD-EXCEPTION: *permanent* is a valid end where the owner chose it. |
| A length cap on the main file | **Adopted as a prompt, not a gate**, at 20,000 characters. The main files of three adopting projects measured about 16,000, 18,000 and 30,000. |
| Rule changes are proposals only | **Adopted.** The most material gap of the round: only removing a primary rule was reserved for the owner, and nothing said it in general. Corrections of fact stay free. |
| Labels on claims: seen, inferred, from memory, don't know | **Adopted as one sentence** in *Report truthfully*; recollection joins ANVIL-EVIDENCE. Labels on every claim would cost the reader more than they tell. |

## In-use evaluations (#384, #385, #387, #388)

| Finding | Evaluation and disposition |
| --- | --- |
| #384.1 A file read whole in two ranges is listed as two parts | **Fixed** before this round, in #386. |
| #384.2 A wrong `--root` gives a short list without a warning | **Fixed.** `list_instruction_reads.py` ends with the calls it left out. A self-test case that failed first pins it. |
| #384.3 A session on 0.2.1 reopened nothing after two compactions; one of three on later revisions started the main file at line 60 | **Covered since 0.2.2** by the lines for briefs, which #385 measured as working in 3 of 3 sessions. The lines now say to read the main file from its first line. |
| #384.4 Code or a check changed before its test was seen failing, in 3 of 4 authors, and surviving mistakes left out of a report | **Already covered** by ANVIL-TDD, ANVIL-CHECKS (since 0.2.2, after the sampled revision for two of them), ANVIL-REPORT-CONTENT and ANVIL-CHALLENGE-SURVIVED. The rules were plain and were not followed; a further sentence would not change that. Watch for it in the next evaluation. |
| #384.5 Code broken in the working tree to see a check fail | **Already covered**; one session, after compactions it had not reread after. |
| #384.6 Coverage claims without `checking-claims.md` | **Covered since 0.2.2** by the row's wording for the readme, whose session never opened the file. The contract sentence was written with the file read and still missed its boundary case; the file already asks for boundary cases, and a review caught it. No change. |
| #384.7 A limit on processes kept for each command, not in all | **Adopted** in `delegating.md` and in the lines for briefs. |
| #384.8 Fixed sleeps although the tool announces finished work | **Adopted** in the lines for briefs. |
| #387.1 Every rule file read again after each compaction, a third of all tool output in one task | **Adopted.** The delegate rereads the main file and what its remaining work reaches. #385 shows what the line is worth, so it stays an order to reread, only narrower. |
| #387.2 An old main file beside the current one | **Rule kept, one sentence added.** Reading the current file from disk is the safeguard. After a change to the main file, a new session is preferred for further delegated work, apart from the fresh review. |
| #387.3 A small review carries the same rules as a large one | **No change.** A brief can already name sections, and the fresh review is the one piece a coordinator must not do alone. |
| #385, #388 What worked: the compaction line, the look back at the task table, claims to falsify, planted mistakes, test first | **Kept.** The sentence that sends a delegate back to the task table stays as it was. |

## After the release: a public review of 0.2.4 (#393)

Its other points repeat #390 and #391 above.

| Finding | Evaluation and disposition |
| --- | --- |
| The update tool accepts paths outside the project | **Confirmed and fixed.** Absolute paths, `..` and links were followed for the main file, the installed folder, the deviations file and the copied scripts, and `apply` wrote there. A manifest is project data and may come from someone else, so a path that leads outside now stops the run before anything is written. `--manifest`, `--output` and `--record` stay free, because the caller types them, but may not reach outside through a link in the project. The manifests of four adopting projects name no outside path. Self-test cases that failed first pin it. |
| The trial script turns permission prompts off without saying so | **Confirmed; warning added** to the script, its output and the trial guide. The prompts stay off, because nobody is there to answer them. |
| Prism asks a library or command-line tool for frontends | **Open, for the owner**, with a recommendation to keep the rule: every project gets a frontend library by the owner's decision, adoption only records it as open work, and a project may leave Prism out. More readers stumbling over it would be reason to say that more plainly. |

## Limits

The adopters' figures are their own and were not reproduced. No check pins the wording changes; the [trials](../../trials/README.md) measure that they install, not that agents follow them.
