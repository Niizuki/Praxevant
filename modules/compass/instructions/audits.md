# Architectural and stage audits

Secondary · Compass. Open this for an audit of a stage, campaign, whole system or architecture, or when checking repository conformance. (Pair with `closing-work.md` for the verification table and fresh falsification brief when Concord is installed; otherwise brief a fresh reviewer with a claim to falsify and require reproducing pins.)

- **Scope and authority.** Name the question, revision, owner, boundaries, exclusions and intervention authority, taking the smallest coherent scope. Get owner approval before auditing a whole large system comprehensively. [COMPASS-AUD-SCOPE]
- **Branches and workspaces.** Where `version-control.md` is installed, sweep stale branches and workspaces as part of system or multi-stage audits. [COMPASS-AUDIT]
- **Prior coverage.** Review earlier audit reports, intervening changes and open findings before starting so valid evidence is reused and stale coverage re-checked. [COMPASS-AUD-REUSE]
- **Constructive findings.** Separate breaches, weaknesses, opportunities and strengths. For design audits, give each scoped system its goals, alternatives and `retain / improve / replace`, and give governing decisions `retain / revise / supersede`, even with zero defects. In verification audits, run unreliable tests alone, reordered and repeated. [COMPASS-AUD-CONSTRUCTIVE]
- **Record and dispositions.** Save the audit report in `<path>` (even on a clean pass) with date, revision, reviewer independence, coverage limits and evidence, tracking last audit revisions and freshness triggers per area. Disposition every defect as fixed/verified, routed to committed remediation, blocked on a named owner decision or rejected with evidence — never as an idea — and fix material defects before closure. [COMPASS-AUD-FINDINGS]
- **Register hygiene.** Keep the audit index concise; move lasting decisions and negative counterfactual results near their owners and prune resolved reports. [COMPASS-AUD-CONSOLIDATION]
