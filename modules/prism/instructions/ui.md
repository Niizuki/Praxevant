# User interface

Secondary · Prism. Open this when building or changing a screen or component.

The UI system is in `<path>`, written in `<language>`.

Screens are built from the project’s frontend library of shared tokens and components. If the project has no user interface of its own, these rules apply to its development frontends over its command-line and service entry points. Each calls the same service or application boundary as the project’s other consumers, never its own copy of the logic, and stays out of production builds. [PRISM-DEV-UI]

| When you | Do this |
| --- | --- |
| build a screen | Choose, arrange and nest components from the UI system. Never set colors, sizes or styles in the screen itself. [PRISM-PRIMITIVES, PRISM-NO-LOCAL-STYLE, PRISM-COMPOSITION, PRISM-LAYOUT] |
| need something new | Use an existing variant if one fits. Otherwise add it to the UI system, not to the screen. There, take color, spacing, type and motion from tokens, and expose only the variants it supports. [PRISM-VARIANTS, PRISM-EXTENSIONS] |
| need custom drawing or geometry, such as a canvas, a chart or a node editor | Contain it in one component with typed inputs and outputs. Record its owner, its purpose and why ordinary components do not suffice, and make its essential tasks work by keyboard and with a screen reader. [PRISM-EXTENSIONS, PRISM-A11Y-USE] |
| offer a choice in code | Give it a typed, meaningful name that rules out invalid combinations. [PRISM-SEMANTIC-CONTRACTS] |
| handle what the user sees | Model each state explicitly: loading, refreshing, empty, unavailable, in progress and blocked. Decide what late results do; a superseded one never replaces a newer one. [PRISM-EXPLICIT-STATE] |
| refresh or rebuild a view | Keep keyboard focus where it was when a refresh rebuilds controls, for example on selection, hover or typing. If the change removes the focused control, move focus to a meaningful place from which the user can continue. Keep drafts, selection and pending work through layout changes. [PRISM-LAYOUT, PRISM-A11Y-USE] |
| repeat an interaction | Reuse one pattern for confirming, validating, notifying and recovering. [PRISM-INTERACTIONS] |
| call a service | Expect typed results, including failures. Check outside data at the edge, and never infer meaning from status codes or message text. A message the service writes may be shown unchanged, but never branched on. [PRISM-OPERATIONS, PRISM-TRANSPORT] |
| call an operation that may have succeeded without confirming, such as after a timeout | Show the outcome as unknown, not as failed. Offer a retry only where the service makes repeating it safe. [PRISM-OPERATIONS] |
| open a screen from a URL, a route or a launch parameter | Parse it once, in an adapter, into a typed destination or an explicit invalid one. Screens and presentation logic never read raw routes or call the router. [PRISM-NAVIGATION] |
| meet code that matches message text | Never add such a match. Replace it with a typed reason when you can. If the service has no typed reason yet and adding one needs a design decision, pin the match with a test that names both strings, so that a change of wording fails the test, and record the missing typed reason in the alignment item in the status file. [PRISM-OPERATIONS, PRISM-TRANSPORT] |
| connect the layers | Keep the UI system unaware of workflows, and services unaware of the UI. Decide each visible fact once in presentation logic. Every renderer, a test renderer included, uses that decision and never makes it again. [PRISM-BOUNDARIES] |
| test a screen | Test behavior automatically. If rendering code makes a decision that a test cannot reach, first move it into presentation logic. Leave to the eye only what needs judgment, such as legibility, proportion, motion and visual direction. [PRISM-ENFORCEMENT, PRISM-VERIFICATION] |
| finish | Check that the keyboard reaches and operates every control, focus is visible and lands somewhere meaningful after each change, controls have labels and roles, images have text alternatives, reading order makes sense, status and validation changes are announced to assistive technology, contrast is sufficient, nothing relies on color alone, and text scaling and reduced motion work. Run the automated boundary checks. Build them on types, the compiler’s semantic model or its compiled output, not on patterns over source text, even for a single screen: code embedded in markup hides one from the other. [PRISM-A11Y-CONTRACTS, PRISM-A11Y-USE, PRISM-ENFORCEMENT, PRISM-VERIFICATION] |
