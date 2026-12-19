# Delegating and working in parallel

Tertiary · Concord. Open this when handing work to another agent or coordinating parallel work.

- Pass on only authority, effort and budget you have (never raise them). Give goal, context, owned files, limits, verification checks and escalation triggers; you own the combined result. [CONCORD-DELEGATE]
- Name the task files matching the piece, for a reviewer `closing-work.md` included, and tell the delegate to read `AGENTS.md` and those files from disk, not a copy loaded at its start, which may predate your edits, check the main task table itself at start for omitted rows, and open new rows reached mid-task. [CONCORD-DELEGATE]
- Scope each piece to one run ending with finished work committed and a clear stop state. Bound loops (such as review rounds) with a ceiling, state expected cost before expensive agent runs, and share remaining fan-out without exceeding the task total (`report total started`). [CONCORD-DELEGATE, CONCORD-FANOUT]
- Tell delegates to log rule feedback only when a friction trigger in `rule-feedback.md` fires (none otherwise), naming entries in their report. [CONCORD-DELEGATE]
- Isolate concurrent edits via explicit file ownership or separate worktrees. Respect real readiness gates, then verify combined behavior together before closing. [CONCORD-COORDINATE]
