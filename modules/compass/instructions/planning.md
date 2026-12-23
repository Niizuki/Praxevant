# Planning

Secondary · Compass. Open this when planning multi-step work, roadmaps, campaigns or stages, checking dependency gates, closing a roadmap/stage, or managing deferred matters and open-record indexes.

The plan lives in `<path>`, and the open-records index lives in `<path>`. If the work has an issue or an item in Jira or another tracker, also open `reference/tracker.md`. When closing a stage or campaign, also open `audits.md`.

| When you | Do this |
| --- | --- |
| take on or decompose work | Treat ordinary work as a feature or task; state outcome, scope and acceptance criteria. Add phases (sized for one agent run ending in committed work) only if helpful, each a working slice through every layer it needs rather than one layer, or stages/campaigns/roadmaps only when real dependency chains warrant them, closing a chain with an integration stage — stages never nest. [COMPASS-UNITS, COMPASS-DECOMPOSE] |
| maintain a roadmap | Keep at most one active finite roadmap; start a successor only for a new coordinated outcome. Stand-alone tasks and audits need no roadmap. [COMPASS-ROADMAP] |
| plan parallel or sequenced pieces | Give each item a stable ID and separate display order from real prerequisites so insertions preserve references. State each prerequisite as a gate, such as contract verified, integrated, audited or accepted by the owner. [COMPASS-IDENTITY, COMPASS-GATES] |
| plan substantial work or finish a feature or stage | Follow the `Planning expansions` setting in the main file’s owner section (`strict`: commissioned scope only; `natural`: actively look for 1 natural expansion when planning substantial work; `exploratory`: actively look for 2 natural expansions + 1 clearly labeled speculative bet when planning, plus 1+ grounded natural expansions at feature/stage completion when real evidence reveals a concrete seam or leverage point — skip with a one-line reason if genuinely self-contained, never invent filler). Put every proposal under **Proposed expansions (uncommissioned)** with rationale and rough cost/risk, never inside active stages or deferred obligations, never auto-implement without owner commissioning, and prune stale proposals during reviews. [COMPASS-EXPANSIONS] |
| discover scope changes | Record direction and scope changes apart from implementation discoveries and the original agreed outcome. [COMPASS-PLAN] |
| check readiness to start | Read gate conditions literally (*closed* ≠ *implemented*); proceed on unblocked work and record blockers explicitly. [COMPASS-GATES] |
| report item progress | Distinguish *planned*, *ready*, *in progress*, *blocked*, *implemented*, *awaiting closure* and *closed*. [COMPASS-STATE] |
| close a stage, campaign or roadmap | Audit each stage against its criteria and every campaign across cumulative stage outcomes via `audits.md` [COMPASS-STAGE-CLOSURE]; at roadmap end verify integrated outcomes and route remaining obligations before closing [COMPASS-COMPLETE]. |
| postpone a required obligation | Record a deferred matter with owner, what it blocks and earliest review trigger; never treat a required obligation as an optional improvement. [COMPASS-DEFERRED] |
| resume work or review open records | Surface deferred matters, active observations and the plan via the index. Move answered questions (with date and ruling) to a resolved list and prune obsolete records while keeping lasting decisions at their owners. [COMPASS-INDEX] |
