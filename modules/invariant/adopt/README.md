# Adopt Invariant

This folder is for the agent adopting Invariant (part of Praxevant’s [**Agent OS Kernel**](../../../specification.md#two-sets)). It is read once, in full, and never copied into the project. The files a project installs are in [instructions](../instructions/). The [specification](../README.md) and [instruction authoring](../instructions.md) settle edge cases.

## Questions for the owner

The feedback question is one of the adoption’s few [questions for the owner](../../../adoption/README.md#questions-for-the-owner), asked in one batch near the start, because feedback leaves the project. The other two are not asked: install the last column, list it in the final report with how to change it, and record an answer the owner gives anyway.

| Question | Ask when | Without an answer |
| --- | --- | --- |
| May agents send feedback on Praxevant, without naming the project, to Praxevant, and how much? Use the words of the [feedback guide](../feedback.md#asking-the-owner). | Every adoption, whichever pillars are adopted, unless the owner’s [own defaults](../../../adoption/owner-settings.md#your-own-defaults-for-every-project) name a level | Level none: nothing is sent. |
| Is each feedback issue shown as a draft first, or posted at once? | Never asked | Shown first where the owner can answer before the work ends, and posted and reported otherwise. |
| At the regular level, when is a sample of finished work reviewed? | Never asked | After the first three merged pull requests, then every ten, and at each stage or milestone the project closes. |

## Light adoption

Only when the owner asks for it, as [Light adoption](../../../adoption/README.md#light-adoption) in Praxevant’s adoption procedure describes. Install [Writing rules and agent instructions](../instructions/reference/writing-instructions.md) and [Feedback on rules](../instructions/reference/rule-feedback.md), at the regular feedback level also [In-use review](../instructions/reference/in-use-review.md), and fill in their placeholders.

## Decision table

| File | Install when | Otherwise | Why |
| --- | --- | --- | --- |
| [Writing rules and agent instructions](../instructions/reference/writing-instructions.md) | Always | — | How to write and change rules and instructions so nothing is lost. |
| [Feedback on rules](../instructions/reference/rule-feedback.md) | Always when Invariant is adopted. Also, without Invariant, whenever the owner chose a feedback level under the [feedback guide](../feedback.md). | Record the owner’s answer, “none”, in the main file. | Where to record rules that were unclear, contradictory or useful, and how much of it goes to Praxevant. |
| [In-use review](../instructions/reference/in-use-review.md) | Whenever the owner chose the regular feedback level, with or without Invariant. | Leave it out with its row in the main file and the in-use paragraph of its Praxevant section, and in *Feedback on rules* remove the words about reviews. Record `INVARIANT-IN-USE` as not applicable at the chosen level. | How a sample of finished work is reviewed at checkpoints. |

## Steps

Work through the [general checklist](general-checklist.md). It sends you to [this pillar’s steps](checklist.md) once the files are installed.
