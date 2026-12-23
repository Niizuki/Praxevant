# Reliable code

Secondary · Foundation. Open this when writing code that handles errors, logs, security or trust boundaries, untrusted input, or development shortcuts; when deleting, replacing or migrating something or adding a temporary solution; or when changing how the project is set up, built, tested, warned on, or run.

“Production” here means `<what reaches users in this project, and the development aids that must stay out of it, or in general: whatever reaches users, such as a deployed service, a published release or a shipped client build>`.

| When you | Do this |
| --- | --- |
| return an expected failure | Make it a typed result, so the caller cannot forget the failure path. Translate it where it leaves your code. Never swallow an error, log it twice or pass on a library’s exception. Never catch every exception to report a fault as a refusal or an expected outcome, or a crash passes as a deliberate failure. [FOUNDATION-ERRORS] |
| write code that can fail | Handle partial failure, retry, cancellation and concurrency on purpose. Log with context, and leave secrets out. [FOUNDATION-ROBUST] |
| accept input or act for a user | Check the input and the permission, and give the least access that works. [FOUNDATION-TRUST] |
| receive something unknown or invalid | Stop with a clear error before changing anything. This covers unknown users, permissions, operations, formats and versions, and values outside their limits, in nested records too. Take identity and authority from a verified login or the system’s own verified state, never from what the request claims, from delivery or possession, or from a look-alike structure. Test both what you accept and what you refuse: a guard whose refusal no test asserts can fail open unseen. [FOUNDATION-REFUSE] |
| exempt something from a check because a stored state says it is inactive | First find the code that acts on that state. A value that only reaches headers or documents enforces nothing. [FOUNDATION-REFUSE] |
| need data for a test or example | Invent it. Never use real personal data or recordings of real use. Give each test its own data and folders, such as its own user folder, never a developer’s or user’s. [FOUNDATION-TEST-DATA] |
| add a development shortcut | Keep it off by default and visible when on. Production, or an unknown environment, must refuse it, and a test must prove that. Do not rely on an environment name anyone can edit. Production startup also refuses known insecure settings. If nothing ships yet, keep it from users and record when that test will be added, such as with the first release build. [FOUNDATION-TRUST] |
| add a workflow | Give developers a way to run it, see its logs and reproduce its failures. Keep development, test and production data and access apart. [FOUNDATION-OPERATE] |
| handle a major failure | Make sure it is visible and can be recovered from without digging through logs. [FOUNDATION-RECOVERY] |
| finish a feature | Add the idempotent fixtures or seed data that demonstrate it in the same change, so a fresh clone can show it and its tests keep up. [FOUNDATION-REPRODUCE] |
| change how the project is set up, built, tested or run | Keep the commands in the main file working from a clean checkout, and its Setup line naming every tool and version they need. Give a clear error for a missing prerequisite or setting. [FOUNDATION-REPRODUCE] |
| meet a compiler, analyzer, linter or dependency audit warning | Fix one your change causes or touches; an older one elsewhere is a defect outside your task. If one must stay, suppress it by its code, in the smallest scope, with the reason beside it. Never turn off warnings as errors or grow the baseline of existing warnings. A dependency audit that starts failing without a code change gets its own change. [FOUNDATION-WARNINGS] |
| add a project, a package of your own or a language to the build | Turn on warnings as errors for it, locally and where checks run, and see one deliberate warning fail the build. [FOUNDATION-WARNINGS] |

Also open `reference/replacing-and-removing.md` when deleting, replacing or migrating something, or adding a temporary solution, and `reference/dev-tools.md` when building a development console or test login.
