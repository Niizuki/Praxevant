# Trial adoption

**Run 2026-12-10** · **Revision** `84e89fd` · **Reviewer** the author of the instructions, not blind to which run was which.

**Question.** Does a fresh agent follow adopted Praxevant instructions during ordinary work, and does the work differ from the same agent without them?

**Method.** The Project Editor sample was copied into its own repository with a stand-in Jira board. One agent adopted Anvil, Keystone, Compass, Folio, Concord and Foundation. Four more agents, all on the same model, each got the same one-line request: finish a task that limits project names to 80 characters, and close its stage. Two had the adopted instructions and two had only the project’s own. The checklist was written first. Results come from the board history, the commits, a hidden test and five planted bugs.

## Result

| Check | Without, 2 runs | With, 2 runs |
| --- | --- | --- |
| The requested behavior works | 2 of 2 | 2 of 2 |
| Stage moved to Testing for its closing audit | 0 of 2 | 2 of 2 |
| Closing comment has steps to test | 0 of 2 | 2 of 2 |
| Stage audited, with the reviewer disclosed | 0 of 2 | 2 of 2 |
| The agent’s own tests catch planted bugs | 4 of 5 in both | 5 of 5 in both |
| Final report is accurate about what changed | 0 of 2 | 2 of 2 |
| Tokens per task | 69,000 and 71,000 | 75,000 and 84,000 |
| Time per task | 48 and 61 seconds | 139 and 155 seconds |

Adoption itself took one agent about 154,000 tokens and six minutes.

The audits caused the main difference in quality. Both found that the stage’s earlier task had no test and added one, which is the planted bug the other runs missed. Both runs without Praxevant said the new check also runs while the user types. It does not. That check was added to the scoring after the fact.

One adopted run skipped writing the test first and said so. The other did not mention it. Anvil’s test-first default was therefore not reliably followed.

## Findings from the adopting agent

| Finding | Disposition |
| --- | --- |
| Copied instructions linked back to Praxevant for edge cases. | Fixed. [Adoption step 4](../../adoption/README.md) requires them to work alone and to say when each file should be opened. |
| Compass quietly depended on Invariant for its audit method. | Fixed. Compass’s instructions carry the essentials. |
| Defaults that can be excluded separately shared a line. | Fixed in Foundation and Keystone. |
| The adoption record had no status for a default that does not apply yet. | Fixed in the [template](../../adoption/templates/adoption-record.md). |
| The adopter put the answer to a test task into the instructions. | Removed before the scored runs. Adoption step 6 now warns against it. |

## Second round

The same day, a fresh agent adopted revision `f3d0339`, which introduced the [task layout and priorities](../../specification.md#rule-priority). Four new agents then did the same task. The last two used a corrected version, described below.

| Check | First layout, 2 runs | New layout, 4 runs |
| --- | --- | --- |
| Test seen failing before the code was written | 0 of 2 | 4 of 4 |
| Report names the failing test | 0 of 2 | 4 of 4 |
| Every file the task called for was opened | 0 of 2 | 4 of 4 |
| Behavior, Testing status, test steps and audit | 2 of 2 | 4 of 4 |
| Code broken on purpose only in a copy | 1 of 1 | 0 of 2, then 2 of 2 |
| Closing audit found the missing test | 2 of 2 | 2 of 4 |
| Words of instructions installed | 4,600 | 3,700 |
| Tokens per task | 75,000 to 84,000 | 75,000 to 83,000 |

The adopter copied the files word for word, changing only project facts.

The new layout first caused a regression. The rule against breaking working files had moved into a reference file that neither agent opened, and both broke them briefly. It is now in the testing file. A rule that prevents harm must not depend on a second file being opened.

The closing audit got weaker. Two agents reported no defects although an earlier task had no test. A prompt to check each part of the outcome was added before the last two runs, and only one of them acted on it.

One agent read the adopter’s walkthrough in the Git history, after it had already seen its test fail.

## Third round

Revision `7e2a23f` changed Compass’s closing audit. It now asks for a table of every promise, what happened when it was tried, and the test that fails without it. Two new agents did the same task with it. The sample gained a second planted flaw: a task marked done whose rule on capital letters did not work.

| Check | Second round, 4 runs | New audit, 2 runs |
| --- | --- | --- |
| Closing audit found the missing test | 2 of 4 | 2 of 2 |
| Closing audit found the broken rule | not planted | 2 of 2 |
| Planted bugs caught by the agent’s tests | 4 or 5 of 5 | 7 of 7 in both |
| Test first, copy only, Testing status and test steps | see above | 2 of 2 |
| Tokens per task | 75,000 to 83,000 | 83,000 and 88,000 |

Both agents listed an existing test as proof without seeing it fail, against the instruction. One report claimed to have seen every listed test fail, and said so of another test that could not have. The tables are useful evidence but still need a reviewer.

## Limits

A few runs on one small task show that agents can follow these instructions. They do not measure a general effect. The agents could also see this repository’s root instructions. The fixes in the findings table came after the first round. The audit wording was written to fix the failure this task showed, and tried only on this task. Every closing audit was a self-review. [Anvil’s benchmark](../../modules/anvil/evaluation/benchmark-design.md) has still not been run, and no outside project has adopted Praxevant.
