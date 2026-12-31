# Adopter feedback and in-use evaluation

**Date** 2026-12-12 · **Updated** 2026-12-31 · **Status** Accepted

## Feedback reaches Praxevant as issues, with consent

*Recorded 2026-12-12.*

Every adoption asks the owner whether agents may send feedback on Praxevant to Praxevant, and how much: important only, regular or none ([PX-FEEDBACK](../../specification.md#feedback-to-praxevant)). The question is asked whichever pillars are adopted, because feedback is about Praxevant as a whole. Invariant owns the [guide](../../modules/invariant/feedback.md), since it already owned feedback on rules, and its feedback file is installed whenever the owner chooses a level. Each issue is marked as a problem or positive in its title, because adopters cannot set labels on another repository and both kinds change the rules. The format follows the one an adopting Godot game chose for its own entries.

## Owners can change how feedback is sent

*Recorded 2026-12-12.*

The feedback guide sets defaults: search before writing, show a draft when the owner is present, and report defects as issues. The adopting owner can replace each with a standing ruling recorded in the installed feedback file: write without reading earlier issues, post without a draft, or fix a plain defect by pull request in the same format. One adopter's rulings (#144 to #146) showed that the defaults do not fit autonomous work, and that independent repeated reports are a signal that searching first would suppress. A change to what a rule requires stays an issue.

## The in-use evaluation samples transcripts at checkpoints

*Recorded 2026-12-12.*

One adopter tried four per-task designs, and each failed review (#164). A shared count raced between branches. Notes kept in Git were reordered or conflicted, and resolving the conflict meant reading entries the owner had ruled agents do not read. Notes written at the end of a task came after the last reviewed commit, a task had no clear edges in autonomous runs, delegates went unmeasured, and every finding rested on the agents’ own accounts. The evaluation now reviews a sample of sessions at checkpoints and reads loading and rule effects from their transcripts (#165). Ordinary tasks write nothing, and only the reviewer writes one status line. It still runs for as long as the level stays regular, sampled rather than per task. The owner accepted this change to the earlier wish for a per-task evaluation.

## Two channels once Praxevant is public

**2026-12-19.** Praxevant is published as a public repository, and GitHub cannot keep a public repository's issues private, while adopters' feedback describes their projects. The owner chose two channels. By default, feedback goes to the public repository's issues, and no issue names its project or quotes its code, which also removed the question whether issues may name the project. GitHub still shows the account that posts it. An owner may name another Praxevant feedback repository instead, and the projects of Praxevant's maintainer send theirs to the private working repository. Security problems go through private vulnerability reporting ([security policy](../../SECURITY.md)). Outside contributions arrive as public issues and pull requests ([contributing](../../CONTRIBUTING.md)); an accepted pull request is applied in the working repository and arrives in the next release.

Rejected: a private intake form, because it needs a hosted service holding a GitHub token and leaves contributors unable to follow their feedback; an organization with a private feedback repository, because every contributor given access would read everyone's feedback; and public issues only, because the maintainer's own projects share details that would become public.

## Feedback is evaluated before it is acted on

*Recorded 2026-12-12.*

In the rounds of 2026-12-12, nearly every adopter suggestion was carried out as written, and the owner judged that the issues were being implemented uncritically. Feedback reports what happened in one project. It does not show that a rule is wrong for every project, and a suggestion is one way to address it. Each issue is now checked against the rules and the current revision, its cause found and its change weighed against the cost to every reader and against recorded decisions, before anything changes. Declining is a normal outcome, and each disposition records its reasoning. The [feedback guide](../../modules/invariant/feedback.md#what-praxevant-does-with-it) holds the steps.

## Delegate cost is measured by hand for now

*Recorded 2026-12-20.*

Two projects measured where a long multi-agent run spent its usage, from the session transcripts and with the same weights, and found delegates at 82% and 85% of it (#319, #321). A reference script beside `list_instruction_reads.py` would make that measurement repeatable, and the in-use evaluation could report a delegate's starting context and instruction share. The owner chose not to add either yet: the script would be specific to one harness's transcript format, and its weights follow one vendor's pricing, which changes. The seventh round instead changed how delegates are briefed and resumed ([register](../audits/adopter-feedback-2026-12-seventh-round.md)). Reconsider when a third project measures delegate cost by hand, or when a harness publishes per-delegate usage that a script could read without weights of its own.

## The in-use review has a file of its own

*Recorded 2026-12-31.*

The procedure for in-use reviews was half of the installed feedback file, although only one agent runs it, at a checkpoint, and only at the regular level. Delegates opened that file to learn that nothing was due (#413). It is now `reference/in-use-review.md` with the ID `INVARIANT-IN-USE`, left out below the regular level. This follows INVARIANT-INS-AUDIENCE and does not reopen *one project file per rule*: the new file is one task's procedure.

## Fifth-round adopter feedback

*Updated 2026-12-13.*

Issues `#235` to `#243` are evaluated and resolved in [the fifth-round register](../audits/adopter-feedback-2026-12-fifth-round.md): delegates read target-checkout `AGENTS.md` from disk, self-check the task table, and record feedback only on friction triggers (`#235`, `#239`); in-use evaluation never records empty reviews or resets the counter when only the reviewer's own session ran (`#237`); `CONCORD-OBSERVATION` adds a third *fix all defects* rung covering large/broad root-cause fixes while keeping design/product decisions with the owner (`#238`); `decisions.md` adds process stopping as an explicit task-table trigger (`#240`); `list_instruction_reads.py` gains committed Git-history matching, cross-file moved-line suppression, and `--harness` / `--no-git-history` CLI options (`#242`); and `CONCORD-SWEEP` uses a checkable criterion of recent activity (24 hours then, 7 days since 2026-12-22, when audits also stopped removing anything by default) while exempting finished worktrees created by the current session (`#243`). `#236` and `#241` were confirmed without rule changes. Meanwhile, `ProjectEditor` was reassessed against Prism v0.2 draft with `TsuiBoundaryAnalyzer` extended to reject dynamic attribute/parameter names (`TSUI005`) alongside hidden and resembling language-level `PRISM-ENFORCEMENT` test cases (`42/42` tests passing).
