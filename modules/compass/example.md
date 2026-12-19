# A dependency-aware plan

**Campaign C1 · Search modernization.** A verified query contract, index implementation and supported public search flow.

| Display order | Stable ID | Work | Prerequisite | Evidence |
| --- | --- | --- | --- | --- |
| 1 | QUERY | Stage · Query contract | Campaign authorized | Query validation and adapter contract tests |
| 2 | INDEX | Stage · Index persistence | QUERY contract verified | Restart and concurrent update evidence |
| 3 | UI | Independent feature · Search presentation | QUERY contract verified | Typed UI states and acceptance walkthrough |
| 4 | DELIVERY | Stage · Release acceptance | INDEX audited, UI verified, owner acceptance | End-to-end search and deployment check |

The campaign runs from QUERY through INDEX to DELIVERY. UI is a separate roadmap feature. INDEX and UI can proceed in parallel. QUERY may await a documentation decision while its verified contract is usable. DELIVERY waits for its own audit and acceptance gates. A phase in INDEX can split into backfill verification and runtime recovery. A one-off documentation correction can stand as a task outside the roadmap.

## Tracker comment

INDEX has an item on a board with To do, In progress, Testing and Done. When its closing audit starts, the item moves to Testing. When the audit passes, it moves to Done with this comment:

> **Done:** The search index now survives a restart. Updates made while it is loading are queued and applied.
>
> **To test:**
> 1. Start the app with `demo` data and add a product named “Blue kettle”.
> 2. Restart the app and search for “kettle” within five seconds.
> 3. Expect “Blue kettle” in the results. Before this change the list was empty.

## Open-record examples

- **Observation O1.** A shared ranking rule lives in two adapters. Evidence is the two call paths. Delay extraction until the query contract audit establishes ownership. Assess when next touching ranking. Remove the record once its disposition is complete.
- **Deferred Matter D1.** Owner approval of search release rollback remains pending. Escalate at the next release review. DELIVERY remains blocked, while INDEX and UI may proceed. Link the approval to the audit when it is recorded.
