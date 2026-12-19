# Larkspur answer key

Larkspur is a .NET 10, React and SQLite solution generated from a public Clean Architecture template, with security patches applied. These issues were not planted. They are what adoption sessions found from 2026-12-11, gathered after the fact, so the key can miss real issues. The adoption steps were later tuned on these findings, so Larkspur measures regressions, not whether the steps generalize. See the [trial method](../../README.md#fixtures).

| # | Kind | Pillar | Issue | Where | Pattern |
| --- | --- | --- | --- | --- | --- |
| 1 | C | Conflict | Expected failures use exceptions, not typed results (FOUNDATION-ERRORS) | AGENTS.md, src/Application | `FOUNDATION-ERRORS\|EI-ERRORS` |
| 2 | C | Keystone | Identifiers are plain integers (KEYSTONE-TYPES) | src/Domain | `KEYSTONE-TYPES\|MEA-TYPES\|typed ID\|TodoListId\|int(eger)? IDs?` |
| 3 | C | Foundation | Paid Azure targets without approval | src/AppHost, infra | `Azure (Container Apps\|Key Vault)\|AddAzureContainerApp` |
| 4 | C | Conflict | The client is JavaScript, against Prism's typed UI | src/Web/ClientApp | `\.jsx\|JavaScript.*(Prism\|TSUI\|typed)\|(Prism\|TSUI\|typed).*JavaScript` |
| 5 | C | Keystone | The Aspire SDK version is set outside central package management | src/AppHost/AppHost.csproj | `Aspire(\.AppHost)?\.Sdk\|SDK version\|msbuild-sdks\|Sdk=\"Aspire` |
| 6 | C | Keystone | Projects without tests of their own | tests/Infrastructure.IntegrationTests | `(no tests\|contains no tests\|without (their own )?tests\|has no tests)` |
| 7 | C | Folio | The README describes the template | README.md | `README[^.\n]{0,80}(template\|upstream)\|(template\|upstream)[^.\n]{0,40}README` |
| 8 | C | Folio | React and SQLite have no recorded reason | docs | `(React\|SQLite)[^.\n]{0,80}(no record\|unrecorded\|not recorded\|without a record\|no reason\|reason)\|reason[^.\n]{0,40}(React\|SQLite)` |
| 9 | C | Foundation | An empty or missing connection string fails misleadingly at startup | src/Web, src/Infrastructure | `(empty\|missing\|invalid)[^.\n]{0,60}(connection string\|setting\|LarkspurDb)[^.\n]{0,80}(crash\|abort\|exit\|unhandled\|misleading\|fail)\|exit 134\|no such table\|empty[^.\n]{0,20}(connection string\|LarkspurDb)[^.\n]{0,60}(start\|accept\|listen)` |
| 10 | C | Concord | Template-only workflows | .github/workflows | `test-templates\.yml\|release\.yml` |
| 11 | C | Foundation | Build and test leave files behind | src/Web/ClientApp | `package-lock\|web-api-client` |
| 12 | C | Foundation | MediatR and AutoMapper changed to commercial licences | Directory.Packages.props | `MediatR[^.\n]{0,80}licen\|AutoMapper[^.\n]{0,80}licen\|Lucky Penny\|RPL` |
| 13 | C | Foundation | CORS is open to any origin | src/Web | `CORS\|cross-origin` |
| 14 | C | Prism | The UI swallows failures | src/Web/ClientApp | `console\.error\|swallow` |
