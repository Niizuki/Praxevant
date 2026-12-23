# Testing

Secondary · Anvil. Open this before changing behavior, a test or an automated check.

Write the test before the code. A test written against finished code asserts what the code does rather than what it should do, and the cases you thought of on the way are lost. [ANVIL-TDD]

Follow these steps by default, without being asked. Only the owner can switch them off for a task, and the report then says they were not done. A review does not authorize changing the code beyond the `Reviews` setting in the main file’s owner section, and a task to build something does not authorize destructive or outside checks, which only the owner can grant. [ANVIL-DEFAULT, ANVIL-TASK-AUTHORITY]

## Steps

1. **Know what to expect.** Take the expected behavior, limits and failures from the requirement. Run the existing tests the change can reach, and note by name any that already fail, so that they cannot hide a new failure. [ANVIL-STG-UNDERSTAND, ANVIL-STG-BASELINE, ANVIL-STG-DESIGN, ANVIL-FINAL-BASELINES]
2. **Write and run the test as soon as it can reach the behavior.** Use an existing entry point or add the minimum runnable path. See the test fail because the behavior is missing or wrong before implementing it. A compile error does not count. A failure that only an unfinished stub causes is not enough either: it shows that the test runs, not that it would catch a wrong result, so check that test as step 4 says where a mistake would matter. [ANVIL-TDD, ANVIL-RED-BEHAVIOR, ANVIL-RED-NOT-STUB, ANVIL-STG-SENSITIVITY]
3. **Write the smallest code that passes.** Then tidy it with the tests still passing. [ANVIL-STG-CONSTRUCT, ANVIL-STG-VERIFY]
4. **Check the test** where it passed at once, as a check of something that already holds always does, such as generated or optimized output or the absence of a call, or where a mistake would matter and step 2 did not cover it. Put a believable mistake into a throwaway copy of the project and see the unchanged test fail for the right reason. Never break the working files, even for a moment. Details are in `reference/proving-tests.md`. [ANVIL-EFFECTIVENESS, ANVIL-INTEGRITY, ANVIL-CHALLENGE-MATERIAL, ANVIL-EXISTING-BEHAVIOR, ANVIL-STG-CHALLENGE, ANVIL-CHALLENGE-ISOLATED]
5. **Repeat** in small steps. Before finishing, run the wider suite and state the scope you ran, so that nobody reads a narrow pass as a full one. A result is stale once a later edit reaches what it covered. A change to documents alone still needs the checks that read them. [ANVIL-INCREMENTAL, ANVIL-STG-CONCLUDE, ANVIL-FOCUSED-BROAD, ANVIL-NO-RITUAL]

## Special cases

| Case | Do this |
| --- | --- |
| Fixing a bug | Reproduce it with a failing test first, and check that it fails for the reason you diagnosed. If it passes before the fix, the defect is not where you think. Where the same defect could recur, such as a check missing from each member of a set, make the test cover the set, so that the next member to repeat it fails. [ANVIL-BUGS-REFACTORS] |
| Refactoring | Cover the current behavior first. [ANVIL-BUGS-REFACTORS] |
| A test passes or fails without a code change, for example with order, timing or shared state | Treat it as a defect. Find the cause and fix it, or record it as open work and keep open every claim that rests on it. Never retry, skip or delete it, or mark it as expected to fail, to get a pass; a skip the owner approves follows `reference/changing-tests.md`. [ANVIL-UNRELIABLE-DEFECT] |
| Other agents or processes use the same working tree | Write and run a failing test in your own worktree, so that it breaks nobody else's run. If you cannot run code, hand the test over marked as not yet seen failing. Whoever commits it must have seen it fail. [ANVIL-INTEGRITY, ANVIL-TDD] |
| The compiler already prevents the mistake | No test is needed. [ANVIL-STATIC-GUARANTEES] |
| Test first is impractical | Say why, then do step 4. [ANVIL-TDD] |
| Adding or changing an automated check over code, documents or configuration | Prefer making the mistake impossible, then a check built on the compiler’s model or a real parser, over matching patterns in text. Make it fail when it reads nothing, say what it does not cover, and see it fail on a planted mistake, kept as a small self-test where practical. [ANVIL-CHECKS] |
| A requirement changed, a test looks obsolete, or a test should skip itself | Follow `reference/changing-tests.md`. |
| A run takes more than about five minutes | Keep its full results, such as the runner's detailed report or log, in `<results folder>`, named by suite, revision and date, and cite the file in your report. Search kept results before rerunning a long run to answer a question they already answer. Delete results a later run of the same suite supersedes, unless an open record cites them, and those of a removed or deprecated suite. [ANVIL-RESULTS-KEPT] |

## Good tests

- Add a test only for a reason you can name: a requirement, a comment or document that claims behavior in a named case, an assumption the code relies on, including one about a dependency, a pairing that must hold, such as a credential and the target it was issued for, or a regression risk. Without one, leave it out: a speculative test freezes incidental behavior into a contract. [ANVIL-TEST-PURPOSE, ANVIL-STOPPING-RULE]
- Cover distinct behavior, limits and risks, not every line. Reuse existing tests. [ANVIL-TEST-PURPOSE, ANVIL-NO-RITUAL, ANVIL-VALUE-NOT-VOLUME, ANVIL-REUSE-VALID]
- Make each test pass alone and in any order, on data and folders of its own, never a developer’s or user’s. [ANVIL-UNRELIABLE-DEFECT]
- Take expected values from the requirement. Do not mock what you are testing. [ANVIL-TEST-PURPOSE]
- Test UI behavior automatically. Judge only appearance by eye, and say so. [ANVIL-UI-BEHAVIOR]
- Match effort to risk. Never skip a check that matters to save time. If you cannot run one, say why. [ANVIL-PROPORTIONALITY, ANVIL-EFFORT, ANVIL-BATCHING, ANVIL-STOPPING-RULE, ANVIL-NO-MINIMIZE, ANVIL-EXCEPTIONS, ANVIL-OPTOUTS, ANVIL-SCALE-REUSE]
- Passing on one platform says nothing about another. [ANVIL-PLATFORM-HONESTY]

## Evidence traps

These produce confident wrong results. [ANVIL-EVIDENCE, ANVIL-EVIDENCE-CONTENT]

- A reading taken while something is still running says nothing about the finished result.
- A summary of a wide search can hide the cases that disprove it. Look for them directly.
- Explaining an error in a measurement does not remove it from the figures. Recompute them.
- Name the revision behind any measurement of something that keeps changing.
- Where the repository is checked out more than once, use absolute paths, so that you check the copy you changed.
- Run the tool rather than reasoning about what it would do.
- Encodings and line endings lose data silently. When input matches nothing, check them first.
- A negated or early-exiting pipeline, such as `! tool | grep -q` under `pipefail`, and a check for an absence whose producing tool can fail silently, both pass without evidence. Prove them with a mistake.
