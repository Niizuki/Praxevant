# Tracker

Tertiary · Compass. Open this when the work has an item in Jira or another tracker.

Change items only as the owner allows: by default only items that already exist, and also create or close them where the owner granted that. Otherwise give the owner the comment and the move to make. Keep secrets and personal data out.

| When | Do this |
| --- | --- |
| the closing audit of a stage or campaign starts | Move its item to Testing or the board’s equivalent. If there is none, leave the status alone. [COMPASS-TRACKER-STATUS] |
| the audit finds a material defect | Move the item back to active work. |
| the audit passes, and the owner accepts it if the plan requires that | Move the item to done. |
| you close any item | Comment briefly on what was done, then give numbered steps to test it: where to start, what to do and what to expect. If it cannot be tested by hand, say how it was verified. [COMPASS-TRACKER-HANDOFF] |
| you record work | Keep one authoritative record per fact. Use an Epic for a campaign, and notes on the parent item for phases. [COMPASS-TRACKER-RECORDS] |
