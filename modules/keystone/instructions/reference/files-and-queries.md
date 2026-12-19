# Files, templates and queries

Tertiary · Keystone. Open this when code depends on the structure of a file, template or database query.

- Load, check and use the file through a typed boundary. A standard type is fine if it already fits. [KEYSTONE-ARTIFACT-TYPES]
- Keep a template’s reusable structure apart from its content. [KEYSTONE-TEMPLATE-CONTRACT]
- Keep editable templates in their own files, even small ones. [KEYSTONE-TEMPLATE-FILES]
- Check at build, test or startup that the file and the code still agree, and that each shipped file is present. Code that falls back to defaults when a file is missing hides its absence. [KEYSTONE-ARTIFACT-CHECK]
- Prefer typed queries. When raw SQL is needed, bind its parameters and test it against the real database. [KEYSTONE-TYPED-DATA]
