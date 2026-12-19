# Prism adoption steps

The [general checklist](general-checklist.md) sends you here once the files are installed. Copy these steps into the adoption record below it, and tick them the same way.

## Fill in

- [ ] Fill in where the UI system lives and what it is written in, at the top of User interface.
- [ ] If the project has no user interface, choose one representative workflow for a development frontend and the service or application boundary it will call, the one existing consumers use. Propose the frontend to the owner and record it as unmet until it exists.
- [ ] Find the visual direction. Reuse the project’s established style when it has one. Otherwise ask, among the [questions for the owner](README.md#questions-for-the-owner), one short question about the look they want. An answer such as “industrial”, “quiet and editorial” or “inspired by X” is enough. Working without the owner, choose a direction that fits the project and record it as an assumption. Turn the direction into an original set of shared tokens and components. It never relaxes the accessibility and interaction requirements.

## Where disagreements usually arise

Look hardest at the UI language and framework, existing styling conventions and how screens get their data.

## Check the project

- [ ] Trace one complete workflow, such as the main editing screen, as [Workflow trace](README.md#workflow-trace) describes. Cover its entry point, success, failure and recovery, and where service results become what the user sees.
- [ ] On that workflow, check that choices have typed names rather than raw strings, that screens set no colors, sizes or styles of their own, and that loading, empty and failure look different.
- [ ] On that workflow, check that the keyboard reaches every control, that icon buttons have names, and where focus goes after something is deleted or a refresh rebuilds the list it was in. Check any UI plan or design document for the same: one that never mentions keyboard, focus, labels or contrast is a finding. If the UI cannot run during adoption, for example because its runtime is missing, read keyboard and focus handling from the code instead. Mark this step unexercised, “read from code, not run”, with the reason and what the reading found. A violation the reading shows makes the requirement unmet. Otherwise its status stays unknown until someone runs the UI.
- [ ] Before proposing a check that no screen sets its own styles, prefer types that make it impossible. A check that reads source meets many language forms, such as `?.`, casts, method returns, markup in strings, `nameof` and format strings. Build it on the compiler’s semantic model and list the forms it covers.
- [ ] In the adoption record, give each Prism requirement a status for that workflow, naming the screen or component it concerns.
- [ ] State the scope of any conformance claim. [PRISM-SCOPE]
