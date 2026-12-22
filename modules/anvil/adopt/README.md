# Adopt Anvil

This folder is for the agent adopting Anvil (a Praxevant [**Engineering Pillar**](../../../specification.md#two-sets)). It is read once, in full, and never copied into the project. The files a project installs are in [instructions](../instructions/). The [specification](../README.md) and its [`software-engineering` profile](../profiles/software-engineering.md) settle edge cases. Projects with stricter assurance needs can also evaluate [optional add-ons](optional-addons.md).

## Questions for the owner

Anvil asks the owner nothing of its own at adoption. Whether a review may fix what it finds is the *Reviews* [owner setting](../../../adoption/owner-settings.md), which every adoption installs. The adoption’s [questions for the owner](../../../adoption/README.md#questions-for-the-owner) cover the rest.

## Light adoption

Only when the owner asks for it, as *Light adoption* in the [adoption procedure](../../../adoption/README.md#light-adoption) describes. Install [Testing](../instructions/testing.md) and fill in its placeholders.

## Decision table

| File | Install when | Otherwise | Why |
| --- | --- | --- | --- |
| [Testing](../instructions/testing.md) | Always | — | The test-first rule and the completion gate for every behavior change. |
| [Proving tests](../instructions/reference/proving-tests.md) | Always | — | How to check that a test can fail, when it matters. |
| [Changing and removing tests](../instructions/reference/changing-tests.md) | Always | — | Keeps requirements when tests change or go. |
| [Checking claims in prose](../instructions/reference/checking-claims.md) | The project has prose that code, tests or readers are built from, such as a thesis, a specification, or a design reference that holds formulas or contracts, even where code is the main artifact, or documents such as readmes or records that say what its checks or tests cover | Leave it out. | Applies fail-first checking to claims that no test runs, including claims about what a check covers. Praxevant’s adoption procedure describes prose-first repositories. |

## Steps

Work through the [general checklist](general-checklist.md). It sends you to [this pillar’s steps](checklist.md) once the files are installed.
