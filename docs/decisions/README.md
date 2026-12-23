# Repository decisions

Architectural and governance decisions for Praxevant, organized as topical files updated in place per [FOLIO-TOPICAL](../../modules/folio/README.md#opinionated--organize-by-domain-and-proximity). Superseded historical records live in [the structured archive](../archive/README.md) and are excluded from active instruction searches.

| Decision | Last updated | Status |
| --- | --- | --- |
| [Repository composition](repository-composition.md) | 2026-12-19 | Accepted |
| [Working identity](working-identity.md) | 2026-12-13 | Accepted |
| [Unified pillar layout and identifiers](pillar-layout-and-identifiers.md) | 2026-12-13 | Accepted |
| [Instruction architecture](instruction-architecture.md) | 2026-12-21 | Accepted |
| [Adoption workflow and structural alignment](adoption-workflow-and-alignment.md) | 2026-12-22 | Accepted |
| [Owner settings and authority](owner-settings-and-authority.md) | 2026-12-22 | Accepted |
| [Git delivery and workspace sweeps](git-delivery-and-sweeps.md) | 2026-12-22 | Accepted |
| [Builds, development UI, and external tools](build-and-external-tools.md) | 2026-12-21 | Accepted |
| [Adopter feedback and in-use evaluation](adopter-feedback-and-evaluation.md) | 2026-12-20 | Accepted |
| [Adoption trials](adoption-trials.md) | 2026-12-21 | Accepted |
| [Topical decisions and structured archive](topical-decisions-and-archive.md) | 2026-12-23 | Accepted |

## Settled alternatives

These were considered and set aside during design. Reopen one only with new evidence.

| Alternative | What was chosen instead |
| --- | --- |
| A pillar above the others for specification quality | Invariant is a peer. |
| A separate pillar for agent-native applications | Keystone covers agent-facing capability contracts and integration. |
| Stages running in parallel inside a campaign | Stages are sequential. Independent work sits outside the campaign. |
| A fixed number of tasks or subagents | Real readiness, isolation and capacity decide. |
| Numeric thresholds for package size, extraction, package age or technology scores | They prompt judgment and never act as automatic gates. |
| A required manifest, profile schema or adoption tool | Plain Markdown records stay the authority. Since 0.2.2 an [optional tool and manifest](adoption-workflow-and-alignment.md#updates-are-made-by-a-tool-and-judged-by-an-agent) help with updates. |
| An official PHP baseline | None planned. PHP projects can still adopt. |
| Numbering every rule | Stable IDs, which survive insertions. |
| One naming, version and layout scheme for contracts | `KEYSTONE-CONTRACT` says what a contract answers. The project keeps its own form ([trial](../audits/contracts-guide-2026-12-23.md)). |
| Numbered or date-keyed ADRs | Topical decision files updated in place, with superseded records moved to a structured archive ([FOLIO-TOPICAL](../../modules/folio/README.md#opinionated--organize-by-domain-and-proximity), [FOLIO-ARCHIVE](../../modules/folio/README.md#opinionated--organize-by-domain-and-proximity)). |
| One project file per rule | One per task. Every extra file is another one to miss. |
| Keeping observations out of external trackers | A tracker may hold them. Phases stay as notes on the parent item. |
| A reference script that measures what each delegate costs from transcripts (#319, #321) | Measured by hand for now ([decision](adopter-feedback-and-evaluation.md#delegate-cost-is-measured-by-hand-for-now)). Reconsider when a third project measures it by hand. |
