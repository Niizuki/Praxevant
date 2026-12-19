# Anvil optional high-assurance add-ons

Optional, opt-in instruction blocks for projects with stricter assurance, architectural, multi-platform, or interactive-testing requirements (CC0 1.0, like the rest of this pillar). Default Anvil instructions (`testing.md` and its references) cover general software work without requiring these blocks — cherry-pick only the sections your project needs so ordinary projects do not pay unnecessary token overhead.

**For adopting agents:** Evaluate each block below against the target repository's architecture, risk profile, and existing tooling. Adopt only the blocks that genuinely fit, omit irrelevant ones, and ask the user for input when applicability is uncertain.

## 1. Cross-implementation or independent-oracle parity

- Verify shared behavioral contracts across independent implementations or against an independent neutral oracle using shared machine-readable schemas, fixtures, or cross-process seams.
- Keep independent implementations decoupled from each other's internals and treat cross-implementation disagreements as specification or implementation evidence to resolve explicitly.

## 2. Fail-closed authority and boundary testing

- Test both accepted and refused cases at every authority, trust, capability, or validation boundary; unknown actors, capabilities, shapes, or operations must fail closed before side effects.
- Represent expected denials and validation outcomes as explicit typed values or structured error results rather than silent fallbacks or unhandled control-flow exceptions.

## 3. Static and architectural boundary gates

- Enforce warnings-as-errors and strict static/nullable analysis across production and test targets; fix warnings at the source or document narrow, justified suppressions locally.
- Where module layering or dependency direction is an architectural invariant, enforce acyclic dependency graphs and forbidden-reference boundaries with deterministic build or project-graph checks.

## 4. Bounded review and anti-whirlpool caps

- Separate normal blocking-only PR reviews (correctness, security, and executable tests) from formal specification ratification; never trigger infinite review-and-reword cycles over non-blocking style or wording remarks.
- Cap fresh-context milestone reviews (for example, at most one fresh-context review pass at major milestone completion); fix blocking findings with executable tests and fix trivial non-blocking remarks in-pass or record them as known limitations.
- Once a behavioral contract is clear, proceed to schemas, code, and executable tests rather than running prose-only closure loops. Small, fast, deterministic negative self-tests proving a project-owned custom guard or validator rejects malformed input are appropriate; avoid heavyweight meta-verifier scaffolding, committed mutation probe corpora, prose-policing regex scripts, or coverage tracers over verification scripts.

## 5. Reproducible local-gate reporting and clean-candidate receipts

- When automated CI is disabled, manual-only, or supplemented by local gates, record the exact verification gate invoked, operating system, and commit or revision alongside observed results so merge evidence remains reproducible.
- Bind local verification receipts to a clean committed candidate (preventing post-verification edit drift) and explicitly label the gate tier or scope (such as `docs-only`, `affected`, `full`, or `ui`) so narrow receipts are never misread as complete-gate sign-off.

## 6. Multi-platform and hardware-boundary evidence tracking

- Explicitly distinguish verified operating systems, runtimes, and hardware targets from unexecuted ones; never imply cross-platform verification from a single-platform run.
- Where single-platform validation accepts an incremental change, track deferred platform, native-device, or physical-environment checks in a dedicated register or source markers and clear them only with observed evidence or an explicit disposition.

## 7. Interactive, hardware-dependent, and timing-sensitive checks

- Keep desktop-taking UI tests, live device/hardware probes, and performance benchmarks outside default offline/headless runs unless explicitly commissioned.
- Notify the user — and respect explicit opt-in, pause, or stop controls where available — before taking desktop input focus or running timing-sensitive benchmarks so background activity does not corrupt measurements or disrupt user work.
