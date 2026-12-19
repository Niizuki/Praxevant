# Foundation adoption steps

The [general checklist](general-checklist.md) sends you here once the files are installed. Copy these steps into the adoption record below it, and tick them the same way.

Every Foundation rule has a line in an installed file. These steps apply them once to the project as it stands.

## Fill in

- [ ] Fill in where technology choices are recorded, in Choosing technology.
- [ ] Fill in where checks run, in Choosing technology. If the owner already decided, record that decision and its date. Otherwise offer the options it lists among the [questions for the owner](README.md#questions-for-the-owner), and record the answer with the plan, visibility and budget limits for hosted CI.
- [ ] Replace the general definition of production at the top of Reliable code with the project’s own terms: what reaches users here, which development aids must stay out of it, such as named consoles, toggles or test scenes, and what separates them today. Where nothing separates them yet, record when each production check is due, such as with the first export or release build.
- [ ] Find or create one reproducible command each to set up, build, test and run, and to release once the project does. Put them in the main file.

## Where disagreements usually arise

Look hardest at error handling, paid services the project uses or targets, and how it handles settings and secrets. Where the project has no production environment yet, or loads user preferences or configuration shipped inside a client, check the installed rows against what it actually does.

## Check the project

- [ ] Fill in the Setup line of the main file’s Commands: the tools and versions the commands need, how to make them the ones on `PATH`, and the error a missing one gives. Run the commands from a clean checkout, in a new shell with nothing project-specific on `PATH`, so that a missing tool shows. Record files they change or leave behind.
- [ ] Start the application, cause one representative failure and recover from it. Try each required setting missing, empty and misspelt, and a committed placeholder. Record what happened.
- [ ] Look for catch-all handlers that report any exception as a refusal or an expected outcome, and for loaders that accept unknown keys or values outside their limits.
- [ ] Treat warnings as errors locally and in any CI wherever the tools allow it. Baseline existing warnings and block new ones. Prove it with a deliberate warning. Record suppressions without a code or a reason.
- [ ] List each product already in use that has a paid plan or a restrictive licence, and whether the owner approved it.
- [ ] Check which development shortcuts are reachable outside development, such as consoles, API explorers, open cross-origin access and seeded logins. If nothing ships yet, record when each will be checked.
- [ ] Read every migration and script that changes stored data. Record those that remove or rewrite data without a backup, a check of what is affected or a way back, and any second authority for the schema.
- [ ] Record temporary solutions without an owner or exit condition, and inherited files that no longer serve the project.
- [ ] In a new application, record whether a thin working slice runs through every layer. In an established one, leave the thin-slice paragraph out of Choosing technology and list it as waiting until a new application starts.
