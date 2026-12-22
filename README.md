# Praxevant

![Confluence](identity/confluence.svg)

**Principles into practice.**

Praxevant attempts a **unified, composable Agent OS for software development** — a stack-agnostic, Markdown-native system organized into two explicit sets ([specification](specification.md#two-sets)): an **Agent OS Kernel** for how agents work and **Engineering Pillars** for what software systems and knowledge artifacts satisfy. Adopt **full Praxevant**, the **Agent OS Kernel** alone (for any kind of repository), or individual **Engineering Pillars** independently.

Point an agent at Praxevant and the target repository. During setup, the agent compiles the selected rules into the project's own `AGENTS.md` and task-scoped guidance files so later sessions operate without Praxevant or chat history. [Start adoption](adoption/README.md) · [Composition specification](specification.md)

### Agent OS Kernel

How agents share authority with the owner, execute complete tasks, scale planning across stages, and keep their instructions truthful — usable across software, prose, operations, or research repositories.

| Pillar | Architecture | Owns |
| --- | --- | --- |
| [Concord](modules/concord/README.md) | Adaptive Engineering Collaboration | Authority, autonomy, Git delivery, delegation, task closure and fresh reviews |
| [Compass](modules/compass/README.md) | Structured Development Planning | Multi-stage planning, dependency gates, trackers and architectural audits |
| [Invariant](modules/invariant/README.md) | Specification Integrity Architecture | Specification quality, instruction engineering and empirical loading checks |

### Engineering Pillars

Independently adoptable technical architecture, documentation, and verification standards for engineered systems.

| Pillar | Architecture | Owns |
| --- | --- | --- |
| [Anvil](modules/anvil/README.md) | Verified Construction Architecture | Verification, evidence and test effectiveness |
| [Prism](modules/prism/README.md) | Type-Safe UI Architecture | Typed UI, presentation and service boundaries |
| [Keystone](modules/keystone/README.md) | Micro-Engine Architecture | Capability boundaries, packaging, strong types and agent-facing tool contracts |
| [Folio](modules/folio/README.md) | Engineering Knowledge Architecture | Knowledge organization, repository proximity and checked documentation |
| [Foundation](modules/foundation/README.md) | Engineering Infrastructure | Operability, security, configuration, migrations and technology lifecycle |

This is the pre-stable **0.2.2** specification release. [Licence](#licence) · [Source provenance](docs/upstream.md) · [Decision record](docs/decisions/README.md) · [Self-adoption record](docs/adoption.md) · [Audit coverage](docs/audits/README.md) · [Releasing](docs/releasing.md) · [Visual identity](identity/README.md).

## Licence

All of Praxevant, every pillar included, is offered under [CC0 1.0 Universal](LICENSE-CC0) or the [MIT License](LICENSE-MIT), at your choice. Attribution is never required under CC0, but it is appreciated: a link to [Praxevant](https://github.com/Niizuki/Praxevant) where you use it, or a line such as “Built with Praxevant”. Releases up to 0.2.1 were offered under CC0 1.0 alone. The fixture projects under `trials/fixtures` are fictional, and their licence files are part of the fiction.
