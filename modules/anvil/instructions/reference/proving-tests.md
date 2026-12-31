# Proving tests

Tertiary · Anvil. Open this to check that a test can fail by breaking the code on purpose.

1. **Pick a believable mistake**, such as a missing check, a wrong comparison or a wrong mapping. Bad test data is enough when it exercises the real check. A faulty fake proves nothing about production code. [ANVIL-CHALLENGE-PLAUSIBLE, ANVIL-FIXTURE-CONTROL]
2. **Work in a throwaway copy**, such as `git worktree add --detach` or a temporary folder. Carry over your uncommitted changes and new files. In Git, save `git diff HEAD --binary` to a file and run `git apply` on it in the copy, then copy each file that `git ls-files --others --exclude-standard` lists. Where no worktree can be made, use a scratch folder that Git ignores. Before breaking anything, check that the copy has the change under test. Keep it away from real credentials, data and deployments. [ANVIL-LIGHT-ISOLATION]
3. **Check that the mistake took, then run the unchanged test.** Count the changed lines and see the build succeed, because an edit that matched nothing, or a failed build that leaves old binaries, runs the unchanged code. Where you compare outputs instead of running a test, first compare a run with no mistake planted, which must show no difference. The right assertion must fail for the right reason. Give the run a time limit where the mistake can stop a loop from ending, such as in a step size, a bound or an exit condition. [ANVIL-CONFIRM-RECHALLENGE]
4. **Throw the copy away**, even after a failure. Never commit the mistake. Remove only what you created, then confirm that the real code is intact and passes. [ANVIL-CHALLENGE-DISPOSAL, ANVIL-CHALLENGE-TEMP, ANVIL-STG-INTEGRITY]

If no safe copy is possible, skip this and say so. Never break the working code instead. [ANVIL-CONFIRM-RECHALLENGE]

New tests often miss a believable mistake, such as a removed field or an index left unclamped, that only an older test or none catches. If the test still passes, do not claim it catches that mistake. Improve the test, or name the mistake in your report as not caught. Pick another one if it breaks no requirement. Repeat the check if you later change the code or the test. [ANVIL-CHALLENGE-SURVIVED, ANVIL-CONFIRM-RECHALLENGE]
