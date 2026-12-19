# Anvil adoption steps

The [general checklist](general-checklist.md) sends you here once the files are installed. Copy these steps into the adoption record below it, and tick them the same way.

## Fill in

- [ ] Record the Anvil version and the `software-engineering` profile, which these files translate. [ANVIL-VERSION]
- [ ] Put the project’s real build and test commands in its main file. Note tests that take over the screen, need hardware, a browser or the network, or depend on timing. [ANVIL-PROJECT-MECHANISMS]

- [ ] Where Checking claims is installed, replace its example kinds of prose, in its opening line and in its row of the main file, with the kinds this project has, such as stage records, decisions or design references. Keep the closing “or other prose that code, tests or readers are built from”. Use the same words in both places.

## Where disagreements usually arise

Look hardest at what the project counts as a test, whether tests come first, how it treats slow or unreliable tests, and whether a review may fix what it finds. `testing.md` lets only the owner allow that, so record the project rule that does, or the conflict.

## Check the project

- [ ] Run the whole test suite. Record test projects that contain no tests, and runs that change or leave behind files in the working tree.
- [ ] From the whole run's detailed results, such as a TRX or JUnit XML file, list every test that was skipped or ended without a verdict, such as inconclusive. Summaries can leave these out of every count. Record each with its cause. For a test that skips itself where its environment is missing, name the run that provides that environment and confirm that the test executes there.
- [ ] Run each test file or class alone, whichever unit the runner can isolate, and the suite in another order where the tools allow it. Record each test whose result changes. If the runner cannot change the order, record the order check as unexercised with the reason. Running each unit alone still finds tests that depend on what ran before them.
- [ ] Keep the rule IDs, and never describe instructions as enforcement. [ANVIL-INSTRUCTIONS, ANVIL-NO-ENFORCEMENT]
- [ ] To assess a finished task, classify each requirement as met, excepted, inapplicable, unmet or unknown. [ANVIL-CLASSIFY]
- [ ] Consider the [optional add-ons](optional-addons.md).
