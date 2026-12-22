# Review before release 0.2.2

**Date** 2026-12-21 · **Read at** `55888f0` · **Method** One fresh reviewer, briefed to falsify the release, read the changes since `v0.2.1` and what they depend on, and ran the tools on probes of its own. The author then read the main rules, every pillar's adoption steps and every changed installed file again.

The reviewer found no weakened reserved approval and no private name or contact detail in the published tree. It did not read the archive, most of Prism's sample and examples, Anvil's evaluation files, the reference files that had not changed, or the update tool, which has its own review below.

| Finding | Disposition |
| --- | --- |
| The update procedure names `compare_installed.py --manifest`, which the reviewed tree lacked. | **Fixed** by merging the update tool before the procedure. |
| “Relevant” or “applicable” settings survived in four places, against CORE-SETTINGS and CORE-BASELINE. | **Fixed.** Every place names every setting and the baseline. |
| Adoption changes no existing document, yet updates local decisions it supersedes. | **Fixed.** CORE-ALIGNMENT names that one exception. |
| The migration notes narrowed an owner's rule that review findings are fixed, dropped earlier tracker grants, skipped some projects without `delegating.md`, and left “awaiting owner confirmation” markers and queued questions behind. | **Fixed** in the [migration notes](../id-migration.md#022). |
| The changelog described earlier states of the unreleased version. | **Fixed.** |
| `check_links.py` and `compare_installed.py` passed when they read nothing. | **Fixed**, against ANVIL-CHECKS, with self-test cases that failed first. |
| `check_links.py` found headings by pattern, so valid links to underlined, indented or marked-up headings and placed anchors, and links from the root, with a query or to a line, were reported broken; it failed from a subfolder and stopped at a file that is not UTF-8 without naming it. | **Fixed.** Headings and code spans come from the rendered page, and the limits are stated. 14 of its new self-test cases failed first. |
| Audits were told to fix material defects, against the *Reviews* default. | **Fixed** in COMPASS-AUD-FINDINGS and `audits.md`. |
| The feedback question did not say that an issue may be sent without being shown. | **Fixed.** The question says so, and the owner can rule that drafts are always shown. |
| `list_instruction_reads.py` counted writing to a file as reading it, missed one heredoc form and one line-limit form, and listed nothing for a mistyped path. | **Fixed**, with self-test cases; 8 of 8 mutants caught. |
| `score.py` took the licence line that ends most specifications as proof that each was read, and stopped with an error on missing arguments. | **Fixed**, with a self-test case that failed first. |
| The waiting list forbade what *Delivery* and *Issues and tasks* allow; *Leave for owner* did not say that autonomous agents merge; pillar decisions had no plain-words form; several decision records stated replaced rules as current. | **Fixed.** |

## The update tool

A second fresh reviewer tried to break `update_installed.py` in three rounds: at `f445a74`, at `66c95c0`, and on copies of two adopting projects. The last round found these, all fixed with self-test cases that failed first:

| Finding | Disposition |
| --- | --- |
| An added list item could run into a paragraph of the project's own that followed it, or split the project's list. | **Fixed.** Upstream's spacing is used only before the unit upstream places next, and a blank line keeps other text apart. |
| Removing a whole tight list or table left stray blank lines. | **Fixed.** Removals that touch are one removal. |
| A rewrite of several paragraphs reported only the first, and could name one the project no longer had. | **Fixed.** Every unit is reported. |
| A paragraph the project had moved and reworded was reported as already removed. | **Fixed.** It is left for the agent. |
| An addition the project already holds elsewhere is not inserted again. | **Kept**, and stated in the tool's description: one rule has one place. |

The author then ran the merge on 200,000 random documents, checking that project text is never lost and that an unedited copy becomes the new text. That found one more defect, fixed the same way: a rule upstream moved, while putting a similar new rule in its old place, was dropped and reported as already applied. What remains are blank lines between list items that differ from upstream's, which change nothing a reader sees.

The fixed tool and the version before it gave the same files on copies of all nine adopting projects; only four explanations in one of them changed, to more accurate ones.

## The second reading

The second reading, first of the changed files and then of every installed file, adoption guide and the main specifications, added these, all fixed: the specification still let each pillar evolve at its own rate; the feedback exception for an owner's own defaults was missing in two places; the migration notes lacked four changed rows; the main file's waiting list held back feedback the owner had already allowed; and the adoption procedure still described the old way of updating next to the new one.
