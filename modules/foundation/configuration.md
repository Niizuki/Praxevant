# Application configuration

## Foundational · One configuration authority

**FOUNDATION-CONFIG-AUTHORITY** The application owns the source hierarchy, environment selection and effective configuration. Use one discoverable model even when partitioned into many files. Keep environment overrides in separate files with explicit precedence. Expose allowed environment selection through the startup or launch workflow. Select production only under its normal authorization. Avoid environment switching by editing or commenting shared values. External configuration services and secret stores are legitimate sources when justified. Maintain a local authoritative contract, precedence and validation regardless of source.

**FOUNDATION-CONFIG-BIND** Bind typed options at startup, including required, nullable, defaulted, conditional and constrained values. Reject invalid combinations, unknown keys such as a misspelt name, and missing required settings before serving work. A committed placeholder value counts as missing, or the feature behind it silently never appears. Keep credentials and private keys in an appropriate secret source, outside ordinary versioned settings and integration templates. Show effective values and their origins with secrets redacted. Supply the resulting options to components. [Keystone](../keystone/README.md#component-configuration) owns component contracts, defaults, validation and integration templates.

Refusal suits configuration that an operator or developer controls. Two kinds of file need a different outcome. A user’s own preferences, such as display options or key bindings, are corrected rather than refused: replace an invalid or unreadable value with a safe default, keep the valid ones, tell the user what was corrected and never correct towards weaker security. Configuration shipped inside a client, such as game tuning files, is part of the build. Check every shipped file in a test or the build so that a broken one cannot ship, and refuse a missing or broken file in development builds. In a release, fall back visibly to safe built-in defaults and report it, or refuse to start where no default is safe. Record the choice for each loader.

## Environment and execution mode

**Foundational for applications targeting multiple environments.**

**FOUNDATION-CONFIG-TARGET** A target such as Local, QA or Production identifies resources and data. A mode such as normal, test or diagnostic selects behavior. Make the active target and mode visible. Validate the combination and permissions before connecting. A program that only runs where its user installs it, with no separate resources to select, has a single target and does not need this rule. A diagnostic mode alone grants no production access. Prefer reusable startup profiles and a safe local default. A graphical launcher is optional. Verify that each supported profile selects its intended overrides, required credentials and authorized capabilities.

## Opinionated · Behavior and live updates

**FOUNDATION-CONFIG-VALUES.** Promote mutable behavior parameters and valid policy choices to configuration, including sensible delays, quotas, engine modes or feature policy. Intrinsic constants, internal implementation values and correctness and security invariants stay in their proper homes. A retry limit can deserve an option even when every environment currently uses the same value. Configurability, environment variation and live reload are independent choices.

**FOUNDATION-CONFIG-RELOAD.** Decide early which settings reload live versus at operation boundaries, reinitialization or restart. Bind and validate candidate snapshots atomically, keep the last valid snapshot on rejection with redacted diagnostics, and coordinate connection/resource reinitialization safely. Keep security-sensitive reloads fail-closed, never log secrets, verify and bound retries on credential rotation/revocation cleanly, and surface redacted operational failures rather than continuing on a revoked credential.

**FOUNDATION-CONFIG-ENGINE.** Prefer a dedicated configuration or artifact infrastructure engine where complexity warrants it. Share loading, validation and refresh while domain owners retain their options.

## Strongly Typed Artifacts

The [artifact specification](../keystone/artifacts.md) defines reusable structure, contextual use, native files, typed queries and representation verification. Configuration binding is one application of that contract.
