# Feedback to Praxevant

Praxevant learns what its rules do from the projects that use them. This guide says how an adopting project’s agents send that back: whom they ask, how much they send, where and in what form. [CORE-FEEDBACK](../../specification.md#feedback-to-praxevant) makes the question part of every adoption. This guide applies whether or not the project adopts Invariant.

Feedback concerns Praxevant only: its rules, adoption material, examples and checks. The project’s own rules, code, people and plans are never its subject. They appear only as the situation in which a Praxevant rule was applied, and only as far as the owner allows.

## Asking the owner

Ask during adoption, among the [questions for the owner](../../adoption/README.md#questions-for-the-owner) asked in one batch in step 2 of the [procedure](../../adoption/README.md#procedure). Ask in every adoption of any part of Praxevant, whichever pillars are selected, and again on an update only if no answer is recorded. The one exception is an owner whose [own defaults for every project](../../adoption/owner-settings.md#your-own-defaults-for-every-project) name a level: install that and do not ask. It adds no wait of its own. Until the owner answers, send nothing and record the question as open.

Ask in these words or close to them:

> Praxevant improves from what happens when projects use it. May agents working here send feedback on Praxevant’s rules to the public Praxevant repository, as GitHub issues, which are notes on a website that anyone can read? Each issue describes what happened when a Praxevant rule was applied here, as a problem or as something that worked. It never names this project and never contains secrets, personal data or your code. It is posted from the GitHub account the agent uses, usually yours, so anyone can see that account’s name on it. You see each one before it is sent when you are there to answer; otherwise it is sent and you get a link to it, unless you say you always want to see it first. If you do not answer this question, nothing is sent. Choose one:
>
> 1. **Important only.** Rare: a Praxevant rule conflicted with another rule or with this project’s, misled an agent, wasted a lot of work, or caught a real defect.
> 2. **Regular.** Also smaller friction, practices that worked well here and that Praxevant lacks, why parts of Praxevant were left out, and, at checkpoints such as the end of a stage, a review of a sample of recent work, read from the agents’ session logs: whether the installed rules helped or hindered, and whether agents opened the right instruction files.
> 3. **None.** Send no feedback.

Do not ask separately how issues are sent: each is shown as a draft first where the owner can answer before the work ends, and is posted with its link reported otherwise. The final report lists that default. Record an owner’s choice to post at once, or always to see drafts first, as the standing ruling in [Channel](#channel). An issue leaves out the project, not its sender: GitHub shows the account that posts it, and that account’s public repositories may point to the project. Never call feedback anonymous without saying so. Every issue describes the project generically, for example “a .NET game with a Godot client”, and never names it.

Record the level, any [standing ruling](#channel) on how issues are sent, the date and who answered in the installed [feedback file](instructions/reference/rule-feedback.md) and in the adoption record. Install that file whenever the owner chooses a level, even if Invariant is not otherwise adopted. At the regular level also install the [in-use review file](instructions/reference/in-use-review.md); below it, leave that file, its row in the task table and the in-use paragraph of the main file’s Praxevant section out. The owner can change the answer or a ruling at any time. An agent never raises its own level.

## Levels

| Level | Send |
| --- | --- |
| Important only | Only when a Praxevant rule contradicted another rule or the project’s own so that the owner had to decide; could not be applied without a guess that changed the outcome; led or nearly led to a material mistake, lost data or substantial wasted work; or caught a real defect that would otherwise have shipped. Also when adoption itself failed, for example through a broken link or a missing file. Expect a few issues a year. |
| Regular | Everything in Important only, and every other situation that [INVARIANT-FRICTION](README.md#advocated--feedback-on-rules) records: a rule that needed a small guess, cost work without visible benefit or worked as intended, a practice of the project that worked and that Praxevant lacks or holds in a weaker form, and the reasons for leaving a pillar out during adoption. Also the [in-use evaluation](#in-use-evaluation) of real work, reviewed at checkpoints. |
| None | Nothing. A project that adopts Invariant still keeps its local entries. |

The levels decide how often to send, not what to record. The local entry is written under INVARIANT-FRICTION either way.

## In-use evaluation

`INVARIANT-IN-USE` · At the regular level, the installed rules are also evaluated in real work, for as long as the level stays regular. Adoption shows what the rules say. Real work shows what they cost and what they catch, and whether agents open the files their tasks need, and that changes as the project and the rules change. Feedback written only at adoption time comes before anyone has used the rules.

The evaluation reviews a sample of finished work at checkpoints. Ordinary tasks and delegates write nothing for it: they keep no notes and no count, and report nothing about themselves. Notes written by every task cost every task, and they fail under parallel work. A shared count raised on two branches merges as a conflict or loses a task. Notes kept in Git are reordered or conflict on merge, and resolving the conflict means reading entries an owner may have ruled that agents do not read. Under delivery by pull request, notes written at the end of a task come after its last reviewed commit. A task has no clear edges when one autonomous session runs many stages, and delegates go unmeasured. Above all, an agent’s account of itself misses what it missed. The tool calls in the session’s transcript, read by someone else, do not.

1. **Checkpoints.** Adoption installs when a review is due without asking, and the owner can change it: at events the project already has, such as closing a stage, a milestone or a set of work, and after a number of pull requests merged since the last review, ten by default, or commits to the main branch where the project uses no pull requests. The first review comes early: after three merges, or at the first such event if it is sooner. The owner can ask for a review at any time. A checkpoint that closed without work of its own, such as a stage the owner ended by a decision, makes no review due. Record the checkpoints in the installed [review file](instructions/reference/in-use-review.md). The short [status file](../../adoption/templates/adoption-record.md#status-file) holds the date and links of the last review and how many merges make the next one due. Only the reviewer writes that line, once per review, so parallel branches do not race on it.
2. **Who reviews.** The agent that coordinates the work, where one does, or else the agent that reaches the checkpoint. It checks whether a review is due before it opens a pull request, so that the status line goes in with it, or runs it next as its own documentation pull request where running it first would hold up the work. Merges are counted by merge time since the last review’s own pull request merged, not by number, or from the pull request the status line names where it names one. Other agents need not check. A rule that fires at a moment no row of the task table names belongs in the main file, so the main file names the checkpoints and the check.
3. **Sample** up to five sessions finished since the last review, of different kinds of work, such as product code, tests, documents, tooling and delivery, and at least one delegate where any ran. Fewer is enough when fewer finished. Name the kinds of work no finished session reached as not sampled. A session is one agent’s transcript, whatever it was asked to do, so a long autonomous run and a reviewer it briefed are sampled alike. Leave out the adoption, its fresh-agent trial and the reviewing session. If every finished session since the last review is the reviewing session itself, never record an empty review and never reset the merge counter: leave the review due for the next session, or, in projects that normally work in single long sessions, sample that session’s own completed work from its transcript and mark the report `self-reviewed`.
4. **Read loading from the transcript,** never from the agent’s account. List the instruction files the session opened, in order, from its tool calls. Compare them with the rows of the task table that its work matched, at the start and as it reached later work. Note which it needed, which it needed and missed or opened late, and which were mostly unneeded. Give the likely cause of each miss or unneeded file, such as task wording in the table that did not match the work, a file that bundles unrelated rules, or a main file that still carries rules few tasks need. The layout’s split between primary rules and task files is right for a project only if agents open what their work needs, or slightly more. Adoption step 6 checks this once, on an invented task.
5. **Check rule effects against actions.** For each installed rule the session’s work triggered, and each its report claims to have followed, look at its tool calls. Did it follow the rule, for example by running the test and seeing it fail before changing the code? Did the rule catch something or settle a decision faster? Did it cost work without visible benefit, need a guess, or pull against another rule or the project’s own? Was it skipped or worked around, and why? A rule that changed nothing needs no row.
6. **Send** one summary: a `problem` issue for what hindered and a `positive` issue for what helped, linked to each other, titled `Adopter feedback (<kind>): In-use evaluation · <what stood out>`. Group repeated findings on one rule into one row with a count. Add a table of the sampled sessions, by kind of work, with the files each opened, needed, missed and did not need, and the causes. It goes in the `problem` issue when a file was missed or mostly unneeded, otherwise in the `positive` issue. Skip an issue whose list would be empty. Take nothing else from the transcripts, which hold everything the session saw, and follow [Privacy](#privacy). Then record the date and links in the status file. A situation that qualifies as important is sent at once, as usual.

**Transcripts.** Claude Code keeps each session in `~/.claude/projects/<checkout>/<session>.jsonl`, where `<checkout>` is the checkout’s full path with every character other than a letter or digit replaced by `-`, and its delegates in `<session>/subagents/`. Codex CLI keeps each session, a delegate’s included, in `~/.codex/sessions/<year>/<month>/<day>/rollout-<time>-<id>.jsonl`, or in `~/.codex/archived_sessions/`. Other harnesses keep similar logs. The reference script [list_instruction_reads.py](tools/list_instruction_reads.py) lists the instruction files that a Claude Code or Codex CLI transcript’s tool calls read, with the call numbers. It tells the harness from the records, and ends with an error for a transcript it does not know, because an empty list would read as if no file had been opened. It counts the Read tool and shell commands that read a file, such as `cat`, `sed`, `head` and `Get-Content`, including through loops whose body reads, brace expansion, comma lists, continued lines and a `cd` into the folder, followed by `&&` or `;`, and splits commands outside quoted strings. Text handed to a program in a heredoc or here-string is not a command, unless a shell runs it. It marks a read part when it takes a range or a line limit, or when its own output is piped into a filter such as a search, a count or a line limit, unless the call’s result shows the whole file. It also counts a tool result that shows a run of the file’s own lines, matched against the working-tree files and their committed Git history so reads of versions changed since the session remain recognizable, marked as shown. Where it leaves calls out because of their folder, it names the folders it counted and those the session worked in later. It leaves out the results of search and edit tools, diffs, listings, file names in tool results, look-alike names, reads after a change to the home folder or to a folder outside the checkout, together with that call’s result, and files outside the session’s checkout, which is the folder the session started in and, where it started in a subfolder, the nearest folder above it that holds the instruction files, not past the repository’s root. The script looks this up on the machine running it, so give the checkout with `--root` when the transcript’s folders do not exist there. A delegate that worked in its own worktree, such as one in the temporary folder, reads files there: give each such folder with `--root`. A full path counts only where it names the instruction file itself in the checkout or a given folder. Its `--self-test` holds those cases. For another harness, add an event adapter under `ADAPTERS`, teach `detect()` its records, and keep the cases. Where a sampled session’s transcript is kept in another environment, such as a cloud session’s container, run the review there, or ask the owner to export the transcript or to approve reading it. Where it cannot be read at all, run a fresh agent on an invented task of the same kind, in the harness the work ran in, as adoption step 6 does, and read its transcript instead. An invented task stands in for an unreadable transcript only, not for a kind of work that no session reached. Where the harness keeps none at all, take the agent’s own account and mark it as self-reported. A transcript that cannot be read never counts as a missed file.

The evaluation stops only when the owner lowers the level or tells agents to stop it. At the important-only level it does not run unless the owner asks for it. It is the one exception to INVARIANT-FRICTION’s “without a trigger, write nothing”: its reviews are written at checkpoints.

## Kinds

Each issue is one of two kinds, named in its title.

| Kind | Use it when |
| --- | --- |
| `problem` | A rule was unclear, contradicted another, cost work without benefit, missed something the project had to invent, or adoption material was wrong or broken. |
| `positive` | A rule caught a real mistake or worked as intended where that was in doubt, or a practice of the project worked and Praxevant lacks it or holds a weaker form. |

When one situation has both, open two issues and link them.

## Channel

Open an issue in the Praxevant repository, one per situation, at the end of the task in which it happened. By default that is the public [Niizuki/Praxevant](https://github.com/Niizuki/Praxevant/issues), where anyone can read every issue. The owner may name another Praxevant feedback repository the project can reach, such as a private one kept by Praxevant’s maintainer; record it in the installed feedback file. Write each issue to be read alone, because issues are read one at a time. Link a related issue by its number, never as “the issue above”.

The table gives the defaults. The project’s owner can replace any of them with a standing ruling, which is recorded in the installed feedback file and followed until the owner changes it. Without a recorded ruling, use the default.

| Step | Default | A standing ruling may instead |
| --- | --- | --- |
| Before writing | Search open and closed issues. If one covers the same rule and situation, comment there with the new evidence. To correct or supersede your own earlier issue, comment on it and link the new one. | Write without reading earlier issues, so that independent sessions reporting the same thing show as repetition rather than as one agent echoing another. Praxevant’s owner groups the duplicates. |
| Before posting | When the owner can answer before the work ends, show the draft and post it on their go-ahead. When they will only read the report at the end, as in an autonomous run, post it under the recorded level and report the link. | Post each issue as soon as it is written, without showing a draft, and report the link. Or always show the draft first, and hand it over unposted where the owner cannot answer. |
| A plain defect | Report it as a `problem` issue. A plain defect is one whose fix changes no rule’s meaning: a broken link, a missing file, a repeated line, text that renders in the wrong place. | Fix it by pull request against Praxevant’s main branch, titled and described in the [format](#format) below. Praxevant’s owner reviews it and decides whether to merge. A change to what a rule requires stays an issue. |

If you cannot post, for example because the repository is private to you or no GitHub access is configured, keep the finished draft in the local entry and tell the owner. Never send it elsewhere. A pull request you cannot open becomes an issue.

Report a security problem in Praxevant itself, such as a check script that runs input it should not trust, through private vulnerability reporting on the public repository, never as an issue. At the level *none*, or before the owner has answered, give it to the owner instead.

## Format

Title: `Adopter feedback (<kind>): <Pillar> <rule IDs> · <what happened>`. Where no rule ID fits, name the file or the adoption step.

For example: `Adopter feedback (problem): Folio FOLIO-LINK · links are required but nothing checks that they resolve`.

Body:

```markdown
**Kind:** problem | positive · **Level:** important | regular
**Pillar and rules:** <pillar> <IDs, or the file or adoption step>
**Praxevant revision read:** <commit or release>

**Situation.** What the agent was doing, what the rule said and what happened. Give the evidence: counts, commands, file names where allowed. Describe the situation rather than rating the rule.

**Suggestion.** Optional. What would have helped, if it is clear.

---
Feedback from <a generic description of the project>, recorded locally in `<path>`.
```

Keep it short. One situation, its evidence and at most one suggestion.

## Privacy

Leave out secrets, credentials, personal data, customer information and the names of people. Never name the project, quote its code, or cite a path, link or identifier that contains its name: describe the project generically and the situation in your own words. Anyone can read an issue in the public repository, and an issue elsewhere may become public with its repository.

## What Praxevant does with it

Feedback is evidence from one project, not a request to implement. Whoever acts on it, the owner of the rules or an agent working for them, evaluates each issue before changing anything for it, and changes nothing for an issue that has not been evaluated. A positive issue is evaluated the same way, because a practice that worked in one project is not yet a rule for every project.

1. **Check the facts.** Read the rules the issue names, at the revision it read and at the current one. Confirm the situation it describes, and reproduce it where a check, a fixture or a script can. Note whether a later change already covers it.
2. **Find the cause.** Decide whether the rules are wrong, unclear or missing, or whether the cause lies in the project, its local changes or one agent’s reading. One agent misreading a clear rule is weak evidence. The same misreading in several sessions or projects is strong.
3. **Weigh it.** Ask whether the change helps most adopters or only the one reporting, what it costs every reader in length and attention, which rules and recorded decisions it touches, and whether it reopens a [settled alternative](../../docs/decisions/README.md#settled-alternatives), which needs new evidence. Treat the adopter’s suggestion as one option. Consider changing less, changing something else, or nothing.
4. **Decide and record why.** The outcome is one of: changed as suggested, changed differently, already covered, declined, or kept as an open question with what would settle it. Declining is a normal outcome. Give the evidence and reasoning behind each, not only the outcome. A change that reverses an owner’s decision or an earlier wish, alters a design decision, or adds a dependency or a tool goes to the owner first, with a recommendation.
5. **Verify the change.** Pin it with a check or self-test that fails without it, where one can. Measure changes to adoption material with [adoption trials](../../trials/README.md) before release.

Group duplicates and related issues, but evaluate each one. Record each disposition, with its reasoning, in the feedback register under [the audits](../../docs/audits/README.md), in the change history when a rule changed, and in the pull request that closes the issue, or in a closing comment when no pull request does.
