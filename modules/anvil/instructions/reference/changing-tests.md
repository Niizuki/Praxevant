# Changing and removing tests

Tertiary · Anvil. Open this when a requirement changes or a test looks obsolete.

| Case | Do this |
| --- | --- |
| Your task changes a requirement | Update or remove the tests it replaces in the same task. Never keep old behavior just to satisfy them. [ANVIL-FOLLOW-REQUIREMENTS] |
| A test mixes old and valid checks | Split it and keep the valid part. [ANVIL-SPLIT-MIXED] |
| A requirement is replaced | Test the new behavior, and that the old one is refused if it should be. [ANVIL-REPLACED-WITHDRAWN] |
| A requirement is withdrawn | Remove the tests that protect only that. [ANVIL-REPLACED-WITHDRAWN] |
| A test fails and you do not know why | Do not assume the requirement changed, and do not copy what the code does. Find the intended behavior or ask. [ANVIL-CONTRACT-AUTHORITY, ANVIL-RESOLVE-AMBIGUITY] |
| You want to skip or disable a test, or mark it as expected to fail | Only with the owner’s approval, and name it in the report as a check not run. If the skip outlasts the task, also record it in the project’s status file with its reason, date, who approved it and when it ends. [ANVIL-NO-SILENT-SKIP] |
| A test skips itself, or ends without a verdict such as inconclusive, when something it needs is missing, such as a binary, a device or an operating-system feature | It needs no approval. It must check only for that, never for the result, and never end as passed. The report must name each such skip as a check not run. Any other check before the assertions must fail the test, not end it without a verdict. Find these outcomes in the detailed results, because summaries can leave them out of every count. [ANVIL-NO-SILENT-SKIP] |
| A test looks old or redundant | Report it. Remove it only in an authorized audit, after showing that its requirement is gone or another test covers it. Age, speed and failure are not reasons. [ANVIL-RETIRE-CRITERIA, ANVIL-RETIRE-PROCEDURE, ANVIL-RETIRE-AUTHORITY] |
