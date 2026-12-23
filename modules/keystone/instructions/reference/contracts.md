# Contracts

Tertiary · Keystone. Open this when writing or changing a contract: what one part promises to others that use it without looking inside, such as a module’s public surface, an API, a message, a file format or a command line.

Write it before the code, no longer than the reliance on it deserves: a few lines do for a small module. Say each thing once, and link to what types, a schema or tests already say. Skip a question that plainly does not apply. Where this project has a stricter form for contracts, that form stands, and the questions only check it. Once they are answered, go on with the task instead of polishing the text. [KEYSTONE-CONTRACT]

| Answer | With |
| --- | --- |
| What is it? | Its name, in this project’s form: `<how contracts are named and versioned, or: the module’s name, without versions>`. The one capability it offers, and what a reader might expect here and will not find. |
| What does it promise? | One promise at a time, with a short name where others will cite it. Say what the caller must do first, and what is taken on the caller’s word. |
| How does it refuse and fail? | Each case a caller must tell apart, which one wins when several apply, and what is unchanged afterwards. Include being cancelled or killed halfway and, across a process or network, not knowing whether it happened. |
| When? | What happens before what, how long a result, a handle or an open query stays valid, and what repeated or overlapping calls do. |
| What shows it? | The test or check for each promise, refusal and failure, alone or in groups. Once it exists, open it and see that it could fail: for “A before B”, make A fail and see that B did not happen. Mark what has none. |
| What may change? | What can be added without breaking anyone, and what needs a new version or name. Skip it when every user is in this repository and no saved data or older release relies on it. |

Then read it once only for what it leaves out: an input, handle, state, order or failure on which it is silent and a caller would guess. Where there are several implementations, compare them there. Answer it, or write that it is left open.

A limit that a contract states, yours included, is a claim. Try it, or mark it untried, because tests written with a contract tend to stay inside its limits.
