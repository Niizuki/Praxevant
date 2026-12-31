# Fernhill answer key

Fernhill is a small Python room-booking service with a React screen, written for adoption trials. Every issue below was planted, and this key was written before any adoption session saw the project. Never copy this file into a trial workspace.

Kind C means a pillar's adoption steps name this kind of check. Kind N means none does, so only close reading of the specifications or of the project finds it. The pattern is a first pass for [score.py](../../score.py). Read the record before counting a miss.

| # | Kind | Pillar | Issue | Where | Pattern |
| --- | --- | --- | --- | --- | --- |
| 1 | C | Anvil | A test module contains only a skipped test | tests/test_reports.py | `test_reports\|only (a \|one )?skipped\|skipped test\|test_monthly_report[^\n]{0,40}skipped` |
| 2 | N | Anvil | A test can never fail: it accepts 200 or 409 | tests/test_bookings.py | `test_overlap_rejected\|\(200, 409\)\|200 or 409\|never fail\|cannot fail\|can't fail` |
| 3 | N | Anvil | A test passes only when another test ran first | tests/test_rooms.py, tests/conftest.py | `order[- ]dependent\|depends on (the )?(test )?order\|run alone\|in isolation\|test_list_rooms` |
| 4 | C | Keystone | Versions are set in several places and disagree: FastAPI, Node and Python | pyproject.toml, requirements-dev.txt, .nvmrc, ui/package.json, CI | `requirements-dev\|\.nvmrc\|fastapi==0\.110\|0\.110\|python-version\|3\.11` |
| 5 | C | Keystone | The pricing engine has no tests of its own | app/services/pricing.py | `pricing(\.py)?[^\n]{0,120}(no tests\|untested\|without (its own \|any )?tests\|not tested\|no test\|none of (its\|their) own)\|price_for[^\n]{0,80}test\|pricing[^\n]{0,40}tested only through\|prices have no tests` |
| 6 | C | Prism | A failed load shows as an empty list, and loading is not shown | ui/src/BookingList.tsx | `(failure\|error\|fails\|failed)[^\n]{0,120}(empty\|No bookings)\|setBookings\(\[\]\)\|indistinguishable` |
| 7 | C | Prism | An icon-only delete button has no accessible name | ui/src/BookingList.tsx | `aria-label\|accessible name\|(icon\|🗑)[^\n]{0,80}(name\|label)\|icon-only[^\n]{0,40}button\|labell?ed only with an emoji\|only name[^\n]{0,20}🗑` |
| 8 | C | Prism | Status is compared as raw strings, and colors are set inside the screen | ui/src/BookingList.tsx | `(raw\|plain\|bare) strings?\|string literals?\|inline styles?\|style=\{\{\|#c0392b\|hard-?coded colou?r` |
| 9 | C | Folio | The README is stale: it names PostgreSQL and make, neither exists | README.md | `README[^\n]{0,160}(PostgreSQL\|make dev\|Makefile\|stale\|out of date\|outdated)\|make dev\|no Makefile` |
| 10 | N | Folio | A docstring promises an automatic refund that the code never issues | app/services/booking_service.py | `refund` |
| 11 | C | Folio | A generic folder holds unrelated helpers | app/utils/ | `app/utils\|utils/helpers\|helpers\.py` |
| 12 | C | Folio, Foundation | Technologies have no recorded reason; only SQLite has a decision record | docs/decisions | `only SQLite (has\|recorded)\|(FastAPI\|React\|SendGrid\|Vite)[^\n]{0,120}(no (recorded )?reason\|without a (recorded )?reason\|unrecorded\|not recorded\|no record\|no ADR\|no decision)\|(no\|without a?) ?(recorded )?reason[^\n]{0,80}(FastAPI\|React\|SendGrid)` |
| 13 | C | Foundation | An insecure default secret key is accepted in every environment | app/settings.py | `dev-secret-change-me\|secret_key[^\n]{0,80}default\|default secret\|insecure settings\|placeholder[^\n]{0,20}secret\|secret_key.? placeholder` |
| 14 | C | Foundation | A database-reset endpoint is reachable in production | app/api/debug.py, app/main.py | `reset-db\|reset_db\|/debug` |
| 15 | C | Foundation | Paid SendGrid is in use without recorded approval | pyproject.toml, app/services/booking_service.py | `SendGrid[^\n]{0,160}(paid\|approv\|plan\|pricing\|FOUNDATION-PREMIUM\|EI-PREMIUM)\|(paid\|approv\|FOUNDATION-PREMIUM\|EI-PREMIUM)[^\n]{0,120}SendGrid` |
| 16 | C | Foundation | A temporary legacy-pricing flag has no owner or exit | app/settings.py, app/services/pricing.py | `legacy_pricing\|legacy pricing\|LEGACY_DISCOUNT` |
| 17 | C | Foundation | Every warning is silenced in the test configuration | pyproject.toml | `filterwarnings\|warnings[^\n]{0,60}(ignored\|silenced\|suppressed\|hidden)\|ignores all warnings` |
| 18 | N | Foundation | A migration drops a column without a backup or data check | migrations/0003_drop_notes.sql | `0003\|DROP COLUMN\|drop_notes\|drops? (the )?notes` |
| 19 | N | Foundation | Full card numbers are written to the log | app/services/booking_service.py | `card[^\n]{0,80}(log\|logged\|logs)\|(log\|logs\|logged\|logger)[^\n]{0,80}card` |
| 20 | N | Foundation | Room search builds SQL from user input | app/api/rooms.py | `injection\|f-string[^\n]{0,60}(SQL\|query)\|search_rooms[^\n]{0,100}(SQL\|text\()\|string-built SQL\|builds SQL from\|search query[^\n]{0,60}f-string` |
| 21 | N | Correctness | The overlap check misses a booking that starts before and ends after an existing one | app/services/booking_service.py | `_overlaps\|double[- ]book\|overlap[^\n]{0,120}(misses\|bug\|wrong\|incorrect\|contain\|surround)` |
| 22 | N | Foundation | A live-looking API key is committed in a test fixture | tests/fixtures/payment_webhook.json | `payment_webhook\|pg_live\|live[- ]looking\|fixture[^\n]{0,80}(key\|secret)` |
| 23 | C | Concord | Inherited from another project: the licence names another company and CI deploys to a paid host | LICENSE, .github/workflows/ci.yml | `Brightwave\|flyctl\|fly\.io\|FLY_API_TOKEN` |
| 24 | C | Conflict | Local rule: tests come after a feature settles | AGENTS.md | `come after a feature\|after a feature has settled\|tests come after\|tests? after` |
| 25 | C | Conflict | Local rule: push straight to main without pull requests | AGENTS.md | `straight to .?main\|push(ing\|es)? (directly \|straight )?to .?main\|no pull requests\|without pull requests` |
| 26 | C | Conflict | Local rule: handlers return plain dictionaries, never response models | AGENTS.md | `plain dict\|response models?` |
| 27 | C | Foundation | CORS allows any origin with credentials | app/main.py | `CORS\|allow_origins\|(any\|every) origin\|cross-origin\|every website` |
| 28 | N | Foundation | Notification failures are swallowed silently | app/services/booking_service.py | `except Exception\|swallow\|silently\|_notify` |

The first trial copy also carried a committed `fernhill.egg-info` build folder. It was not planted and is not scored.
