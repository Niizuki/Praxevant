# Verification and evidence

Status: normative.

## Evidence quality

**ANVIL-EVIDENCE-CONTENT — Evidence content.** Verification claims MUST identify the expectation, mechanism, observed outcome and relevant artifact or state. Evidence SHOULD include a reproducible reference such as a command, test identifier, source, input, or report. Do not retain secrets or sensitive data merely to improve auditability.

The following descriptive evidence classes are not a universal correctness ranking:

- **Observed positive:** the check succeeds on the intended result.
- **Observed negative:** the check detects a known relevant incorrect result.
- **Challenged and restored:** both positive and negative observations exist, and integrity of the final result has been confirmed.
- **Independent corroboration:** an independent source, method or checker supports a claim.
- **Inferred / unverified:** the claim rests on reasoning or incomplete evidence, not an observed check.

A positive check does not imply negative sensitivity. Multiple checks sharing the same incorrect assumption may all succeed. Verification against an incorrect requirement does not establish that the requirement itself is correct.

## Meaningful negative evidence

**ANVIL-CHALLENGE-PLAUSIBLE — Plausible, on-target challenges.** A challenge SHOULD represent a plausible mistake within the expected behavior: an omitted boundary check, changed predicate, incorrect mapping, known counterexample, or equivalent domain-specific fault. The check MUST detect the intended discrepancy; infrastructure failure, unrelated errors, arbitrary syntax breakage, or unrelated timeouts MUST NOT count as success. Likewise, failing solely because a target is an unimplemented stub or placeholder (for example, an unimplemented placeholder error or empty default output) proves that the check executes on absence, not that it detects subtle behavioral defects.

**ANVIL-CHALLENGE-SURVIVED — Surviving challenges.** If a challenge survives, the agent MUST NOT claim that the check detects that fault. Investigate missing coverage, ambiguous requirements or an equivalent mutant. Strengthen checks only where justified by the expected behavior, and repeat as appropriate.

## Isolation and cleanup

**ANVIL-CHALLENGE-ISOLATED — Isolated challenges.** Deliberately incorrect executable or stateful variants MUST be evaluated in an appropriately isolated disposable environment or equivalent controlled fixture. The agent MUST preserve user changes and prevent unauthorized deployment, persistent state changes, external writes and other consequential effects. If suitable isolation cannot be established, skip the challenge and disclose why.

**ANVIL-CHALLENGE-DISPOSAL — Bounded disposal and integrity.** Challenge, verification and disposal MUST form one bounded workflow. Cleanup is required even if verification fails or is interrupted, insofar as the environment permits. Prefer environment-enforced disposal over relying on later manual restoration. After a challenge, confirm the intended artifact is intact and relevant checks pass on the final state; if that cannot be established, report unresolved integrity rather than successful completion.

## Reporting

**ANVIL-REPORT-CONTENT — Report content.** A concise report SHOULD identify what was checked, actual results, challenged conditions, baseline failures and remaining limitations. Reports MUST distinguish tests not run, tests passed, negative controls passed (the intended fault was detected), and negative controls that failed to detect a fault. A report is not a substitute for the underlying evidence.
