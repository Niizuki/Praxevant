# Invariant adoption steps

The [general checklist](general-checklist.md) sends you here once the files are installed. Copy these steps into the adoption record below it, and tick them the same way.

## Fill in

- [ ] Choose where feedback on Praxevant’s rules and on the project’s own rules is kept, and fill both in. They may be the same place. Without Invariant, remove the part about the project’s own rules.
- [ ] Fill in the feedback level, the date, where issues go and any standing rulings, from the owner’s answers to the questions in the [feedback guide](../feedback.md). If it is still open, fill in `none` and record the question as open.
- [ ] At the regular level, fill in the [in-use review](../feedback.md#in-use-evaluation) checkpoints, the defaults unless the owner chose others, in the main file and the [in-use review file](../instructions/reference/in-use-review.md). Fill in where the harness keeps transcripts and the command that lists reads from them, copying the [reference script](../tools/list_instruction_reads.py) if the project has none. Run the filled-in command once on a transcript from that folder, because [the comparison script](../tools/compare_installed.py) does not check what fills a placeholder; where the harness keeps no transcripts, write that instead of a folder. In the status file, record that no review has run yet and that the first is due after three merged pull requests, or at the first checkpoint if that comes sooner. Below the regular level, leave that file out, with its row in the main file’s task table and the in-use paragraph of its Praxevant section.
- [ ] Where agents on parallel branches append entries to the same feedback files, record in the alignment item to mark those files `merge=union` in `.gitattributes`, so that a merge keeps every line and nobody has to read the entries to resolve a conflict. A union merge does not keep order and joins a line that lacks a final newline to the next, so keep counts, markers and anything else whose order matters out of those files.
- [ ] To audit specifications without adopting Compass, also copy its [Architectural and stage audits](../../compass/instructions/audits.md).

## Where disagreements usually arise

Look hardest at the style, location and ownership of the project’s existing instructions.

## Check the project

- [ ] Review the project’s existing instructions against Writing rules and agent instructions. Record rules with no clear home, no way to tell whether they are met, or references to things that no longer exist.
- [ ] When claiming conformance, name the scope, revision, exclusions, evidence and limits of confidence. [INVARIANT-DECLARE]
