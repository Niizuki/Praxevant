# Anvil optional high-assurance add-ons

Opt-in instruction blocks for projects with stricter assurance, multi-platform or interactive-testing needs. The installed Anvil files cover general software work without them. Each block has an ID, so a project can choose one alone, and holds only what no other rule asks for.

**For adopting agents:** Do not ask about these. Leave each out unless the project already needs it, such as a second implementation of the same contract, and list the ones left out in the final report as options. Copy a chosen block into the installed `testing.md` with its ID.

- **Parity across implementations.** Verify behavior shared by independent implementations, or against an independent oracle, through shared machine-readable schemas, fixtures or cross-process checks. Keep the implementations unaware of each other’s internals, and treat a disagreement as evidence to resolve in the specification or the code. [ANVIL-ADDON-PARITY]
- **Receipts for local checks.** Where CI is off, manual or supplemented by local checks, record the exact check run, its tier or scope, such as `docs-only`, `affected` or `full`, the operating system and the clean commit it ran on, so that a narrow or outdated run is never read as a full one. [ANVIL-ADDON-RECEIPTS]
- **Register of platforms not yet checked.** Where a change is accepted after checks on one platform, keep the platform, device or physical checks still owed in one register, and clear each only with observed evidence or a recorded disposition. [ANVIL-ADDON-PLATFORMS]
- **Checks that take over the desktop or need hardware.** Keep tests that take input focus, live device probes and performance benchmarks out of default headless runs unless commissioned. Tell the user before one starts, and respect their pause or stop. [ANVIL-ADDON-INTERACTIVE]

Earlier blocks on authority boundaries, static gates and review limits repeated FOUNDATION-REFUSE, FOUNDATION-WARNINGS, KEYSTONE-PUBLIC-CONTRACT and CONCORD-ROUNDS, and were removed: those rules apply.
