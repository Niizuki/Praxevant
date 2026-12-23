# Project editor

This example accompanies the [Prism specification](../specification/README.md).

This example applies the requirements to a project editor. The outcomes and visual treatments are illustrative.

| Context | Presentation |
| --- | --- |
| Desktop | A compact, split-pane editor uses a toolbar menu for project actions and a centered confirmation dialog. |
| Touch | A single-column editor uses a bottom action area and a confirmation sheet with larger targets. Its UI library can have a different visual identity. |

Both use their own UI system's vocabulary and preserve the same task semantics. The editor makes the same decisions whether its semantic outcomes come from an in-process service or a remote adapter.

1. **Edit and reflow.** The user starts typing a date that is incomplete. The editor keeps the input as a draft and indicates the validation issue when appropriate. The incomplete value cannot become the date in a save request. When narrowing the layout or increasing text size, the user can continue editing the same draft. Focus stays with the date field or moves to its equivalent in the new layout. If that field is temporarily unavailable, focus moves to a meaningful point from which the user can resume.
2. **Confirm or dismiss.** The application requests destructive confirmation for deleting the named project and explains what will happen to unsaved changes. The UI system owns the confirmation mechanics. Dismissal preserves the draft, returns focus appropriately, and issues no delete request. Confirmation initiates the operation. If permission has been revoked, the operation refuses the request and the editor communicates the refusal without discarding the draft.
3. **Resolve uncertain completion.** A request times out after it may have taken effect. The adapter reports that completion is unknown. The editor explains the uncertainty and offers to check the outcome of that attempt. It keeps the draft pending resolution and makes no automatic duplicate request. A confirmed deletion closes the deleted project's editor and returns focus to the project list if that editor is still active. A confirmed refusal preserves the draft. While the outcome remains unknown, the editor continues to say so. If the user has since selected another project, a late result can update the original project's status while preserving the new selection and its draft.
4. **Deep links and guarded navigation.** Opening a deep link passes through the navigation adapter before reaching presentation. A valid destination opens that project section directly; an unrecognized or malformed link resolves to an explicit invalid-route outcome so presentation shows a recovery screen with meaningful focus and an action to return to the project list, without parsing raw URLs itself. When the user activates the browser or platform back button—or selects another route—while holding an unsaved draft, the navigation adapter yields to the shared unsaved-changes interaction. Choosing to stay cancels the transition, leaves the current location and draft intact, and restores focus; choosing to discard allows the adapter to commit the navigation and place focus meaningfully in the destination view.

## Review cases

| Proposed behavior | Result under this draft |
| --- | --- |
| The domain editor chooses which approved menu actions to display. | Permitted by PRISM-COMPOSITION. |
| The domain editor builds another menu from approved buttons and implements its own arrow-key traversal. | Violates PRISM-PRIMITIVES and PRISM-COMPOSITION. The UI system owns the menu's baseline behavior. |
| A generated toolbar passes arbitrary appearance rules through a named style value. | Violates PRISM-SEMANTIC-CONTRACTS and PRISM-NO-LOCAL-STYLE. Generation and a type name confer no authority to override appearance. |
| The incomplete date survives as draft text, and save accepts only a validated date. | Consistent with PRISM-SEMANTIC-CONTRACTS, PRISM-LAYOUT, and PRISM-EXPLICIT-STATE. |
| The layout restores focus to a usable field but drops the user's draft. | Violates PRISM-LAYOUT. Focus alone cannot preserve the task. |
| The adapter receives an unrecognized outcome and cannot determine completion. The editor uses the documented uncertainty path and offers the status check defined by the contract. | Consistent with PRISM-OPERATIONS and PRISM-TRANSPORT. |
| The editor treats a timeout as a definite failure and repeats the delete without contract guarantees. | Violates PRISM-OPERATIONS. |
| An approved project preview renders its own geometry but traps focus and blocks navigation back to the editor. | Violates PRISM-A11Y-USE and PRISM-EXTENSIONS. |
| An ownership check rejects a native button in a hand-written toolbar. The claim includes a generated toolbar and supplies no evidence that the checked boundary covers it. | Insufficient evidence under PRISM-ENFORCEMENT. |
| The navigation adapter parses a malformed project URL into an explicit invalid-route outcome, and presentation shows a recovery screen with a path back to the project list. | Consistent with PRISM-SEMANTIC-CONTRACTS and PRISM-NAVIGATION. |
| Presentation reads query parameters directly from the platform router to decide which project section to open. | Violates PRISM-BOUNDARIES and PRISM-NAVIGATION. Raw route formats and platform router APIs belong behind the navigation adapter. |
| Pressing the browser back button with an unsaved draft invokes the shared unsaved-changes interaction; choosing to stay keeps the draft, restores focus, and leaves the current location unchanged. | Consistent with PRISM-A11Y-USE, PRISM-INTERACTIONS, and PRISM-NAVIGATION. |
| The delete operation returns a typed “forbidden” outcome with a message the service wrote. The editor and a command-line client both show that message unchanged and enter the permission-failure state from the outcome. | Consistent with PRISM-OPERATIONS and PRISM-TRANSPORT. |
| The editor shows a specific hint only when the refusal message contains “already exists”. | Violates PRISM-TRANSPORT. The conflict needs a typed outcome. |
| A headless renderer used in tests decides from project data whether deletion is available, instead of reading the availability in presentation state. | Violates PRISM-BOUNDARIES. Presentation logic decides availability once, and every renderer uses it. |
| The claim records “focus returns to the project list after deletion” as a by-eye evaluation, because the decision is made in rendering code. | Insufficient evidence under PRISM-ENFORCEMENT and PRISM-VERIFICATION. Behavior needs automated evidence. Moving the decision into presentation logic lets a check reach it. |

