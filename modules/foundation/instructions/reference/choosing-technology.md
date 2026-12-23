# Choosing technology

Tertiary · Foundation. Open this when choosing a framework, database, service or other technology, or when setting up where checks run.

1. **Settle who decides** before committing. Respect the owner’s informed choice. [FOUNDATION-CONSULT]
2. **State the need.** Is it needed now, likely later or only possible? Leave out what is only possible. For what is likely, name a candidate and what would trigger adding it. Add it early only if the owner has delegated that choice and it pays off now. Otherwise propose it. Working on your own does not delegate the choice. [FOUNDATION-TIMING, FOUNDATION-ANTICIPATE]
3. **Compare real alternatives**, including what the project already uses, and how you would leave each. Check important claims in official documentation or with a small trial. For an external or GUI tool needed repeatedly for generation, checking or capture, evaluate headless or non-interactive execution (native CLI or background mode first; isolated virtual display or offscreen renderer where pixels are needed), verify with a small trial, and record what still needs an interactive desktop, specific renderer or real hardware. [FOUNDATION-SELECT]
4. **Prefer** lightweight, mature and conventional, then open source with a suitable license. Justify anything heavier to run or maintain, and check that the choices work together. [FOUNDATION-CONVENTIONAL, FOUNDATION-OPEN]
5. **If it has any paid plan**, get the owner’s approval first, even for the free tier and even when decisions are delegated. Explain why it is needed, the alternatives, the cost now and at scale, and how to leave. When paying, prefer transparent pricing. [FOUNDATION-PREMIUM, FOUNDATION-PRICE]
6. **Use the latest stable version** that fits. A newer release alone is no reason to upgrade a working integration. [FOUNDATION-VERSION]
7. **Record** the choice and reason in `<path>`. For one that is hard to reverse, also record the alternatives, evidence, limits and what would reopen it. [FOUNDATION-RECORD]

In a new application where screens or commands, logic and storage are all foreseeable, build one thin working slice through every layer early, through the normal startup and configuration. [FOUNDATION-SLICE]

Checks run `<where: locally only, on the developers’ own runners or on hosted CI, with the owner’s decision, its date and any budget or runner conditions>`. Keep to that until the owner reopens it. If it is undecided, offer the owner a local check, CI on their own machines and hosted CI, and recommend the smallest that meets the need. Hosted CI on a private repository uses paid minutes even on a free plan, so check the plan and budget first. CI calls the same checks as the local pipeline, and runs when something changes, not on a schedule. [FOUNDATION-PIPELINE]
