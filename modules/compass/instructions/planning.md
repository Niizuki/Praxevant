# Planning

Secondary · Compass. Open this when planning multi-step work, roadmaps, campaigns or stages, checking dependency gates, closing a roadmap/stage, or managing deferred matters and open-record indexes.

The plan lives in `<path>`, and the open-records index lives in `<path>`. If the work has an issue or an item in Jira or another tracker, also open `reference/tracker.md`. When closing a stage or campaign, also open `audits.md`.

| When you | Do this |
| --- | --- |
| take on or decompose work | Treat ordinary work as a feature or task, with outcome, scope and acceptance criteria. Add phases (sized for one agent run ending in committed work) only if helpful, each a working slice through every layer it needs rather than one layer, or stages/campaigns/roadmaps only when real dependency chains warrant them, closing a chain with an integration stage — stages never nest. [COMPASS-UNITS, COMPASS-DECOMPOSE] |
| maintain a roadmap | Keep at most one active finite roadmap; start a successor only for a new coordinated outcome. Stand-alone tasks and audits need no roadmap. [COMPASS-ROADMAP] |
| plan parallel or sequenced pieces | Give each item a stable ID named for what it is, never its number in the order: parallel branches take the same next number, and insertions shift it. Keep existing IDs. Keep display order apart from real prerequisites. State each prerequisite as a gate, such as contract verified, integrated, audited or accepted by the owner. [COMPASS-IDENTITY, COMPASS-GATES] |
| plan substantial work or finish a feature or stage | Follow the `Planning expansions` setting in the main file’s owner section (`strict`: commissioned scope only; `natural`: look for 1 natural expansion when planning substantial work; `exploratory`: look for 2 and 1 clearly labeled speculative bet when planning, and 1+ at feature or stage completion where real evidence shows a concrete seam). Skip with a one-line reason if the work is self-contained; never invent filler. Put proposals under **Proposed expansions (uncommissioned)** with rationale and rough cost/risk, never inside active stages or deferred obligations. Implement none the owner has not commissioned, and prune stale ones during reviews. [COMPASS-EXPANSIONS] |
| discover scope changes | Record direction and scope changes apart from implementation discoveries and the original agreed outcome. [COMPASS-PLAN] |
| check readiness to start | Read gate conditions literally (*closed* ≠ *implemented*); proceed on unblocked work and record blockers explicitly. [COMPASS-GATES] |
| report item progress | Distinguish *planned*, *ready*, *in progress*, *blocked*, *implemented*, *awaiting closure* and *closed*. [COMPASS-STATE] |
| close a stage, campaign or roadmap | Audit each stage against its criteria and every campaign across cumulative stage outcomes via `audits.md` [COMPASS-STAGE-CLOSURE]; at roadmap end verify integrated outcomes and route remaining obligations before closing [COMPASS-COMPLETE]. |
| postpone a required obligation | Record a deferred matter with owner, what it blocks and earliest review trigger; never treat a required obligation as an optional improvement. [COMPASS-DEFERRED] |
| resume work or review open records | Surface deferred matters, active observations and the plan via the index. Move answered questions (with date and ruling) to a resolved list and prune obsolete records while keeping lasting decisions at their owners. [COMPASS-INDEX] |
