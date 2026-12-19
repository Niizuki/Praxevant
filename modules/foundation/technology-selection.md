# Technology selection and lifecycle

## Verified selection

**FOUNDATION-SELECT · Foundational.** For a new stack or significant introduction, first establish the capability needed, workload, constraints, failure costs, operator skills and resources. Then compare credible alternatives, including keeping the existing stack. Evaluate how the choices work together. Verify material claims against authoritative documentation or a representative proof through the intended integration. Mark each relevant capability as verified, partial, missing or unverified. Resolve material gaps or document compensation, residual risk and the authorized decision before commitment.

Start with lightweight, mature options. Justify greater CPU, memory, storage, accelerator, network, energy and operational demands against the whole system and the owner's capacity. A heavier component may reduce total cost by replacing several services. Assess multi-year maintenance, security response, governance, adoption, tooling and exit options. When candidates fit comparably, prefer a healthy stable or sustainably growing ecosystem to one in sustained decline. Cite dated evidence and explain any countervailing deployment or support constraint. A short popularity spike establishes little about future support. When an external or GUI tool is needed repeatedly by CI or agents for generation, checking or capture, evaluate headless or non-interactive execution (native CLI or background mode first, and an isolated virtual display or offscreen renderer where pixels are needed), verify it with a small end-to-end trial, and record which checks still require an interactive desktop, specific renderer or real hardware.

**FOUNDATION-VERSION · Foundational.** For a new integration prefer the latest stable, supported release compatible with the stack. Check relevant regressions, security, vendor support and operational constraints. An older supported release or LTS line can be the better choice. Justify use of a preview or unsupported version explicitly. Record actual project releases in manifests or lockfiles. A baseline change or newer release alone does not require replacing or upgrading a working integration.

**FOUNDATION-RECORD · Foundational.** Keep a discoverable repository inventory of material technologies, responsibility and status (active, preselected with introduction trigger, transitional, or retired as relevant). While making a consequential or difficult-to-reverse decision, record coverage across the stack, evidence, limitations, alternatives, assumptions, compensation, authority and reconsideration triggers. Link that decision from the inventory. A short entry suffices for routine components. During implementation or audit, revisit decisions whose workload, maintenance, integration cost or assumptions materially changed. Propose a migration under the applicable authority. See the [decision record](templates/technology-decision.md) and [Folio](../folio/README.md).

**FOUNDATION-CONVENTIONAL · Opinionated.** Prefer mature, conventional technology when it meets the project's requirements. A specialized alternative can justify its cost through a capability, operating constraint or sustained advantage that the conventional choice lacks.

## Commercial eligibility and consultation

**FOUNDATION-PREMIUM · Foundational.** Determine the licensing and pricing of the exact distribution, product or service being selected. Any paid tier makes it premium, including use of its free tier, trial or open-core distribution. Evaluate viable non-premium alternatives first. Even under delegation, obtain explicit informed user authorization before adopting a premium dependency or service. Explain its necessity, alternatives, cost now and at expected scale, tier limits, lock-in and exit costs. This also applies when no viable non-premium option exists. Independent, nonessential paid consulting, support or hosting leaves the underlying free technology eligible. Purchasing or adopting that paid service requires its own authorization.

**FOUNDATION-OPEN · Opinionated.** Prefer open source among suitable alternatives. Verify the license. A free proprietary product can qualify when justified.

**FOUNDATION-PRICE · Opinionated.** Among suitable premium choices within an explicit authorization, prefer transparent pricing to freemium. Check feature gates, portability and expected lifetime costs before recommending a freemium service.

