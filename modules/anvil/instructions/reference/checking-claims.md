# Checking claims in prose

Tertiary · Anvil. Open this when changing a material claim in `<the project’s kinds of prose, such as a thesis, specification, design reference or worked example>` or other prose that code, tests or readers are built from, or when writing in any document, such as a readme or a record, what a check or test covers.

A claim is material when a reader would act on it or another text depends on it.

1. **Say what it should mean** before editing: the expected reading, its domain and its limits.
2. **Work two cases by hand:** one representative case and one boundary case that a plausible misreading would get wrong. Recompute every number in an example. A range or limit claimed over several inputs, such as a measured duration, needs more: vary each input, alone and together, and try the states between the ones measured. If you cannot, give only the cases you measured, or leave the number out. A number corrected from a reviewer’s measurement is a new claim: check it the same way.
3. **Show that the check can fail** where a mistake would matter. In a copy, put in a plausible wrong reading, such as the wrong denominator, and see your check reject it. Never break the working files.
4. **Where order, timing or scarce resources could change the outcome,** check an individual result, not only totals. Totals can match while who gets what differs. A small runnable model, with two scenarios that differ in one fact, shows this. Where order cannot affect the conclusion, a calculation is enough.
5. **For wording only,** reading the diff is enough. Say so.
6. **Report** what you checked, under which assumptions, and whether it is a derivation, a run of a stated model or something observed in real use. Keep open questions visible. An illustrative calculation needs no empirical evidence, but say that it is illustrative.
