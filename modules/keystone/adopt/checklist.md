# Keystone adoption steps

The [general checklist](general-checklist.md) sends you here once files are installed. Copy these steps below it in the adoption record and tick each with evidence.

## Fill in

- [ ] Decide whether an engine here is a project, package, or domain folder, and list the engines and their owners in Code boundaries. Use that granularity for every check below.
- [ ] Fill in how contracts are named and versioned from what the project does now, and leave a stricter form it already has in force. Introduce no scheme: where it has none, write “the module’s name, without versions”.
- [ ] If the project publishes no package, omit Packaging and versions’ clauses on published dependency ranges, abstraction packages, and pre-`1.0` releases, recording them as waiting until the first published package.

## Where disagreements usually arise

Compare identifier typing, library-addition authority, attitudes toward new abstractions, and domain- vs layer-based layout against local conventions.

## Check the project

- [ ] Verify each engine has tests of its own, recording any exercised only through downstream consumers.
- [ ] List dependency cycles between engines and every bypass of public contracts (including internal-visibility grants or reflection), which project-reference checks alone miss; record each as open work or a justified exception.
- [ ] Find every file setting dependency versions (including SDK, tool, package-manager manifests, and roll-forward settings); record where versions are split, and centralized management with justified exceptions, in the alignment item.
- [ ] List in the final report, as an option, [agent-facing capability contracts](../README.md#advocated--development-attachment-and-agent-facing-tools) where the application already exposes operations (CLI, scripts, APIs) useful to external agents.