**FOUNDATION-CONSULT · Foundational.** Confirm who decides each material choice before commitment using Concord’s [consultation mode](../concord/README.md#technology-consultation), persisting informed overrides and disclosure of any remaining conformance gaps, and reopening choices only on new evidence.

## Timing and scaffolding

**FOUNDATION-TIMING · Foundational.** Distinguish immediate, anticipated and speculative needs. Integrate immediate requirements under the applicable authority. For a foreseeable need, evaluate likelihood, cost now and later, avoidable transitional work and premature constraints. Leave speculative capabilities unselected until evidence changes.

**FOUNDATION-ANTICIPATE · Opinionated.** Preselect for credible anticipated requirements. Integrate early only where the owner has delegated that technology choice under FOUNDATION-CONSULT and the benefit is proportionate. Autonomous delivery alone does not delegate it. Otherwise, including in guided or collaborative work, propose early integration for approval. When early integration would be complex, record the candidate, introduction trigger and why deferral is preferable. Preselection creates no installation or service commitment. Reconfirm suitability at the trigger.

**FOUNDATION-SLICE · Opinionated.** Where presentation, application logic and persistence are foreseeable, establish a small functioning vertical slice early. Exercise one real interaction (CLI, API or UI) through the composed application to the selected store and verify the outcome through normal startup, configuration and diagnostics. The boundaries are logical and may share one process. A stateless utility or firmware component can have a different natural shape.

## Transitions and preservation

**FOUNDATION-TEMP · Foundational.** Before introducing a temporary dependency compare the intended durable solution now. Record the temporary implementation's purpose, owner, isolation boundary, retention policy, replacement and observable exit trigger. Keep consumers away from temporary formats. At review, prepare a transition for an approaching trigger, track reached triggers as outstanding work, remove unused solutions within authority, or formally reassess a proven solution before making it permanent.

**FOUNDATION-PRESERVE · Foundational.** Establish preservation obligations per meaningful subsystem, consumer or dataset. During exploration, treat internal implementations, schemas, tests of superseded requirements and reproducible development data as replaceable within scope. Distinguish disposable artifacts, historical material worth archiving, and protected data or contracts. Valuable data, external consumers and explicit commitments can need protection before launch. Investigate uncertain obligations before destructive action. At production introduction establish supported contracts, data policies and migration procedures. Internal details remain replaceable wherever commitments allow it. Verify the new behavior and unaffected requirements through [Anvil](../anvil/specification/execution.md).

**FOUNDATION-MIGRATE · Foundational.** Every change to stored data or its schema states what happens to the existing data. Before a migration removes or rewrites data that may be valuable, confirm where it goes or keep a backup or export, measure how much data is affected, and provide a way back. A migration that cannot be reversed needs the owner's approval and a record. Keep one authority for the schema, run each migration once and in order, and test it on representative data before production. For example, raise a stored format’s version deliberately, refuse an unsupported version with a stated reason rather than approximating it, and test that state survives a round trip through its stored form, such as a run split by save and restore matching a continuous one.

**FOUNDATION-ARCHIVE · Opinionated.** Prefer an archive for historical value when there is no active compatibility promise. Source history may suffice for code. Protect valuable data with an appropriate export or snapshot.

**FOUNDATION-CULL · Opinionated.** Actively remove unnecessary pre-production compatibility in authorized work, including expired adapters, migrations for disposable data, obsolete configuration and checks for superseded requirements. Verify still-valid behavior. Record wider opportunities and their cost for the owner.

**FOUNDATION-RETIRE · Foundational.** In implementation and audits disclose significant retained or newly introduced legacy, its consumers, justification, burden and retirement conditions. Investigate unknown justifications. Eliminate expired accommodations within authority or route removal with a reason for deferral. Plan significant production retirement as an architectural decision with a sequenced [roadmap](../compass/README.md), consumer communication, migration, verification, rollback and eventual removal. Deprecation alone leaves the retirement open. Consider a readiness audit before taking on production obligations. Include legacy in the [scoped audit cycle](../compass/audits.md).

## Judgment calls

| Situation | Evidence to seek |
| --- | --- |
| A small local application needs a store and PostgreSQL is a common default. | Compare embedded and server operation against write concurrency, topology, backup and owner capacity. Trace one real write and read through the selected slice. |
| Analytics is foreseeable, but introducing the service now is costly. | Separate preselection from installation. Record a trigger, costs and authority. If a candidate's free plan has paid tiers, obtain informed authorization before integrating it, even in autonomous work. |
| Replacing a prototype uncovers a real customer's data and an obsolete reader. | Protect the customer's data. Check actual dependencies on the reader. Remove unneeded accommodation within scope, archive material of historical value and roadmap any significant production retirement. |
