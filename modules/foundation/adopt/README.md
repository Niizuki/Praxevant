# Adopt Foundation

This folder is for the agent adopting Foundation (a Praxevant [**Engineering Pillar**](../../../specification.md#two-sets)). It is read once, in full, and never copied into the project. The files a project installs are in [instructions](../instructions/). The [specification](../README.md), [configuration](../configuration.md) and [technology selection](../technology-selection.md) settle edge cases.

## Questions for the owner

Ask these together with the rest of the adoption’s [questions for the owner](../../../adoption/README.md#questions-for-the-owner), in one batch near the start. Give each a recommendation, and use the last column when no answer comes.

| Question | Ask when | Without an answer |
| --- | --- | --- |
| Where do checks run: locally, on the owner’s own runners or on hosted CI? | The owner has not decided | Record it as undecided, with your recommendation of the smallest option that meets the need. |
| Is each product in use that has a paid plan or a restrictive licence approved? | One is in use without a recorded approval | Record it as unapproved. |

## Light adoption

Only when the owner asks for it, as [Light adoption](../../../adoption/README.md#light-adoption) in Praxevant’s adoption procedure describes. Install [Reliable code](../instructions/reliable-code.md) and fill in its placeholders. Leave the other files and the pillar’s *Check the project* steps for a full adoption, and record them as waiting with that trigger.

## Decision table

| File | Install when | Otherwise | Why |
| --- | --- | --- | --- |
| [Reliable code](../instructions/reliable-code.md) | Always | — | Failure handling, logging, untrusted input, reproducible setup and build warnings. |
| [Configuration](../instructions/configuration.md) | The project has settings | Leave it out and record it as waiting until it holds, or as inapplicable if it never can. | Validated settings that fail early and safely. |
| [Choosing technology](../instructions/reference/choosing-technology.md) | Always | — | Approval for paid products, a recorded reason for each choice and where checks run. |
| [Replacing and removing](../instructions/reference/replacing-and-removing.md) | Always | — | Protects data and users during deletions, migrations and temporary solutions. |
| [Development tools](../instructions/reference/dev-tools.md) | The project has or plans development aids, such as a console or test login | Leave it out and record it as waiting until one is planned. | Keeps those aids out of production. |

## Steps

Work through the [general checklist](general-checklist.md). It sends you to [this pillar’s steps](checklist.md) once the files are installed.
