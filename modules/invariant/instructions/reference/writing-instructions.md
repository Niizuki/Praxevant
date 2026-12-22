# Writing rules and agent instructions

Tertiary · Invariant. Open this when writing or changing a rule, a specification or instructions for agents.

| When you | Do this |
| --- | --- |
| write or change a rule | Give it a purpose, scope, exceptions and a way to tell whether it is met. Look for contradictions and loopholes, alone and beside its neighbors. [INVARIANT-STRUCTURE, INVARIANT-MEANING, INVARIANT-COMPOSITION] |
| decide how binding it is | Ask what fails without it. If unsure, treat it as required. Keep its ID through renames. [INVARIANT-CLASSIFY] |
| turn rules into instructions | For each, state when it applies, what to do, exceptions and what shows it is done. Put it where it fires: a rule that can fire at any point in a task goes in the main file, and a task file’s row names the work that needs it, whenever the task reaches that work. [INVARIANT-INS-EXTRACT, INVARIANT-INS-PLACE] |
| add to the main file | Keep it to the primary rules, compiled owner settings and the task tables. Move reference material that few tasks need, such as a map of each rule to the local check that holds it, into a reference file a task row names; let secondary files own child references inside their pillar, and check whether new clauses can be compiled at adoption or shifted to a harness hook. Compare the file’s length with the template’s, and judge a split by what a typical task, delegates included, loads in all. [INVARIANT-INS-AUDIENCE] |
| write setup steps or instructions | Keep one-time setup and every-task instructions in separate files. Setup can be long, ordered and explained. Task instructions stay short and are organized by task. A record that agents read during tasks counts as task instructions, so keep it short and apart from history. [INVARIANT-INS-AUDIENCE] |
| check the instructions | Nothing required may be lost, and nothing may be invented. Resolve contradictions with the owner. [INVARIANT-INS-TRACE, INVARIANT-INS-COMPOSE] |
| edit wrapped prose | Edit by hand, or re-read each whole paragraph after a scripted edit. A search for the new text, or for the absence of the old, does not show the sentence survived. [INVARIANT-INS-TRACE] |
| claim they work | Where you can, give a fresh agent, started as a new session rather than a subagent of yours, an ordinary task and only the project, one that also reaches later work such as a commit or a merge. Record from its tool calls which files it opened. If no new session can start, or the harness refuses one, give the owner the command; meanwhile a subagent given only the task and told to read every instruction file from disk gives interim evidence, marked as such. [INVARIANT-INS-VERIFY] |
| changed instructions during a session | Before going on, re-read the changed files from disk. Tell each agent you start afterwards to read the main file from disk, because a copy loaded earlier is stale. [INVARIANT-TRANSMISSION] |
| release a change | Update the instructions, examples, records and links it affects. [INVARIANT-EVOLUTION] |
| see two owners for one topic | Compare the cost of separating them with the cost of merging. Remove duplicates. [INVARIANT-BOUNDARY] |
