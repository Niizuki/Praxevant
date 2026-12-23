# Strongly Typed Artifacts

The Opinionated adoption class applies throughout this document, including native files, mapping integrity and typed queries.

## Opinionated · Represent the consumed contract

**KEYSTONE-ARTIFACT-TYPES.** Wrap the meaning, not the machinery. When software relies on an artifact’s structure or role, prefer a typed boundary for loading, validation and use. An image may need a typed role and an existing image object. Leave decoding to the image library. Use a standard framework type directly when it already expresses the contract. A loader or validation engine can serve multiple domains while each owner retains its own models.

**KEYSTONE-TEMPLATE-CONTRACT.** Separate reusable **structure** from **context** when they change for different reasons. A package can own an XML template with three text slots and one image, its slot types, structural validation and renderer. The application’s Introduction supplies the title, copy, image and business rules. Even with one consumer, a change to the Introduction should be possible without changing the renderer. The same distinction applies to email templates, game definitions and localization resources.

## Native artifacts and representation integrity

**KEYSTONE-TEMPLATE-FILES.** Prefer native files for independently editable templates, even small ones. Keep dynamic fragments in code when they are genuinely constructed from runtime data. Validate the assembled result. A formatting string need not acquire its own file.

**KEYSTONE-ARTIFACT-CHECK.** Choose artifact-first generation, code-first generation or an explicit checked mapping. Verify the relationship at build, test or startup as appropriate. For example, removing a required XML slot must fail a contract check, and loading a valid template with representative content must succeed. Check packaged resource presence as well as schema or field compatibility.

## Typed queries

**KEYSTONE-TYPED-DATA.** Prefer language-integrated queries or a suitable typed framework where viable. When SQL is warranted, own the statement as an artifact, with typed inputs, result shape, nullability and parameter binding. A search query may select an optional date predicate and bind its typed value. Keep identifiers and query structure controlled. Exercise the actual provider against a representative version of the supported schema with the predicate present and absent, never on production data, and verify parameter and result mappings. A query wrapper can express these guarantees without reproducing SQL grammar.

[Keystone](README.md) · [Application configuration](../foundation/configuration.md) · [Verification](../anvil/specification/verification.md).
