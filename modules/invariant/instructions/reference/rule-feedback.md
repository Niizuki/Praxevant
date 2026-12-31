# Feedback on rules

Tertiary · Invariant. Open this when a rule was unclear, contradicted another, wasted work or caught a real mistake, or when a practice worked here that the rules lack.

## Record it

Add one short entry to `<path>` for a Praxevant rule, or to `<path for project rules>` for one of the project’s own rules: the date, the revision of the rules you read, the rule’s ID, whether it is a problem or positive, what you were doing and what happened. Describe the situation, not your opinion of the rule. Leave out secrets and personal data. End the entry with a newline and refer to no other entry by its position, because entry files may be merged line by line. If none of these happened, write nothing. [INVARIANT-FRICTION]

Entries on the project’s own rules are for its owner and are never sent to Praxevant.

## Send it to Praxevant

The owner chose `<important | regular | none>` on `<date>`. Issues go to `<Niizuki/Praxevant | the feedback repository the owner named>` and never name this project. Standing rulings: `<none, or which of steps 1, 4 and 5 the owner changed>`.

| Level | Send |
| --- | --- |
| important | Only when a Praxevant rule conflicted with another or with this project’s, so that the owner had to decide; misled you into a mistake or a guess that mattered; cost a lot of work for nothing; caught a real defect; or adoption material was broken. |
| regular | Every entry on a Praxevant rule, and the reviews `reference/in-use-review.md` describes. |
| none | Nothing. Keep the entry only. |

Never open an issue for a security problem in Praxevant, such as a script that runs input it should not trust. Give it to the owner, or, where the level above lets you send, report it through private vulnerability reporting on the public repository, `Niizuki/Praxevant`.

1. At the end of the task, search that repository’s issues, open and closed. If one covers the same rule and situation, comment there with your evidence. If the owner ruled that agents do not read earlier issues, skip this and open a new one.
2. Otherwise open one issue per situation, titled `Adopter feedback (problem): <Pillar> <rule IDs> · <what happened>`, or `(positive)`. Start the body with the kind, the level, the pillar and rule IDs and the revision, then the situation with its evidence, then an optional suggestion. End with a generic description of the project, such as “a .NET game with a Godot client”, and the path of the entry. Write it to be read alone, and link related issues by number.
3. Leave out secrets, personal data, people’s names, this project’s code and name, and any path, link or identifier that contains the name.
4. If the owner can answer before your work ends, show the draft and post on their go-ahead, unless they ruled that issues are posted as soon as they are written. If they will only read your report at the end, as in an autonomous run, post it and report the link, unless they ruled that they always see drafts first: then keep the draft and give it to them.
5. If the owner ruled so, fix a plain defect, such as a broken link or a repeated line, by pull request instead, with the same body. A change to what a rule requires stays an issue.
6. If you cannot post, keep the draft in the entry and tell the owner.

[INVARIANT-FEEDBACK]
