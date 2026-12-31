# Writing rules and agent instructions

Tertiary · Invariant. Open this when writing or changing a rule, a specification or instructions for agents.

| When you | Do this |
| --- | --- |
| write or change a rule | What a rule requires changes only as the *Rules* line of the main file’s owner section says. Give it a name of its own, one obligation to a name, and a purpose, scope, exceptions and a way to tell whether it is met. Look for contradictions and loopholes, alone and beside its neighbors. [INVARIANT-IDENTITY, INVARIANT-STRUCTURE, INVARIANT-MEANING, INVARIANT-COMPOSITION] |
| decide how binding it is | Ask what fails without it. If unsure, treat it as required. Keep its ID through renames. [INVARIANT-CLASSIFY, INVARIANT-IDENTITY] |
| turn rules into instructions | For each, state when it applies, what to do, exceptions and what shows it is done. Put it where it fires: a rule that can fire at any point in a task goes in the main file, and a task file’s row names the work that needs it, whenever the task reaches that work. [INVARIANT-INS-EXTRACT, INVARIANT-INS-PLACE] |
| add to the main file | Keep it to the primary rules, compiled owner settings and the task tables. Move what few tasks need, such as a map of each rule to its local check, into a reference file a task row names, and check whether a new clause can be compiled at adoption or shifted to a harness hook. Secondary files own the references inside their pillar. Once the file passes `<20,000>` characters, propose to the owner what to shorten, merge or move, and carry on with the task; never drop a rule to fit. Judge a split by what a typical task, delegates included, loads in all. [INVARIANT-INS-AUDIENCE] |
| write setup steps or instructions | Keep one-time setup, which can be long and explained, apart from task instructions, which stay short and are organized by task. A record that agents read during tasks counts as task instructions, so keep it short and apart from history. [INVARIANT-INS-AUDIENCE] |
| check the instructions | Nothing required may be lost, and nothing may be invented. Compare each rule clause by clause with its source: its ID can stand there while half its text is missing. Resolve contradictions with the owner. [INVARIANT-INS-TRACE, INVARIANT-INS-COMPOSE] |
| edit wrapped prose | Edit by hand, or re-read each whole paragraph after a scripted edit; a search does not show the sentence survived. [INVARIANT-INS-TRACE] |
| claim they work | Where you can, give a fresh agent, started as a new session rather than a subagent of yours, an ordinary task and only the project, one that also reaches later work such as a commit or a merge. Record from its tool calls which files it opened. If no new session can start, or the harness refuses one, give the owner the command; meanwhile a subagent given only the task and told to read every instruction file from disk gives interim evidence, marked as such. [INVARIANT-INS-VERIFY] |
| changed instructions during a session | Before going on, re-read the changed files from disk. Tell each agent you start afterwards to read the main file from disk. [INVARIANT-TRANSMISSION] |
| release a change | Update the instructions, examples, records and links it affects. [INVARIANT-EVOLUTION] |
| see two owners for one topic | Compare the cost of separating them with the cost of merging. Remove duplicates. [INVARIANT-BOUNDARY] |
