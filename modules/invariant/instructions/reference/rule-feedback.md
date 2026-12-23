# Feedback on rules

Tertiary · Invariant. Open this when a rule was unclear, contradicted another, wasted work or caught a real mistake, when a practice worked here that the rules lack, and at the regular level when an in-use review is due.

## Record it

Add one short entry to `<path>` for a Praxevant rule, or to `<path for project rules>` for one of the project’s own rules: the date, the revision of the rules you read, the rule’s ID, whether it is a problem or positive, what you were doing and what happened. Describe the situation, not your opinion of the rule, because an agent tends to agree with the rules it works under and never sees what would have happened without them. Leave out secrets and personal data. End the entry with a newline and refer to no other entry by its position, because entry files may be merged line by line. If none of these happened, write nothing, except for the in-use evaluation below. [INVARIANT-FRICTION]

Entries on the project’s own rules are for its owner and are never sent to Praxevant.

## Send it to Praxevant

The owner chose `<important | regular | none>` on `<date>`. Issues go to `<Niizuki/Praxevant | the feedback repository the owner named>` and never name this project. Standing rulings: `<none, or which of steps 1, 4 and 5 the owner changed>`.

| Level | Send |
| --- | --- |
| important | Only when a Praxevant rule conflicted with another or with this project’s, so that the owner had to decide; misled you into a mistake or a guess that mattered; cost a lot of work for nothing; caught a real defect; or adoption material was broken. |
| regular | Every entry on a Praxevant rule, and the in-use evaluation below. |
| none | Nothing. Keep the entry only. |

Never open an issue for a security problem in Praxevant, such as a script that runs input it should not trust. Give it to the owner, or, where the level above lets you send, report it through private vulnerability reporting on the public repository, `Niizuki/Praxevant`.

1. At the end of the task, search that repository’s issues, open and closed. If one covers the same rule and situation, comment there with your evidence. If the owner ruled that agents do not read earlier issues, skip this and open a new one.
2. Otherwise open one issue per situation, titled `Adopter feedback (problem): <Pillar> <rule IDs> · <what happened>`, or `(positive)`. Start the body with the kind, the level, the pillar and rule IDs and the revision, then the situation with its evidence, then an optional suggestion. End with a generic description of the project, such as “a .NET game with a Godot client”, and the path of the entry. Write it to be read alone, and link a related issue by its number.
3. Leave out secrets, personal data, people’s names, this project’s name and its code, and any path, link or identifier that contains the name: describe the situation in your own words.
4. If the owner can answer before your work ends, show the draft and post on their go-ahead, unless they ruled that issues are posted as soon as they are written. If they will only read your report at the end, as in an autonomous run, post it and report the link, unless they ruled that they always see drafts first: then keep the draft and give it to them.
5. If the owner ruled so, fix a plain defect, such as a broken link or a repeated line, by pull request instead, with the same body. A change to what a rule requires stays an issue.
6. If you cannot post, keep the draft in the entry and tell the owner.

## In-use evaluation

At the regular level, a sample of finished work is reviewed at these checkpoints: `<closing a stage, a milestone, … | none>`, and when as many pull requests have merged since the last review as `<status path>` names. The first review after this level is switched on is due after three merged pull requests, or at the first checkpoint if that comes sooner. The agent coordinating the work runs a due review, or, where none does, the agent that finds it due. Check before opening your pull request whether it is due, and run it then, so that the status line goes in with it. Where that would hold up the work, as when its issues wait for the owner, open your pull request and run the review next as its own documentation pull request, and say so in your report. Count the pull requests merged after the last review’s own pull request merged, by merge time, not by number. That pull request is the one that added the review’s status line; `git log -S` with the line’s text finds its commit. Where the status line itself names the pull request to count from, count from that one.

1. Pick up to five sessions finished since the last review, of different kinds of work, such as product code, tests, documents, tooling and delivery, one of them a delegate where any ran. Fewer is enough when fewer finished. Name the kinds no session reached as not sampled. Leave out adoption work and your own session. If every finished session since the last review is your own, never record an empty review and never reset the merge counter: leave the review due for the next session, or, in projects that normally work in single long sessions, sample your own completed work from its transcript and mark the report `self-reviewed`. Transcripts are in `<transcript folder>`.
2. List the instruction files each session opened, from its tool calls, never from its own account: `<command, such as python list_instruction_reads.py --instructions AGENTS.md docs/engineering -- SESSION.jsonl>`. Compare them with the task-table rows its work matched, at the start and as it reached later work. Note which it needed, which it missed or opened late, which were mostly unneeded, and the likely cause of each, such as table wording, a file mixing unrelated rules or a main file carrying too much.
3. Check the rules its work triggered, and those its report claims, against its tool calls: which it followed, which caught something or settled a decision, which cost work without visible benefit or needed a guess, and which it skipped or worked around, and why.
4. Where a sampled session’s transcript is kept in another environment, such as a cloud session, run the review there or ask the owner to export it or approve reading it. Where it cannot be read at all, run a new session on an invented task of the same kind, in the harness the work ran in, and read its transcript. Do not invent tasks for kinds of work no session reached. Where the harness keeps none, use the agent’s own account and mark it self-reported.
5. Send a `problem` issue for what hindered and a `positive` issue for what helped, linked, titled `Adopter feedback (<kind>): In-use evaluation · <what stood out>`. Group repeated findings on a rule into one row with a count. Add a table of the sampled sessions with the files each opened, needed, missed and did not need, and the causes: in the `problem` issue if a file was missed or mostly unneeded, otherwise in the `positive` one. Skip an empty one. Take nothing else from the transcripts.
6. In `<status path>`, record the date and links, and set the next review at `<10>` merged pull requests.

[INVARIANT-FEEDBACK]
