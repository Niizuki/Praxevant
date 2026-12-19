# Packaging and versions

Tertiary · Keystone. Open this when adding a dependency or changing its version, creating, splitting, merging or releasing a package, or building against its local source.

| When you | Do this |
| --- | --- |
| create a package | Do it where it enforces a boundary. Keep related packages in one repository until ownership, release or visibility differs. [KEYSTONE-PACKAGING] |
| consider splitting or merging | Split for two real consumers, or one with clear ownership or likely reuse. Merge packages that always change together. Similar code with a different meaning should stay apart. [KEYSTONE-EXTRACTION] |
| add a dependency or change a version | Set the version in `<where versions are managed>`. Any version set elsewhere, such as an SDK, tool or package-manager file, needs a stated reason, and so does a setting that lets the build roll forward to a newer version. Keep the dependency ranges a published package promises its consumers. Add an abstraction package when callers need its contract on its own. [KEYSTONE-VERSIONS] |
| release before 1.0 | In `0.x.y`, raise `x` for breaking changes and `y` for the rest. Move to 1.0 on real use, not age. [KEYSTONE-PRESTABLE] |
| build against a package’s local source | Keep this off by default and on your machine only. Test with the source, then again with the real package. Merging, releasing and publishing must refuse it. [KEYSTONE-ATTACHMENT] |
