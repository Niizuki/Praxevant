# Worked Anvil walkthrough (C# / .NET)

Non-normative illustrative example for a hypothetical .NET project; not Anvil's governing instructions or a standalone conformance standard.

## Scenario

Add promo code validation (`PromoCodeValidator.Validate(subtotal, expiresAtUtc, utcNow)`):
- Valid only when `subtotal >= 100m` and `expiresAtUtc > utcNow`.
- Return a specific failure reason so callers do not rely on a generic boolean:

```csharp
public enum PromoFailureReason { BelowMinimumSubtotal, Expired }

public sealed record ValidationResult(bool IsValid, PromoFailureReason? FailureReason);
```

## 1. Baseline and increment

- **Baseline:** `dotnet test` passes (18/18 existing tests). [ANVIL-STG-BASELINE]
- **Increment:** Implement `PromoCodeValidator.Validate` with boundary checks for subtotal (`-1.00m`, `0.00m`, `99.99m`, `100.00m`) and UTC expiry (`expiresAtUtc == utcNow` vs `expiresAtUtc > utcNow`). [ANVIL-STG-UNDERSTAND, ANVIL-STG-DESIGN]

## 2. Weak RED vs. meaningful RED

Use the existing validator entry point if it is already callable. If the validator is new, add only the callable signature and minimal body needed to run the test. Write the subtotal cases as soon as they can reach that method, before adding the subtotal rule. If an existing validator already checks expiry, the subtotal test can fail on a concrete $99.99 case while the existing expiry behavior still works. [ANVIL-TDD, ANVIL-RED-BEHAVIOR]

```csharp
// Weak absence/stub RED: fails on NotImplementedException, not on wrong logic.
// Even a broken implementation returning new(true, null) or wrong bounds could slip past this assertion.
[Test]
public void Validate_ReturnsResult()
{
    var result = validator.Validate(100m, futureUtc, nowUtc);
    Assert.That(result, Is.Not.Null);
}

// Meaningful RED: targets exact boundaries and distinct failure reasons (4 test cases).
// C# attribute arguments cannot be decimal constants, so [TestCase(99.99, ...)] would pass a double
// and depend on framework conversion; TestCaseData<decimal, ...> keeps the exact decimal values typed at
// compile time (NUnit checks them against the method's parameters when the test runs, not at build time).
public static IEnumerable<TestCaseData<decimal, bool, PromoFailureReason?>> SubtotalCases =>
[
    new(-1.00m, false, PromoFailureReason.BelowMinimumSubtotal),
    new(0.00m, false, PromoFailureReason.BelowMinimumSubtotal),
    new(99.99m, false, PromoFailureReason.BelowMinimumSubtotal),
    new(100.00m, true, null),
];

[TestCaseSource(nameof(SubtotalCases))]
public void Validate_EnforcesMinimumSubtotal(decimal subtotal, bool expectedValid, PromoFailureReason? expectedReason)
{
    var result = validator.Validate(subtotal, futureUtc, nowUtc);
    Assert.That(result.IsValid, Is.EqualTo(expectedValid));
    Assert.That(result.FailureReason, Is.EqualTo(expectedReason));
}
```

Confirm RED against a minimal stub (`throw new NotImplementedException()`). Note: because that stub failure only proves the test runs on missing behavior (**absence/stub RED**), it does **not** yet prove sensitivity to subtle boundary bugs once implemented. [ANVIL-RED-BEHAVIOR, ANVIL-RED-NOT-STUB]

## 3. GREEN and targeted challenge (good vs. bad mutant)

Implement the minimal validator so `dotnet test` passes (22/22: 18 baseline + 4 subtotal cases). Then evaluate sensitivity for the new behavioral checks [ANVIL-CHALLENGE-MATERIAL]:

- **Bad mutant (invalid evidence):** Deleting a semicolon or breaking types causes a compile error (`CS1002`). Compile failures do not prove assertion sensitivity. [ANVIL-CHALLENGE-PLAUSIBLE]
- **Plausible behavioral mutant (valid evidence):** Flip `subtotal >= 100m` to `subtotal > 100m` in an isolated copy.

Two lightweight isolation options (never mutate the active working tree as a fallback):

