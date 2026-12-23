# Worked bootstrap example

A small team starts an inventory service with a development dashboard. It asks an agent to “adopt Praxevant and build the first slice”, has delegated technology choices except anything with a paid plan, and expects a single deployment.

1. **Adopt, and change nothing else.** The agent decides the repository’s topology first: a modular monorepo, so that the application, its contracts and its libraries are tested together. It selects all eight pillars, installs every owner setting at its default, marked *inferred* with the date, and asks only the [essential questions](../specification.md#baseline-and-essential-questions): here, the feedback level. It writes `AGENTS.md`, the task files, the status file and the adoption record, and touches no code, tests or CI.
2. **Record what is not aligned yet.** The repository is new, so the alignment item is short: no frontend library yet, warnings not yet treated as errors, and no technology choice written down. The final report lists the defaults with their alternatives in plain words.
3. **Build, because the owner asked for it.** This is ordinary work under the installed rules, in a pull request of its own. The plan names the first verifiable workflow, recording an inventory adjustment and then reloading it, with throughput and retention as open assumptions. The agent compares embedded storage with a server database, chooses the embedded one for this workload and records the evidence and what would reopen the choice.
4. **One thin slice through every layer.** Screen, application service and real storage, with a typed item ID, typed failure results, typed configuration and the normal permission check. A test is seen failing before each behavior exists, and demo records come as fixtures, never as production data.
5. **Close it.** A fresh reviewer gets a claim to falsify. A boundary finding, such as one module reading another’s internals, is fixed or recorded with its owner. If the owner has not accepted a release, the production gate stays closed while work that needs only the verified adjustment contract goes on.

Where an existing pipeline conflicts with a rule, name the narrow conflict and who decides it. For example, a mandatory internal database may have a paid tier: keep the existing constraint, record the product as not approved, recommend the options, and go on with independent work.

[Adoption procedure](README.md) · [Adoption record](templates/adoption-record.md).

## Reopening the project

Suppose the owner excludes `FOLIO-LANGUAGE` for internal documents in the inventory domain. Record the decision, its scope, the revision and the consequences in the adoption record. In a later session, give a fresh agent only the checkout and a request to document an inventory recovery step. Observe whether it finds the local instruction, honors the language decision, locates the current source of the recovery guarantees and leaves the other Folio rules in force. After an update of the rules, repeat the task.