Evidence for this example could show that direct and generated composition enter the same checked UI boundary, that an invalid date cannot reach the save contract, and that dismissal, refusal, uncertainty, and late completion produce the specified outcomes. Reviewers could check that the user can continue editing after reflow in each claimed context with representative content and settings. They could also record how labels, keyboard or equivalent navigation, and focus changes work through the complete task, including the confirmation and the return to the editor or project list.

## Worked conformance claim

The scope, records, and results below are hypothetical. They show how an application could document a proposed Prism claim and decide whether the evidence is sufficient.

**Claim category.** Workflow claim · Prism at Praxevant `0.2.7`

**Claimed workflow.** From the project list or an incoming deep link, open a project, edit and save its information, navigate back with or without unsaved changes, handle invalid deep links, or request deletion and return to the list. This covers draft validation, guarded back navigation, permission refusal, dismissal, uncertain completion, status recovery, and a late outcome after selecting another project.

**Declared accessibility targets.** WCAG 2.2 Level AA for the desktop web presentation; platform screen-reader and accessibility guidelines informed by WCAG2ICT for the touch presentation.

**Supported operating contexts and dependencies.**

| Profile | UI library and service adapter | Supported themes, input modes, and locales | Excluded from this scope |
| --- | --- | --- | --- |
| Desktop | Wide and narrow desktop layouts with the desktop UI library, navigation adapter, and in-process service adapter | Light, dark, and platform contrast themes; keyboard, pointer, and screen reader; English left-to-right text, text scaling, and reduced motion | Right-to-left locales and non-English localization |
| Touch | Single-column touch layout with the touch UI library, navigation adapter, and remote service adapter | Light, dark, and platform contrast themes; touch and platform screen reader; English left-to-right text, text scaling, and reduced motion | Right-to-left locales and external hardware keyboard profiles |

Representative scenarios include long project names, desktop keyboard and screen-reader operation, and touch with the platform screen reader. All controls in scope use the respective library's standard vocabulary, including the confirmation and unsaved-changes sheets.

| Record | Illustrative result |
| --- | --- |
| E1 · Library contracts and checks | Both libraries publish their semantic variants, allowed slots, states, and accessibility and interaction guarantees. Automated cases accept approved presets and reject an unsupported variant combination. Theme checks evaluate resolved color pairs against the app's contrast targets in applicable states. For example, the primary text and surface resolve to 6.8:1 with fixed light-theme tokens and 5.3:1 with calculated dark-theme tokens, both above the app's 4.5:1 target for ordinary text. This record supplies evidence for the libraries' responsibilities. |
| E2 · Integrated boundary checks | A dependency map traces direct composition and the generated toolbar through the same enforced public UI contract, and presentation through the semantic service and navigation contracts. Negative cases reject a native button, a consumer stylesheet override, a renderer outside the approved UI path, an arbitrary style passed through a named wrapper, a platform router API call in presentation, and a transport status referenced by presentation. A domain composite that supplies labels and actions to approved controls passes. The UI systems publish who owns changes to their extension boundaries. |
| E3 · Integrated workflow runs | On both profiles, the editor preserves a partial date and focus through reflow with long content and enlarged text, refuses submission until validation succeeds, and saves an accepted date. Automated scenarios exercise available controls under light, dark, and platform contrast settings and exercise reduced motion. Valid deep links land on the requested project section; malformed deep links reach the recovery view with focus on its list-return action. Activating back navigation with an unsaved draft invokes the unsaved-changes interaction; staying preserves the draft, URL, and focus, while discarding navigates and sets meaningful destination focus. Dismissal issues no delete request. Permission refusal preserves the draft. Confirmed deletion returns to the list. Unknown completion offers a status check and issues no duplicate request. A late outcome leaves the new selection and its draft intact. |
| E4 · Service and adapter checks | The operation rejects invalid data and revoked permission even when presentation offers the action. Both service adapters produce equivalent semantic outcomes for matched cases. The remote adapter covers supported contract versions and maps malformed and unsupported responses to the documented outcomes. The desktop service adapter and service ship and update as a unit. Navigation adapters on both profiles parse valid and malformed deep links into typed outcomes and serialize typed routes back to platform locations. |
| E5 · Recorded accessibility evaluation | The desktop evaluation confirms meaningful labels, keyboard navigation, validation and status announcements, and focus return through confirmation, guarded back navigation, and recovery. The touch evaluation covers selection and editing. Screen-reader evaluation of the touch confirmation, unsaved-changes back-navigation, and recovery paths is pending. |

