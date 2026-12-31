# Audit method

These rules belong to Compass and apply when auditing stages, campaigns, systems or architecture.

## Scope and authority

**COMPASS-AUD-SCOPE · Foundational.** Name the question, revision, owner, intervention authority, boundaries, exclusions and evidence required, choosing the smallest scope that answers the question.

- For large systems, target specific boundaries or integration seams first; before auditing a whole large system comprehensively, explain expected benefit, cost and why narrower audits fall short, and get explicit owner approval.
- Where clear boundaries do not exist, record what was reconstructed, the limits on confidence, and follow-up design recommendations under [Keystone](../keystone/README.md); verify affected code behavior through [Anvil](../anvil/README.md).

## Independence

Use Concord’s independent fresh-context falsification protocol ([CONCORD-REVIEW](../concord/README.md#foundational--delivery-closure-and-review)) for substantial, stage, campaign and adoption audits: brief a fresh reviewer with a falsifiable claim (work cold before author reasoning when reasoning carries the work), demand reproducing pins for findings, or disclose self-review limits if fresh context is unavailable.

## Constructive review

**COMPASS-AUD-CONSTRUCTIVE · Foundational within an audit.** Inspect outcomes, guarantees, verification, integration, retained legacy, knowledge and technology fit relevant to the audit question:

- Separate actual non-conformance from conforming weaknesses, improvement opportunities and strengths worth keeping.
- For design audits, record each scoped system’s goals, considered alternatives and a disposition (`retain`, `improve` or `replace`) alongside `retain`, `revise` or `supersede` for governing decisions — even when zero defects are found.
- Hunt unreliable tests in verification audits (isolated runs, order shifts, repeats; any unprovoked state change is a finding).
- Exercise stages against completion criteria, and campaigns across cumulative outcomes of **all** stages to surface duplication, conflicting decisions and emergent integration defects.
- Weigh redesign, removal or replacement against incremental repair under [Foundation’s preservation rules](../foundation/technology-selection.md#transitions-and-preservation) without assuming implementation authority.
- Sweep stale branches and workspaces where Concord’s [CONCORD-SWEEP](../concord/README.md#opinionated--housekeeping) is installed, and check specification rules against Invariant’s [classification](../invariant/README.md#review-classification) and [boundary](../invariant/README.md#review-pillar-boundaries) reviews when auditing specs.

## Temporal review

**COMPASS-AUD-PROPOSE · Advocated.** Propose periodic architectural fitness audits (including legacy that outlived its use) and re-audits after major boundary shifts, accumulated workarounds, temporary hacks or pre-production milestones.

## Counterfactual Architecture Review

**COMPASS-AUD-STRUCTURE · Advocated during substantial architectural audits; recommended during ordinary work** when simple changes repeatedly ripple across boundaries or invite workarounds:

1. State the problem, present arrangement, essential requirements, assumptions and exploration scope.
2. Test plausible structural shifts: **Transposition** (invert ownership/direction), **Subtraction** (remove a component), **Consolidation**, **Decomposition**, **Reconstruction** (design fresh from current requirements) or **Constraint reversal**.
3. Trace second-order effects and dependent adaptations without letting unfamiliarity or existing code bias the verdict.
4. Stop exploring a candidate once it violates an essential constraint, worsens trade-offs or exceeds mandate; stop the whole review when no remaining direction promises insight (no quota to try every move).
5. Preserve significant negative results and re-evaluation conditions near the owning decision so later teams see why the current structure stood.

## Compositional assurance

**Advocated for large systems.** Audit coherent components first, then interfaces, shared state and lifecycle contracts connecting them. Track local, cross-boundary and unexamined coverage separately and add integration checks for unverified system properties.

## Findings, coverage and freshness

- **COMPASS-AUD-FINDINGS · Foundational.** Persist substantial audits in discoverable documentation recording date, objective, method, revision, boundaries, exclusions, reviewer independence, evidence, recommendations and dispositions. Expose each major area’s last audit revision, open findings and changes that stale earlier coverage (dates alone never establish freshness). Disposition every defect as fixed/verified, routed to committed remediation, blocked on a named owner decision or rejected with evidence — **never kept as an idea** unless an opportunity. Fix defects in your own unfinished work, such as the stage you are closing; as a reviewer another agent briefed on its unfinished work, correct only wording, listed for it, and report the rest; otherwise fix only as the *Reviews* owner setting allows ([CONCORD-REVIEW-FIX](../concord/README.md#foundational--authority-and-communication)). Route a material defect that stays unfixed, name it in the closing report, and keep every claim it affects open.
- **COMPASS-AUD-REUSE · Opinionated.** Inspect prior audit coverage, intervening diffs, open findings and stale assumptions before starting a substantial audit so valid evidence is reused cleanly and gaps get fresh checks.
- **COMPASS-AUD-CONSOLIDATION · Opinionated.** Place audit registers under [Folio](../folio/README.md). Periodically merge duplicate findings, promote lasting decisions and negative results to owners, and prune resolved/obsolete reports while retaining active obligations and relied-upon evidence.
