# Verification and evidence

Status: normative.

## Evidence quality

**ANVIL-EVIDENCE-CONTENT — Evidence content.** Verification claims MUST identify the expectation, mechanism, observed outcome and relevant artifact or state. A claim over a range, such as a measured duration or limit, MUST rest on cases that vary each input, alone and together, and on states between those measured, or be narrowed to the cases measured. Evidence SHOULD include a reproducible reference such as a command, test identifier, source, input, or report. Do not retain secrets or sensitive data merely to improve auditability.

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

## Checks a project adds

**ANVIL-CHECKS — Trustworthy project checks.** This rule covers every automated check a project adds over its own code, documents or configuration, whichever pillar asks for it. A check MUST fail when it read nothing it was meant to read, MUST state what it does not cover, and MUST be shown to fail on a seeded fault, by a small self-test where practical. Making the fault impossible to express is preferred over any check, and a check that reads the material through its real structure, such as a language's own model or a format's own parser, SHOULD be preferred over one that matches patterns in text.

## Reporting

**ANVIL-REPORT-CONTENT — Report content.** A concise report SHOULD identify what was checked, actual results, challenged conditions, baseline failures and remaining limitations. Reports MUST distinguish tests not run, tests passed, negative controls passed (the intended fault was detected), and negative controls that failed to detect a fault. A report is not a substitute for the underlying evidence.

**ANVIL-RESULTS-KEPT — Kept results of long runs.** A test or check run that takes more than about five minutes, or less where the project sets a lower limit, MUST leave its full results in a persistent, searchable text file, such as the runner's detailed report or its log, in one results location shared by every checkout of the project, named so that the suite, the revision and the date can be read from the name. The report SHOULD cite the file, and later work SHOULD search kept results before rerunning such a run to answer a question they already answer. Kept results MUST be deleted once nothing needs them: when a later run of the same suite at a later revision supersedes them and no open record cites them, or when the suite or check they came from is removed or deprecated. Results an open record cites are kept until it closes.