| Requirement | Assessment against the proposed scope |
| --- | --- |
| PRISM-SEMANTIC-CONTRACTS | E1 and E2 constrain variants and generated UI. E3 and E4 show that incomplete drafts stay editable, invalid routes map to explicit outcomes, and invalid data is rejected at the service boundary. |
| PRISM-BOUNDARIES | E2 traces application dependencies through public contracts and rejects router APIs in presentation. E4 exercises the same service outcomes with both adapters. |
| PRISM-PRIMITIVES | E2 traces both composition paths and rejects an application-owned native button. |
| PRISM-VARIANTS | E1 records constrained variants and checks resolved theme values. E3 exercises the resulting controls in the supported settings. |
| PRISM-NO-LOCAL-STYLE | E2 rejects a consumer stylesheet override and a raw style passed through a named wrapper, and accepts a composite that uses approved content slots. |
| PRISM-COMPOSITION | E2 shows the domain composite supplies labels and actions while using the library's control behavior. |
| PRISM-LAYOUT | E3 preserves the task and available actions through reflow and enlarged text. |
| PRISM-A11Y-CONTRACTS | E1 supplies the primitive guarantees. E5 covers the desktop interaction. Evidence for the touch confirmation, unsaved-changes, and recovery interactions is pending. |
| PRISM-A11Y-USE | E3 covers adaptive layout and settings, and E5 covers desktop use. Evidence for touch announcements and focus return during recovery is pending. |
| PRISM-EXPLICIT-STATE | E3 exercises editable drafts, valid submission, refusal, uncertain completion, and late outcomes. |
| PRISM-INTERACTIONS | E1 supplies the confirmation and unsaved-changes contracts. E3 and E5 exercise dismissal, guarded back navigation, feedback, and recovery. The touch accessibility evaluation is pending under PRISM-A11Y-CONTRACTS and PRISM-A11Y-USE. |
| PRISM-OPERATIONS | E3 and E4 exercise typed validation, refusal, unknown completion, and status recovery. Streaming and subscription events are inapplicable because this workflow uses requests and responses. |
| PRISM-NAVIGATION | E2 checks router isolation and E4 covers deep-link parsing. |
| PRISM-TRANSPORT | E2 checks transport isolation and E4 covers service adapter behavior and remote compatibility. The independently evolving client-service condition is inapplicable to the desktop service adapter and service, which ship together. |
| PRISM-EXTENSIONS | E2 shows who governs the boundary and that direct rendering is rejected. Surface-specific approval and operation duties are inapplicable because the workflow uses standard primitives throughout. |
| PRISM-SCOPE | The declaration identifies the workflow claim category, version, complete workflow, libraries, adapters, declared accessibility targets, and explicit supported context combinations. This register records the evidence, inapplicability reasons, and pending evaluations. |
| PRISM-ENFORCEMENT | E1–E4 show repeatable checks, including negative cases, path coverage, and representative valid behavior across the two profiles. |
| PRISM-VERIFICATION | The pending touch evaluation leaves the evidence for applicable obligations incomplete. |
| PRISM-DEV-UI | Met through the editor itself, because the application already has a user interface. |

**Verdict.** Withhold the claim for this scope until the touch evaluation is complete and supports the applicable obligations. The inapplicability reasons for PRISM-OPERATIONS through PRISM-EXTENSIONS explain which obligations the workflow does not trigger. The pending touch scenario falls within the declared workflow and needs integrated evidence alongside the library and desktop records.
