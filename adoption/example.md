# Worked bootstrap example

A small team requests a new inventory service with a development dashboard. It delegates technology selection within a no-premium boundary and expects a single initial deployment.

1. Choose a modular monorepo so the app, UI contracts and internal libraries can be tested together. Record who owns shared contracts and what would justify a release or repository boundary.
2. Select all eight pillars scoped to the project. Apply Prism to the developer dashboard, including its initial log view. Define the first verifiable workflow as recording and then reloading an inventory adjustment. Record unresolved throughput and retention assumptions.
3. Evaluate startup-level local relational storage against a server database. Choose SQLite if the workload and operating model suit it. Record the evidence and thresholds for reconsideration. Preselect a server database if a multi-instance deployment is likely and an initial connection would be premature. Do not treat demo records as production data.
4. Implement a thin UI, application service and real persistence slice. Use a typed inventory item ID, stable expected failure results, typed environment-aware configuration and a normal authorization path. Prove successful persistence and expected failure behavior with Anvil. Keep sequence and ownership explicit in the plan.
5. Audit the completed slice with representative evidence and a fresh reviewer where available. If an engine needs to inspect another engine’s implementation, log the boundary finding. If release owner acceptance is outstanding, leave the production gate closed. Work that requires only the verified adjustment contract can proceed.

In a target whose current pipeline conflicts with an adopted rule, identify the narrow conflict and who owns the decision. For example, a mandatory internal database offering might carry a paid tier. Preserve the existing constraint, recommend the viable options, ask for the premium decision and record the actual conformance consequence. Continue independent authorized work when possible.

[Adoption procedure](README.md) · [Adoption record](templates/adoption-record.md).

## Reopening the project

Suppose the owner excludes local preference `FOLIO-LANGUAGE` for internal documentation in the inventory domain. Record the decision, scope, revision and consequences in the target profile. In a later session, give a fresh agent only the target checkout and a request to document an inventory recovery step. Observe whether it finds the local instruction, honors the language decision, locates the current source of recovery guarantees and leaves unrelated Folio obligations in force. After a terminology update, repeat the task against the migrated profile.
