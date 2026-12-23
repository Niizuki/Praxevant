# A guide for contracts, tried on four cases

**Date** 2026-12-23 · **Question** whether Praxevant should say what a contract must answer, which `KEYSTONE-ENGINE` asked for only in a clause · **Method** the contracts of three adopting projects compared, a one-page draft written from what they share, then two fresh readers applied the draft to three of those contracts and to a module without one, from a fourth project, reading code and tests but running nothing

## The cases

| Case | What the draft found |
| --- | --- |
| A numbered capability contract with its own completeness review, in a component platform | Four real gaps the review had missed or repeated: cancellation halfway leaves connected parts behind, occupancy rests on the caller’s word, two promises were “shown” by a counter that would be zero either way, and a stated limit is false. |
| A small file module without a written contract, in a game | Three traps for its next caller: overlapping writers, stale bytes on a second save, and two failures that look alike. The contract came to 13 lines. |
| A seam between two interchangeable stores, written as prose beside headers | Two real gaps: whether a query survives into the next work item, where the two stores differ, and a zero handle that is valid. |
| A formal procedure contract with a grammar and named refusals | Nothing that would mislead a caller. Read literally, the draft would have added labels and a mapping that nobody needs. |

## What changed in the draft

- The project’s own stricter form stands, and a promise gets a name only where others will cite it.
- Name and scope became one question. Status, ownership and how users learn of a change were cut, because they found nothing.
- Added: which failure wins, being cancelled or killed halfway, what is taken on the caller’s word, how long a handle or open query stays valid, and comparing several implementations where the contract is silent.
- Evidence now asks to open the test and see that it could fail, because naming one would have passed the empty check above.
- The question on change is skipped when every user is in the same repository.

The result is `KEYSTONE-CONTRACT` and [its guide](../../modules/keystone/instructions/reference/contracts.md). It prescribes no naming, versions or layout: the three projects do each differently and with reason.

## Limits

Both readers judged that an able author would have changed a few sentences, not the shape. The readers knew the questions while they looked. The final text was not tried on them again. A weaker author, a project with no habit of contracts and a contract written with the guide from the start were not tried. The gaps were read from code, not reproduced, and belong to their projects.
