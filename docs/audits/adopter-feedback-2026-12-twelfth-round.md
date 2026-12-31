# Adopter feedback, December 2026, twelfth round

**Date** 2026-12-31 · **Sources** issues #404 to #414 in Niizuki/Praxevant-dev and [#3](https://github.com/Niizuki/Praxevant/issues/3), [#4](https://github.com/Niizuki/Praxevant/issues/4) and [#5](https://github.com/Niizuki/Praxevant/issues/5) in the public repository, comments included: in-use evaluations and rule feedback from six kinds of project (a .NET simulation game, a game-economy design guide, a .NET tabletop combat system, an open standard with experiments in four languages, a small Linux desktop utility and experimental programming-language tooling), read at 0.2.6 and 0.2.7, one decision and one wish of the owner's, and one investigation · **Method** each finding evaluated as [What Praxevant does with it](../../modules/invariant/feedback.md#what-praxevant-does-with-it) describes, against the rules at `8b91358`, before anything changed. The three public issues were posted from the owner's account, and the owner asked for them to be acted on

## What came back from several projects

| Finding | Evaluation and disposition |
| --- | --- |
| Task files not reopened after a context compaction (#406, its first comment, #409.1, two session stretches in #413) | **Changed.** Four projects' worth of sessions missed a plain clause, the strongest evidence of the round. The cause is given alike each time: the harness restores the main file, so the context looks complete, and reloads happen only where a step visibly starts. The clause is now a paragraph and a rule of its own, `INVARIANT-RELOAD`, with a visible first step: name the files in one line before the next edit, commit or delegate. It also covers the references a task file sends the work to, which one session missed and paid for at once. |
| Delegates slept or polled although told to wait (#406 first comment, #409.5, #413) | **Changed.** The line said what not to do and not how to wait. A delegate that ended its turn was resumed when its run finished, so the brief now says to do that, and that it is not giving up. For a tool that does not resume agents it names one blocking wait with a time limit. |
| “Name the last heading you saw” cannot show that only the end was read (#411), nor that a file was read after the work (#413); for a file with one heading it shows nothing (#410.5) | **Changed differently.** #411 suggests the first and last heading or a line count. The brief asks for the lines read out of how many, because that also covers a file with one heading, and for reading before the work a file governs. A file is named in one place in the brief. |

## Problems, one by one

| Finding | Evaluation and disposition |
| --- | --- |
| #406.2 Reusing a branch name after a squash merge led to a force push | **Changed as suggested** in `version-control.md` and CONCORD-MERGE: delete the merged remote branch first, then push normally. |
| #406, first comment: a planted mistake that did not compile, and outputs that differed only in line endings | **Changed as suggested.** Step 3 of `proving-tests.md` already named the first. Comparing outputs now needs a control run with no mistake, which shows both. |
| #406, second comment: a phase closed by a decision made a review due with almost nothing to sample | **Changed in part.** A checkpoint that closed without work of its own makes no review due. A minimum number of sessions was not added: one or two real sessions can still be worth reading. |
| #409.2, public #4: code and test written together, so no failure was seen first | **Already covered** by ANVIL-TDD, which both sessions had in the main file. #409's session had lost `testing.md` to a compaction (above). `testing.md` now says “in a step of its own”. |
| #409.3 Two files printed in one call, and the preview taken for the whole | **Already covered**; the rule names the case. No change. |
| #409.4, #413 Delegates carry two copies of the main file | **Rule kept.** The current file on disk is the safeguard, and the fresh review of a change must not wait for a new session. The brief now says so when the supplied copy is known to be identical and counts, the question #411 asks. |
| #409.6 A fourth delegate started over a limit of three | **No change.** One case, noticed and undone within minutes; the rule was plain. |
| #409.7 A measured range wrong in three review rounds | **Changed.** `checking-claims.md` asked for one representative and one boundary case, which does not cover a range over several inputs. It now asks to vary each input, alone and together, and the states between, or to narrow the claim or drop the number; and it treats a number corrected from a reviewer's measurement as a new claim. |
| #413 The full check ran beside the review and was thrown away | **Changed.** It runs once the reviews are settled. |
| #413 Delegates open the feedback file to learn that nothing is due | **Changed.** The brief names the triggers, and the coordinator logs what the delegate reports. |
| #413 Stage numbers collide across branches as decision numbers do | **Changed.** A stage's ID is a name and its number only its place. Existing IDs stay. |
| #413 Task files missed by both session stretches | Rows reached after a compaction: see `INVARIANT-RELOAD`. |
| Public #4 Incomplete reads of the main file | **Covered** by the new brief lines for delegates and by `INVARIANT-LOADING`. The reporter says the transcript does not show why. |
| Public #4 The read lister left out reads after the session moved into its checkout | **Changed.** Its warning names the folders it counted and the `--root` to add. A self-test case that failed first pins it. |
| Public #4, comment: an optional log of instruction reads, kept by the project, where no transcript lasts | **Declined.** Notes kept by every task were tried in four designs and each failed review ([decision](../decisions/adopter-feedback-and-evaluation.md#the-in-use-evaluation-samples-transcripts-at-checkpoints)), and an agent's own log leaves out what it missed. The reporter's caution is taken: a transcript that cannot be read never counts as a missed file. A harness that exports its transcripts would settle it. |

## What worked

#405 and its comments, #410, #412, #414, public #3 and #5 report the same things again: claims to falsify, planted mistakes, test first, rechecking only what fixes changed, refusing the unknown, and asking before deleting what is a user's. **Kept,** which also decided what not to shorten. Two led to a change: a reviewer is now also asked for a mistake that a replaced check caught and its successor misses (#414), and for the states between measured ones in a claimed range (#410).

## The owner's decision and wish

- **A briefed reviewer may fix wording (#407).** Changed in CONCORD-REVIEW-FIX, `closing-work.md`, `audits.md` and the settings page. The open points were settled so:
  - *Default or setting?* For every project, under either *Reviews* option, but only on the briefing agent's own unfinished work. That agent could make the same correction, so nothing new is granted. Where the owner asked for a review, the setting they chose still decides, so *report only* keeps its meaning.
  - *What is wording?* A typo, a stale name, a broken reference, or a sentence that contradicts what the work plainly says elsewhere. A change of what a rule, promise or number means is reported.
  - *How does the author see it?* As a diff of its own with each correction listed, read before merging.
- **Shorter directives, every subject kept (#408).** See [below](#shorter-directives).

[#404](external-reception-2026-12-31.md) has a report of its own.

## Shorter directives

Installed text, in words by `wc`, before and after. The round's additions come to roughly 500 words, so the text removed is larger than the difference.

| Installed | 0.2.7 | Now |
| --- | --- | --- |
| Main file template | 2,043 | 2,045 |
| All task guides, *regular* feedback level | 13,646 | 13,288 |
| All task guides, other levels | 13,646 | 12,639 |
| `rule-feedback.md`, opened by delegates in three of five sampled briefs | 1,267 | 592 |

- **Where the text went.** Guides repeated what the main file's three zones and *Always* rules say, and gave reasons that the specifications hold. The in-use review procedure, half of the feedback file, is a file of its own, `in-use-review.md`, which only the agent running a due review opens and which is not installed below the regular level.
- **How loss was guarded against.** A script compared every file's rule IDs and placeholders with 0.2.7: none is gone. IDs do not show a lost clause, so each changed unit was also read against its old wording.
- **What was not reached.** The issue mentions 15,000 words for a whole installed adoption as an agent's proposal. Rewording does not get there: the text is dense, most clauses were added on evidence, and 0.2.7 had just restored thirty that shortening had lost. Going further means leaving rules out, which needs evidence on which rules no longer earn their place, the subject of #404.

## Limits

The adopters' figures are their own and were not reproduced. Most evaluations are self-reviewed. No fresh reviewer read this round's changes; the author checked them alone. Whether agents reload better shows only in the next in-use evaluations.
