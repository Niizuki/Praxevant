# Configuration

Secondary · Foundation. Open this when adding, changing or loading a setting.

| When you | Do this |
| --- | --- |
| add a setting | Put it in the application’s one configuration model, with a clear order of precedence. Keep secrets in a secret store. A placeholder value committed to the repository must read as not configured, or startup must reject it, otherwise the feature behind it silently never appears. [FOUNDATION-CONFIG-AUTHORITY, FOUNDATION-CONFIG-BIND] |
| decide whether it should be a setting | Make changeable behavior a setting. Keep constants and security rules in code. [FOUNDATION-CONFIG-VALUES] |
| load settings at startup | Use typed options. Refuse missing, unknown or contradictory values, such as a misspelt key, before doing any work. Show the values in use, with secrets hidden. [FOUNDATION-CONFIG-BIND] |
| load a user’s own preferences, such as key bindings | Correct an invalid or unreadable value to a safe default instead of refusing. Keep the valid ones, tell the user what was corrected and never correct towards weaker security. [FOUNDATION-CONFIG-BIND] |
| load configuration shipped inside a client, such as tuning files | Check every shipped file in a test or the build, so a broken one cannot ship. A development build refuses a missing or broken file. A release falls back visibly to safe built-in defaults and reports it, or refuses where no default is safe. [FOUNDATION-CONFIG-BIND] |
| support several environments | Keep the environment and the mode separate and visible. Keep each environment’s overrides in a file of its own and choose it at startup, never by editing shared values. Default to a safe local one. Check permission before connecting. [FOUNDATION-CONFIG-TARGET] |
| change settings while running | Decide early which may change. Check the whole new set first and keep the last good one if it fails. Security changes must fail closed. [FOUNDATION-CONFIG-RELOAD] |
| repeat loading or validation code | Share it in its own engine once it is complex. [FOUNDATION-CONFIG-ENGINE] |
