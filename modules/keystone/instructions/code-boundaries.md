# Code boundaries

Secondary · Keystone. Open this when you cross a module boundary: adding a module, moving code between modules, calling code another module owns, adding or wrapping a library, changing a dependency version, releasing a package, or introducing a new kind of ID, amount or state; and when code depends on the structure of a file, template or query.

An engine is a module that owns one capability. Here an engine is a `<project, package or domain folder>`. The engines and their owners are listed in `<path or list>`.

| When you | Do this |
| --- | --- |
| add or change an engine | Before adding to its public contract, write the contract, as `reference/contracts.md` says. Then add the smallest surface that meets it. Give the engine one responsibility, clear inputs and outputs, a findable contract, an owner and its own tests. Run it in-process unless there is a real reason to deploy it separately. [KEYSTONE-ENGINE] |
| call another engine | Use its public contract. Reaching its internals includes internal-visibility grants and reflection. If you need its internals, or see a cycle, move the shared part out or rethink who owns it. [KEYSTONE-PUBLIC-CONTRACT] |
| add shared code | Share it only when it is genuinely common. Give it a contract and tests. [KEYSTONE-DEPENDENCY] |
| need a capability | Prefer an established library, after checking maintenance, license, security, compatibility and cost. Passing these checks does not decide whether to add it: the project’s rule on who chooses technology does. Wrap a library only to express policy, translate its failures, manage its lifecycle or share one integration. A one-for-one copy of its API is a second contract to keep in step. [KEYSTONE-BUILD-OR-ADOPT] |
| let callers configure an engine | Validate its options inside it, with safe defaults, and refuse a missing one that has none. The application decides where values come from. [KEYSTONE-CONFIG] |
| pass IDs, amounts or states | Give them their own types where a mix-up would matter. Model a state so that an invalid combination cannot be written, not as separate flags. Keep bare primitives at parsing, serialization and external systems. Anywhere else, say why, as for a genuinely polymorphic or throwaway handle. Migrate one whole kind of ID at a time, through every layer, never in one layer only. Keep transport types out of domain code. [KEYSTONE-TYPES] |

Also open:
- `reference/contracts.md` when writing or changing a contract.
- `reference/packaging.md` when adding or changing a dependency version, creating/splitting/releasing a package, or building against local source.
- `reference/files-and-queries.md` when code depends on the structure of a file, template or database query.
- `reference/agent-tools.md` when exposing application capabilities or operations to external agents.

**Before you finish,** run the engine’s tests, its failure cases and one test from a consumer. Public results and errors must be unchanged, or changed on purpose. [KEYSTONE-VERIFY]
