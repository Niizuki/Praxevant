# Replacing and removing

Tertiary · Foundation. Open this when deleting, replacing or migrating something, or adding a temporary solution.

| When you | Do this |
| --- | --- |
| delete or replace anything | First check for valuable data, real users and promises made. If unsure, find out. Then verify the new behavior. [FOUNDATION-PRESERVE] |
| write a migration or change stored data | Say what happens to the existing data. Before removing or rewriting data, keep a backup or confirm where it goes, check how much is affected and keep a way back. An irreversible migration needs the owner’s approval. Keep one authority for the schema, run each migration once and in order, and test on representative data. Raise a stored format’s version on purpose, refuse a version you do not support with a stated reason rather than approximating it, and test that state survives a round trip through its stored form. [FOUNDATION-MIGRATE] |
| keep something old | Say what still uses it and what would let you remove it. Plan a production removal with migration, notice and a way back. [FOUNDATION-RETIRE] |
| find compatibility code nobody needs | Before production, remove it if that is within your task. [FOUNDATION-CULL] |
| want to keep something for history | Archive it. Git history is enough for code. [FOUNDATION-ARCHIVE] |
| add a temporary solution | Compare the lasting one first. Record its owner, boundary, replacement and what ends it. [FOUNDATION-TEMP] |
