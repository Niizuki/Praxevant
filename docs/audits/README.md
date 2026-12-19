# Audit register

| Date | Scope | Method | Disposition |
| --- | --- | --- | --- |
| 2026-12-19 | Adoption trials, minimal round, revisions `bd005e9`, `366752a` and `55ca23b` | Four sessions on `Fernhill` in a safe-mode harness, two bare and two opting out, scored with `score.py` and `compare_installed.py` and checked by hand | [Gates met except named-check coverage in both opt-out sessions, all misses in the excluded Prism; accepted for 0.2.1](adoption-trials-2026-12-19.md) |
| 2026-12-19 | Findings from updating an economy-design thesis from `85cdafa` to `bd005e9` | Each finding evaluated against the text at `bd005e9` | [Five clarified, one already covered](adopter-update-2026-12-19.md) |
| 2026-12-18 | Sixth-round adopter feedback, issues #258, #260 to #287, #290, #295, #296 and #297, from five projects and one unnamed application | Each issue evaluated against the current rules; #279 and #283 decided by the owner; script fixes pinned by self-test cases that failed first | [All 33 dispositioned](adopter-feedback-2026-12-sixth-round.md) |
| 2026-12-13 | Adoption trials, minimal round, revision a9ebd7e | Two isolated `Fernhill` sessions (`fern-9` bare + `opt-7` opt-out, `FANOUT=none`), scored via `score.py`, `compare_installed.py`, and manual precision/opt-out audits | [All gates met (`19/19` Kind C in both; opt-outs clean)](adoption-trials-2026-12-13-remix.md) |
| 2026-12-13 | Fifth-round adopter feedback, issues #235 to #243, plus pillar layout homogenization and Prism v0.2 sample check | Each issue evaluated against the current rules; rule/tooling changes pinned with self-tests and Roslyn analyzer checks | [All 9 dispositioned](adopter-feedback-2026-12-fifth-round.md) |
| 2026-12-13 | Adoption trials, small round, revision f356a82 | Three isolated sessions, one per kind; the two bare ones rerun with an owner's reply | [Gates met; AEC-OUTSIDE now covers stopping processes; harness fixed](adoption-trials-2026-12-13.md) |
| 2026-12-13 | Feedback from three adopting projects on revisions 915e2ba, a075b38 and 9a37682, issues #220 to #230 | Each issue evaluated against the current rules; #227 decided by the owner; changed in one pull request | [All 11 dispositioned](adopter-feedback-2026-12-fourth-round.md), [trials run](adoption-trials-2026-12-13.md) |
| 2026-12-12 | Feedback from four adopting projects on revisions 915e2ba, 25113c1 and a075b38, issues #194 to #198 and #202 to #218 | Each issue evaluated against the current rules, then changed in one pull request | [All 22 dispositioned](adopter-feedback-2026-12-third-round.md), [trials run](adoption-trials-2026-12-13.md) |
| 2026-12-12 | Adoption trials before release, revision 915e2ba | Eight isolated sessions: three on each seeded project and two opting out | [Gates met, AEC-OUTSIDE added](adoption-trials-2026-12-12.md) |
| 2026-12-12 | Feedback from two adopting projects on revisions 0b83d29 to f62109a, issues #47 to #150 and #160 to #162 | Split by pillar, each pillar changed in its own reviewed pull request | [All 105 dispositioned, trials run](adopter-feedback-2026-12-second-round.md), [gates met](adoption-trials-2026-12-12.md) |
| 2026-12-12 | Feedback from two adopting projects on revision 6578ad2, issues #22 to #41, #43 and #45 | Each issue read against the rules it names, then acted on | [All twenty-two dispositioned](adopter-feedback-2026-12.md), [trials run](adoption-trials-2026-12-12.md) |
| 2026-12-11 | Agents adopting Praxevant from a one-line request, revisions ab006d8, fc7f55e, b210733, 2ccb6bc, 9f45bfc, 8cf4a66 and 90ba879 | Isolated sessions on an outside project: three full; three full and eight single-pillar; three with pillar delegation and two on a small model; four with pillar checklists. Then on a seeded project with a sealed key: three full; two full and two opting out | [Findings fixed, limits noted](unprompted-adoption.md) |
| 2026-12-10 | Agents following adopted instructions, revisions 84e89fd, f3d0339 and 7e2a23f | Controlled trial on a copied sample | [Findings fixed, limits noted](trial-adoption.md) |
| 2026-12-10 | Unified Bootstrapper Proposal, base 0507e89 | Traced in both directions, with early independent findings | [Closed, limits noted](bootstrapper.md) |
| 2026-12-10 | Design Meta Pillar, base 0507e89 | Traced to the specification, with a partial fresh review | [Closed, limits noted](design-meta.md) |
| 2026-12-10 | Initial specification, imports and adoption paths | Desk review and repository checks | [Closed](initial-composition.md) |

For a new review, record the date, exact scope and exclusions, revision, evidence, coverage, independence, findings and explicit dispositions. Link related work and record what must change before the findings grow stale. Move lasting facts to their owners, leave row-by-row tracing in Git history and preserve evidence that others rely on.

## Open questions

| Question | Owner | Look again |
| --- | --- | --- |
| Should a production-readiness audit be Advocated? | [Foundation](../../modules/foundation/technology-selection.md#transitions-and-preservation) | Before the first production adoption |
| How should a tracker adapter handle identity, sync direction and conflicting edits? | [Compass](../../modules/compass/README.md#external-trackers) | When someone starts building one |
| Which candidate additions does each pillar need, such as localization in Prism or migration checks in Anvil? | [Invariant](../../modules/invariant/README.md#review-pillar-boundaries) | At that pillar’s next review |
| Is the name Praxevant legally clear? | [Decisions](../decisions/working-identity.md) | Before any public release |