1. **Disposable `git worktree`, fail-closed** (carries over staged, unstaged, and untracked files; removes only what it created) [ANVIL-LIGHT-ISOLATION, ANVIL-CONFIRM-RECHALLENGE, ANVIL-CHALLENGE-DISPOSAL]:
   ```pwsh
   # PowerShell 7.4+. The script block scopes the preference changes so they do not leak into your session.
   & {
       $ErrorActionPreference = 'Stop'                  # cmdlet errors throw
       $PSNativeCommandUseErrorActionPreference = $true # non-zero exit codes from git/dotnet throw too

       $repoRoot = git rev-parse --show-toplevel
       $id = [guid]::NewGuid().ToString('N')
       # Unique paths cannot collide with anything pre-existing. If the sandbox blocks the temp folder,
       # use a gitignored scratch folder inside the repository instead, and never stage it.
       $challengeDir = Join-Path ([IO.Path]::GetTempPath()) "anvil-challenge-$id"
       $patchPath = Join-Path ([IO.Path]::GetTempPath()) "anvil-work-$id.patch"
       $worktreeCreated = $false
       try {
           git -C $repoRoot diff HEAD --binary --output=$patchPath
           git -C $repoRoot worktree add --detach $challengeDir HEAD
           $worktreeCreated = $true
           if ((Get-Item -LiteralPath $patchPath).Length -gt 0) { git -C $challengeDir apply $patchPath }
           $untracked = (git -C $repoRoot ls-files -z --others --exclude-standard) -split "`0" | Where-Object { $_ }
           foreach ($f in $untracked) {
               $dest = Join-Path $challengeDir $f
               New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
               Copy-Item -LiteralPath (Join-Path $repoRoot $f) -Destination $dest -Force
           }

           # Apply the >= to > mutant inside the disposable copy only, and prove it applied:
           # a mutant that silently did not apply would "survive" and fake a coverage gap.
           $target = Join-Path $challengeDir 'src/Promo/PromoCodeValidator.cs'
           $original = Get-Content -Raw -LiteralPath $target
           $mutant = $original.Replace('subtotal >= 100m', 'subtotal > 100m')
           if ($mutant -eq $original) { throw 'Mutant did not apply; no result to report.' }
           Set-Content -NoNewline -LiteralPath $target -Value $mutant

           # Here a failing test run is the expected outcome, so read the exit code instead of throwing.
           $PSNativeCommandUseErrorActionPreference = $false
           $report = Join-Path $challengeDir "$id.trx"
           dotnet test $challengeDir --results-directory $challengeDir --logger "trx;LogFileName=$id.trx"
           $exitCode = $LASTEXITCODE
           $PSNativeCommandUseErrorActionPreference = $true

           $caseName = 'Validate_EnforcesMinimumSubtotal(100.00m,True,null)'
           [xml]$run = Get-Content -Raw -LiteralPath $report
           $case = @($run.TestRun.Results.UnitTestResult | Where-Object testName -CEQ $caseName)
           if ($case.Count -ne 1) { throw "Expected one result for $caseName." }
           $message = ([string]$case[0].Output.ErrorInfo.Message).Trim() -replace '\s+', ' '
           $expected = 'Assert.That(result.IsValid, Is.EqualTo(expectedValid)) Expected: True But was: False'
           if ($exitCode -eq 1 -and $case[0].outcome -eq 'Failed' -and $message -ceq $expected) {
               "Mutant detected by $caseName."
           } elseif ($exitCode -eq 0 -and $case[0].outcome -eq 'Passed') {
               Write-Warning 'Mutant SURVIVED: the suite and boundary case passed.'
           } else {
               throw "Inconclusive run. Inspect the test output for $caseName."
           }
       } finally {
           Remove-Item -LiteralPath $patchPath -Force -ErrorAction SilentlyContinue
           if ($worktreeCreated) { git -C $repoRoot worktree remove --force $challengeDir }
       }
   }
   ```
   The TRX file identifies the failing NUnit case and assertion. If your adapter formats either differently, inspect its result before adapting the comparison.
2. **Fixture-local negative control (zero production edits, specific scope):** Appropriate when directly exercising a data-driven validator, parser, schema, or shared contract suite — for example, feeding a malformed promo-rule JSON/config fixture to a rule loader, or running a shared `IPromoPolicy` contract test suite against a faulty double. It does **not** replace an executable mutant when verifying a concrete production branch like `subtotal >= 100m` inside `PromoCodeValidator`. [ANVIL-FIXTURE-CONTROL]

**Catching a surviving mutant:** Suppose the initial test pass focused on subtotal and overlooked an explicit expired-timestamp case, passing `futureUtc` everywhere. When a second mutant removes the `expiresAtUtc > utcNow` check in the isolated worktree, the suite still passes (`22/22`). The surviving mutant exposed missing coverage — add 2 boundary cases for `expiresAtUtc == utcNow` (expired) and `expiresAtUtc == utcNow.AddSeconds(1)` (valid), confirm the mutant now fails for `Expired`, discard the worktree, and rerun `dotnet test` on the intact active tree (`24/24`). [ANVIL-CHALLENGE-SURVIVED, ANVIL-CONFIRM-RECHALLENGE]

## 4. Concise completion report ("what good looks like")

> **Scope:** Implemented `PromoCodeValidator.Validate` (`subtotal >= 100m`, `expiresAtUtc > utcNow`) under Anvil at Praxevant `0.2.5` (`software-engineering` profile).
>
> **Observed positive checks:**
> - Baseline: `dotnet test` — 18 passed, 0 failed.
> - Final state: `dotnet test --no-restore` — 24 passed, 0 failed (4 subtotal boundary cases, 2 UTC expiry boundary cases added).
>
> **Negative evidence / challenges (fail-closed disposable `git worktree`, uncommitted diff & untracked files applied):**
> - Subtotal mutant (`>=` -> `>`, applied and confirmed in the copy): caught by `Validate_EnforcesMinimumSubtotal(100.00m,True,null)` (`IsValid` expected `True`, but was `False`).
> - Expiry guard removed: initially survived; added `Validate_EnforcesUtcExpiry` (`== utcNow` / `+1s`), re-challenged in worktree, and caught (`Expired` expected).
>
> **Integrity & limitations:** Disposable worktree and patch removed cleanly; `git status` verified intact; final `dotnet test` rerun passed on active working tree. Static analyzer (`dotnet format --verify-no-changes`) not run (not configured in project).

For the same task assessed requirement by requirement, see the [example conformance report](conformance-report.md).

### When the regression test is enough

Suppose a later bug report says a promo code still works at its exact expiry time. A short completion report for that fix could read:

> - Reproduced with `dotnet test --filter Validate_EnforcesUtcExpiry`. At `expiresAtUtc == utcNow`, the existing test expected `Expired` and got a valid result.
> - Fixed the expiry comparison to require `expiresAtUtc > utcNow`.
> - Reran the same test unchanged. The equality case and the case one second before expiry both passed.
> - Ran the full suite with `dotnet test`: 24/24 passed.
> - Stopped there. The pre-fix failure already showed that the test catches this exact boundary defect. [ANVIL-STG-CHALLENGE]
