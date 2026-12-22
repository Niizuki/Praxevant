# Builds, development UI, and external tools

**Date** 2026-12-11 · **Updated** 2026-12-21 · **Status** Accepted

## Build on change, not on a schedule

*Recorded 2026-12-11.*

Builds run when something changes. EI-WARNINGS had asked for a scheduled build too, because a dependency audit can fail without a commit, and Praxevant's own CI ran weekly for that reason. The owner set it aside. A scheduled build spends work when nothing changed and reports to nobody in particular. The cost is that a new advisory surfaces in the next change that builds, so it is fixed in its own change rather than inside that work.

## The development frontend belongs to Prism

*Recorded 2026-12-12.*

Prism applies to every project ([decision](adoption-workflow-and-alignment.md#adopting-implementing-and-alignment)). A project without a user interface adds a lightweight development frontend over one representative workflow, through the boundary its existing consumers use, and applies TSUI to it ([TSUI-18](../../modules/prism/specification/conformance.md)). Foundation's EI-DEV-UI had asked every Foundation adopter for a development GUI, while Prism told a project without a UI to skip the pillar, so a standalone Prism adopter never met the requirement. The owner chose to keep the rule only in Prism. EI-DEV-UI is [retired](../../specification.md#retired-identifiers) rather than kept under its old ID, because its scope changed and Prism numbers its own requirements.

## Headless / non-interactive tool execution under FOUNDATION-SELECT (#247)

*Updated 2026-12-13.*

Evaluating open feedback item [`#247`](https://github.com/Niizuki/Praxevant-dev/issues/247) added a feasibility prompt to [Foundation’s technology selection](../../modules/foundation/technology-selection.md) and [`choosing-technology.md`](../../modules/foundation/instructions/reference/choosing-technology.md) to evaluate native CLI/background modes first (and isolated virtual displays or offscreen renderers where pixels are needed) whenever CI or agents invoke an external or GUI tool repeatedly, phrasing it as *headless or non-interactive execution* rather than *unattended* so it does not collide with Concord’s `working-unattended.md` autonomy terminology.
