#!/usr/bin/env python3
"""Check this repository's Markdown links, rule identifiers, layout and project files.

    python3 tools/check_spec.py              # check the repository
    python3 tools/check_spec.py --self-test  # prove each check detects a seeded fault

Exit codes: 0 clean, 1 findings, 2 self-test failure.

Links are found by GitHub's own Markdown parser, cmark-gfm, through the
cmarkgfm package (tools/requirements.txt), never by patterns: each document is
rendered and its link and image targets are read from the result, so a link in
a table cell, a reference link or a link inside an HTML block is checked like
any other, and text in code is not. Link syntax that survives rendering as plain
text, such as a destination with a raw space or an undefined reference label, is
a link no reader can follow. Heading anchors use GitHub-style slug rules. Identifiers
cover the umbrella and every pillar. A pillar's project files are the ones under
modules/<pillar>/instructions/ that adopting projects copy; secondary files are listed
in the project template and child tertiary files may route through a same-pillar
secondary file. A pillar's adoption material lives under modules/<pillar>/adopt/ and
is never copied: its own steps carry rules that apply only during adoption, and its
general checklist must be an identical copy of adoption/general-checklist.md.

A path written as code is checked like a link when it reads as a path in this
repository: an inline code span outside fenced blocks, made only of folder and
file names joined by slashes, with at least one slash and a file extension,
such as `tools/check_spec.py`. A span starting with ./ or ../ resolves from the
file's own folder. Any other is read from the file's folder or a folder above
it, up to the root, where its first name is tracked, and is skipped where its
first name is tracked nowhere. So code identifiers, commands, folders, placeholders
and paths in an adopting project, such as `reference/tracker.md` in the template,
are left alone. A path in an adopting project whose first folder also exists here
goes in OTHER_REPOSITORY_PATHS.

    ANCHOR         a link's #fragment matches no heading in its target
    ID-DUP         a rule ID is defined more than once
    ID-RECYCLED    a retired rule ID is defined again
    ID-UNDEF       a rule ID is cited but neither defined nor retired
    ID-UNCOVERED   a rule is missing from its pillar's project files
    ID-FOREIGN     a project file carries a rule that another pillar owns
    ID-PRIORITY    a rule is in two of its pillar's files, so its priority is unclear
    FILE-LIST      the project template, secondary routing and project files disagree
    COPY-DRIFT     a pillar's general checklist is missing or differs from the original
    PILLAR-LAYOUT  a pillar misses required layout files/links or keeps standalone leftovers
    PILLAR-CHANGED a pillar's row in the README names no release it last changed in
    NEUTRAL        Anvil specification names a tool or language term directly
    LINK-UNTRACKED a relative link's target is not tracked by Git with that exact case
    LINK-RENDER    link syntax renders as plain text, as with a raw space or an undefined label
    PATH-UNTRACKED a path written as code is not tracked by Git with that exact case
    LICENCE-TEXT   a licence file is missing or differs from the official text
"""
from dataclasses import dataclass
import hashlib
import posixpath
import re
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path, PurePosixPath
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parent.parent
# The link, anchor and code-path checks are Folio's reference script, shared with adopters.
sys.path.insert(0, str(ROOT / "modules" / "folio" / "tools"))
import check_links as links  # noqa: E402
import last_changed  # noqa: E402

FENCE = re.compile(r"^(```|~~~).*?^\1", re.M | re.S)
# Heuristic only: catches common slips, cannot prove domain neutrality.
NEUTRAL_TERMS = re.compile(
    r"(?<![\w.])(C#|\.NET|dotnet|Python|Java|JavaScript|TypeScript|Rust|xUnit|NUnit|"
    r"pytest|Jest|NotImplementedException|PowerShell|git)(?![\w#])"
)

ID = r"(?:CORE|ANVIL|PRISM|KEYSTONE|COMPASS|FOLIO|CONCORD|FOUNDATION|INVARIANT)(?:-[A-Z0-9]+)+"
CITED = re.compile(rf"(?<![\w-])({ID})(?![\w-])")
# A rule opens its paragraph, list item or table row with its bold ID.
DEFINED = re.compile(rf"^\s*(?:[-*]|\d+\.|\|)?\s*\*\*({ID})(?![\w-])", re.M)
HISTORICAL_DEFINED = re.compile(r"^\s*(?:[-*]|\d+\.|\|)?\s*\*\*([A-Z][A-Z0-9-]+)(?![\w-])", re.M)
UMBRELLA_RULES = "specification.md"
UMBRELLA_INSTRUCTIONS = "adoption/README.md"
TEMPLATE = "adoption/templates/project-instructions.md"
GENERAL = "adoption/general-checklist.md"
KERNEL_PILLARS = ("concord", "compass", "invariant")
ENGINEERING_PILLARS = ("anvil", "prism", "keystone", "folio", "foundation")
PILLARS = KERNEL_PILLARS + ENGINEERING_PILLARS
NON_DEFINING_DIRS = {"adopt", "instructions", "examples", "samples", "templates", "tools", "evaluation", "docs"}
FORBIDDEN_PILLAR_FILES = {"AGENTS.md", ".gitignore", "CONTRIBUTING.md", "ROADMAP.md", "CHANGELOG.md"}
RETIRED_SECTION = "## Retired identifiers"
RETIRED_ROW = re.compile(r"^\| ([A-Z][A-Z0-9-]+) \|", re.M)
# Link syntax left in rendered text: an inline link, a reference link with a
# label, or a link with a space before its destination.
LISTED = re.compile(r"\| `([\w/-]+\.md)` \|$", re.M)
TERTIARY_REF = re.compile(r"`(reference/[\w-]+\.md)`")
# Paths in an adopting project whose first folder also exists here.
OTHER_REPOSITORY_PATHS = {
    ".github/copilot-instructions.md",
    "docs/adoption/praxevant.json",
    "docs/adoption/status.md",
    "docs/engineering/configuration.md",
    "docs/engineering/testing.md",
    "docs/engineering/ui.md",
}


@dataclass(frozen=True)
class Finding:
    code: str
    path: str
    message: str

    def __str__(self) -> str:
        return f"{self.code:<14} {self.path}: {self.message}"


def read_files() -> dict[str, str]:
    # Ask Git for the files so that nested worktrees and build output stay out.
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "*.md"],
        cwd=ROOT, check=True, capture_output=True,
    ).stdout.decode("utf-8")
    names = sorted(name for name in set(listed.split("\0")) if name) + sorted(LICENCES)
    return {n: (ROOT / n).read_text(encoding="utf-8") for n in names if (ROOT / n).is_file()}


def tracked_files() -> set[str]:
    listed = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True)
    return {name for name in listed.stdout.decode("utf-8").split("\0") if name}


def check_tracked_links(texts: dict[str, str], tracked: set[str]) -> list[Finding]:
    """Links must render, reach a tracked file with exact case and name a heading there."""
    return [Finding(f.code, f.path, f.message) for f in links.check_tracked_links(texts, tracked, ROOT)]


def check_code_paths(texts: dict[str, str], tracked: set[str]) -> list[Finding]:
    """A path written as code must name a tracked file or folder, as a link would."""
    return [Finding(f.code, f.path, f.message) for f in links.check_code_paths(texts, tracked, OTHER_REPOSITORY_PATHS)]


def pillar_of(name: str) -> str | None:
    parts = PurePosixPath(name).parts
    return parts[1] if len(parts) > 2 and parts[0] == "modules" else None


def is_project_file(name: str) -> bool:
    return pillar_of(name) is not None and PurePosixPath(name).parts[2] == "instructions"


def is_carrier(name: str) -> bool:
    """A file that carries rules to the adopter: a project file or the pillar's own steps."""
    return is_project_file(name) or (
        pillar_of(name) is not None and PurePosixPath(name).parts[2:] == ("adopt", "checklist.md"))


def is_secondary(name: str) -> bool:
    parts = PurePosixPath(name).parts
    return pillar_of(name) is not None and len(parts) == 4 and parts[2] == "instructions" and parts[3] != "README.md"


def is_tertiary(name: str) -> bool:
    parts = PurePosixPath(name).parts
    return pillar_of(name) is not None and len(parts) == 5 and parts[2:4] == ("instructions", "reference")


def defines_rules(name: str) -> bool:
    if name == UMBRELLA_RULES:
        return True
    if pillar_of(name) is None:
        return False
    return PurePosixPath(name).parts[2] not in NON_DEFINING_DIRS


def definitions(texts: dict[str, str]) -> Iterator[tuple[str, str]]:
    for name, text in texts.items():
        if defines_rules(name):
            for rule in DEFINED.findall(FENCE.sub("", text)):
                yield rule, name


def retired_ids(texts: dict[str, str]) -> set[str]:
    """IDs in the umbrella's retired table. They may be cited, never defined again."""
    _, found, rest = texts.get(UMBRELLA_RULES, "").partition(RETIRED_SECTION)
    return set(RETIRED_ROW.findall(rest.split("\n## ", 1)[0])) if found else set()


def check_ids(texts: dict[str, str]) -> list[Finding]:
    findings: list[Finding] = []
    home: dict[str, str] = {}
    retired = retired_ids(texts)
    for name, text in texts.items():
        if defines_rules(name):
            for rule in HISTORICAL_DEFINED.findall(FENCE.sub("", text)):
                if rule in retired:
                    findings.append(Finding("ID-RECYCLED", name, f"{rule} is retired in {UMBRELLA_RULES}"))
    for rule, name in definitions(texts):
        if rule in retired:
            continue
        if rule in home:
            findings.append(Finding("ID-DUP", name, f"{rule} is already defined in {home[rule]}"))
        else:
            home[rule] = name
    if not home:
        findings.append(Finding("ID-UNDEF", UMBRELLA_RULES, "no rule IDs found at all"))

    cited = {name: set(CITED.findall(text)) for name, text in texts.items()}
    for name, rules in cited.items():
        for rule in sorted(rules - home.keys() - retired):
            findings.append(Finding("ID-UNDEF", name, f"{rule} is not defined"))
        if is_carrier(name):
            for rule in sorted(rules & home.keys()):
                if pillar_of(home[rule]) != pillar_of(name):
                    findings.append(Finding("ID-FOREIGN", name, f"{rule} belongs to {home[rule]}"))

    primary = cited.get(TEMPLATE, set())
    for rule, name in home.items():
        pillar = pillar_of(name)
        if pillar is None:
            carriers = [UMBRELLA_INSTRUCTIONS] if rule in cited.get(UMBRELLA_INSTRUCTIONS, ()) else []
        else:
            carriers = [f for f in texts
                        if is_carrier(f) and pillar_of(f) == pillar and rule in cited[f]]
        if not carriers and rule not in primary:
            findings.append(Finding("ID-UNCOVERED", name, f"{rule} is in no project file"))
        if len(carriers) > 1:
            findings.append(Finding("ID-PRIORITY", name, f"{rule} is in {' and '.join(carriers)}"))
    return findings


def check_project_files(texts: dict[str, str]) -> list[Finding]:
    listed = LISTED.findall(texts.get(TEMPLATE, ""))
    copied = ["/".join(PurePosixPath(n).parts[3:]) for n in texts if is_project_file(n)]
    copied = [name for name in copied if name != "README.md"]
    secondaries = {"/".join(PurePosixPath(n).parts[3:]) for n in texts if is_secondary(n)}
    routed_by_pillar: dict[str, set[str]] = {}
    for n, text in texts.items():
        if is_secondary(n):
            pillar = pillar_of(n)
            assert pillar is not None
            routed_by_pillar.setdefault(pillar, set()).update(TERTIARY_REF.findall(FENCE.sub("", text)))
    routed_tert = {
        "/".join(PurePosixPath(n).parts[3:])
        for n in texts
        if is_tertiary(n) and "/".join(PurePosixPath(n).parts[3:]) in routed_by_pillar.get(pillar_of(n) or "", ())
    }
    problems = [(name, "is not listed in the template") for name in secondaries - set(listed)]
    problems += [
        (name, "is neither listed in the template nor linked by a same-pillar secondary file")
        for name in (set(copied) - secondaries - routed_tert - set(listed))
    ]
    problems += [(name, "is listed but does not exist") for name in set(listed) - set(copied)]
    problems += [(name, "is listed twice") for name in set(listed) if listed.count(name) > 1]
    problems += [(name, "exists in two pillars") for name in set(copied) if copied.count(name) > 1]
    return [Finding("FILE-LIST", TEMPLATE, f"{name} {problem}") for name, problem in sorted(problems)]


# Fingerprints of the official licence texts, words only, with MIT's copyright line generalised.
# CC0: https://creativecommons.org/publicdomain/zero/1.0/legalcode.txt; MIT: choosealicense.com.
LICENCES = {
    "LICENSE-CC0": "05d9f1a0af61535887a399e161c9d14d1f898043b61d05fe4854ed8c6460179c",
    "LICENSE-MIT": "3eb2d64b8b901146b0b9e3667ba9e36cd1e81504e24d29bc55a2df1689ae5678",
}


def licence_fingerprint(text: str) -> str:
    text = re.sub(r"(?m)^Copyright \(c\) .*$", "Copyright (c) <holder>", text)
    return hashlib.sha256(" ".join(text.split()).encode("utf-8")).hexdigest()


def check_licences(texts: dict[str, str]) -> list[Finding]:
    """A licence must be the official text word for word; only wrapping and the copyright holder may differ."""
    findings = []
    for name, expected in LICENCES.items():
        if name not in texts:
            findings.append(Finding("LICENCE-TEXT", name, "is missing"))
        elif licence_fingerprint(texts[name]) != expected:
            findings.append(Finding("LICENCE-TEXT", name, "differs from the official licence text"))
    return findings


def check_copies(texts: dict[str, str]) -> list[Finding]:
    original = texts.get(GENERAL)
    if original is None:
        return [Finding("COPY-DRIFT", GENERAL, "the original general checklist is missing")]
    findings = []
    for pillar in PILLARS:
        copy = f"modules/{pillar}/adopt/general-checklist.md"
        if copy not in texts:
            findings.append(Finding("COPY-DRIFT", copy, "is missing"))
        elif texts[copy] != original:
            findings.append(Finding("COPY-DRIFT", copy, f"differs from {GENERAL}"))
    return findings


def check_neutral(texts: dict[str, str]) -> list[Finding]:
    findings = []
    for name in sorted(texts):
        if not name.startswith("modules/anvil/specification/"):
            continue
        for line_no, line in enumerate(texts[name].splitlines(), 1):
            for term in NEUTRAL_TERMS.findall(line):
                findings.append(Finding("NEUTRAL", f"{name}:{line_no}", f"tool/language-specific term '{term}'"))
    return findings


def check_pillar_layout(texts: dict[str, str], tracked: set[str]) -> list[Finding]:
    findings = []
    all_paths = tracked | texts.keys()
    for pillar in PILLARS:
        prefix = f"modules/{pillar}/"
        readme = f"{prefix}README.md"
        expected_set = "Agent OS Kernel" if pillar in KERNEL_PILLARS else "Engineering Pillar"
        if readme not in texts:
            findings.append(Finding("PILLAR-LAYOUT", readme, "pillar README.md is missing"))
        else:
            targets = {
                posixpath.normpath(posixpath.join(posixpath.dirname(readme), unquote(href).partition("#")[0]))
                for href in links.rendered(texts[readme]).targets
                if not links.SCHEME.match(href)
            }
            if f"identity/{pillar}.svg" not in targets:
                findings.append(Finding("PILLAR-LAYOUT", readme, f"missing identity/{pillar}.svg badge or link"))
            if f"{prefix}adopt/README.md" not in targets:
                findings.append(Finding("PILLAR-LAYOUT", readme, "missing link to adopt/README.md"))
            if expected_set not in texts[readme] or "specification.md" not in targets:
                findings.append(Finding("PILLAR-LAYOUT", readme, f"missing '{expected_set}' set declaration or specification.md link"))
        for rel in ("adopt/README.md", "adopt/general-checklist.md", "adopt/checklist.md"):
            if f"{prefix}{rel}" not in texts:
                findings.append(Finding("PILLAR-LAYOUT", f"{prefix}{rel}", "required adopt file is missing"))
        adopt_readme = f"{prefix}adopt/README.md"
        if adopt_readme in texts and expected_set not in texts[adopt_readme]:
            findings.append(Finding("PILLAR-LAYOUT", adopt_readme, f"missing '{expected_set}' set declaration"))
        if not any(is_project_file(n) and pillar_of(n) == pillar and PurePosixPath(n).name != "README.md" for n in texts):
            findings.append(Finding("PILLAR-LAYOUT", f"{prefix}instructions", "no instruction files found"))
        for path in sorted(p for p in all_paths if p.startswith(prefix)):
            parts = PurePosixPath(path).parts
            if len(parts) > 2 and parts[2] == "adoption":
                findings.append(Finding("PILLAR-LAYOUT", path, "legacy adoption/ directory must live under adopt/"))
            elif parts[-1] in FORBIDDEN_PILLAR_FILES:
                findings.append(Finding("PILLAR-LAYOUT", path, f"forbidden nested repository file {parts[-1]}"))
    return findings


def check_last_changed(texts: dict[str, str]) -> list[Finding]:
    """Each pillar's row names a release in the changelog; tools/last_changed.py keeps the number itself true."""
    released = set(re.findall(r"^## (\d+\.\d+\.\d+)\b", texts["CHANGELOG.md"], re.M))
    labels = last_changed.labels(texts["README.md"])
    return [Finding("PILLAR-CHANGED", "README.md", f"{pillar}: 'Last changed' is {labels.get(pillar, 'missing')}, not a release in CHANGELOG.md")
            for pillar in PILLARS if labels.get(pillar) not in released]


def check(texts: dict[str, str], tracked: set[str] | None = None) -> list[Finding]:
    tracked = tracked_files() if tracked is None else tracked
    return (check_ids(texts) + check_project_files(texts) + check_copies(texts) + check_licences(texts)
            + check_pillar_layout(texts, tracked) + check_last_changed(texts) + check_neutral(texts)
            + check_tracked_links(texts, tracked) + check_code_paths(texts, tracked))


def self_test() -> int:
    clean = read_files()
    real_tracked = tracked_files()
    keystone = "modules/keystone/README.md"
    closing = "modules/concord/instructions/closing-work.md"
    planning = "modules/compass/instructions/planning.md"

    def add(name: str, line: str, base: dict[str, str] | None = None) -> dict[str, str]:
        src = clean if base is None else base
        return {**src, name: f"{src.get(name, '')}\n{line}\n"}

    with_retired_brand = add(
        "README.md",
        "See CORE-RETIRED-TEST.",
        add(UMBRELLA_RULES, "| CORE-RETIRED-TEST | Retired test rule. | 2026-12-13 |"),
    )

    cases: list[tuple[str, dict[str, str]] | tuple[str, dict[str, str], set[str]]] = [
        ("LICENCE-TEXT", {**clean, "LICENSE-CC0": clean["LICENSE-CC0"].replace(
            "revocation, rescission, cancellation", "perpetual estoppel and perpetual operation")}),
        ("LICENCE-TEXT", {**clean, "LICENSE-MIT": clean["LICENSE-MIT"].replace("NONINFRINGEMENT", "INFRINGEMENT")}),
        ("LICENCE-TEXT", {n: s for n, s in clean.items() if n != "LICENSE-MIT"}),
        ("ID-DUP", add(keystone, "- **KEYSTONE-ENGINE** A second definition.")),
        ("ID-RECYCLED", add(keystone, "- **EI-DEV-UI** A retired ID defined again.")),
        ("ID-UNDEF", {**with_retired_brand,
                      UMBRELLA_RULES: with_retired_brand[UMBRELLA_RULES].replace(RETIRED_SECTION, "## Gone")}),
        ("ID-UNDEF", add("README.md", "See KEYSTONE-NOWHERE.")),
        ("ID-UNDEF", {n: DEFINED.sub("", t) for n, t in clean.items()}),
        ("ID-UNCOVERED", add(keystone, "- **KEYSTONE-SYNTHETIC** A new rule.")),
        ("ID-UNCOVERED", add(UMBRELLA_RULES, "- **CORE-SYNTHETIC** A new rule.")),
        ("ID-UNCOVERED", add("modules/invariant/README.md", "| **INVARIANT-SYNTHETIC** In a table | x |")),
        ("ID-UNCOVERED", add("modules/anvil/specification/verification.md", "**ANVIL-SYNTHETIC — New.** x")),
        ("ID-UNCOVERED", add("modules/prism/specification/conformance.md", "**PRISM-SYNTHETIC — New.** x")),
        ("ID-FOREIGN", add(closing, "- Another pillar's rule. [KEYSTONE-ENGINE]")),
        ("ID-PRIORITY", add(planning, "- Already in the tracker file. [COMPASS-TRACKER-STATUS]")),
        ("FILE-LIST", add("modules/folio/instructions/new.md", "# New")),
        ("FILE-LIST", add("modules/folio/instructions/planning.md", "# Same name as Compass's")),
        ("FILE-LIST", add("modules/folio/instructions/reference/orphan.md", "# Orphan tertiary")),
        ("FILE-LIST", add(closing, "Open `reference/orphan.md`.",
                          add("modules/folio/instructions/reference/orphan.md", "# Cross-pillar orphan"))),
        ("FILE-LIST", {n: t for n, t in clean.items() if n != closing}),
        ("COPY-DRIFT", add("modules/folio/adopt/general-checklist.md", "- [ ] A local change.")),
        ("LINK-UNTRACKED", add(closing, "[Wrong case](../README.MD)")),
        ("LINK-UNTRACKED", add(closing, "[Never added](../not-added.md)")),
        ("LINK-RENDER", add(closing, "[Stage 7](Stage 7 - world.md)")),
        ("LINK-RENDER", add(closing, "See [the plan][no-such-label].")),
        ("LINK-RENDER", add(closing, "See [the plan] (../README.md).")),
        ("LINK-RENDER", add(closing, "[Site](https://example.com/a b)")),
        ("ANCHOR", add(closing, "[Heading](../README.md#no-such-heading)")),
        ("ANCHOR", add(closing, "[Here](#no-such-heading-here)")),
        ("LINK-UNTRACKED", add(closing, "| a | b |\n| --- | --- |\n| [In a cell](../missing-cell.md) | x |")),
        ("LINK-UNTRACKED", add(closing, "See [the record][rec].\n\n[rec]: ../missing-reference.md")),
        ("LINK-UNTRACKED", add(closing, '<p><a href="../missing-html.md">In HTML</a></p>')),
        ("LINK-UNTRACKED", add(closing, "![Picture](../missing-picture.svg)")),
        ("PATH-UNTRACKED", add(planning, "Open `reference/not-a-task-file.md`.")),
        ("PATH-UNTRACKED", add(planning, "Open `reference/Tracker.md`.")),
        ("PATH-UNTRACKED", add(keystone, "Run `tools/check-spec.py`.")),
        ("PATH-UNTRACKED", add(closing, "See `../READ-ME.md`.")),
        ("COPY-DRIFT", {n: t for n, t in clean.items() if n != "modules/prism/adopt/general-checklist.md"}),
        ("ID-UNCOVERED", {n: (t.replace("ANVIL-VERSION", "") if n == "modules/anvil/adopt/checklist.md" else t)
                          for n, t in clean.items()}),
        ("PILLAR-CHANGED", {**clean, "README.md": last_changed.ROW.sub(r"\g<1>9.9.9\g<4>", clean["README.md"], count=1)}),
        ("PILLAR-CHANGED", {**clean, "README.md": last_changed.ROW.sub("", clean["README.md"], count=1)}),
        ("NEUTRAL", add("modules/anvil/specification/principles.md", "Use Python here.")),
        ("PILLAR-LAYOUT", {**clean, "modules/prism/README.md": clean["modules/prism/README.md"].replace("prism.svg", "other.svg")}),
        ("PILLAR-LAYOUT", {**clean, "modules/anvil/README.md": clean["modules/anvil/README.md"].replace("adopt/README.md", "../README.md")}),
        ("PILLAR-LAYOUT", {**clean, "modules/concord/README.md": clean["modules/concord/README.md"].replace("Agent OS Kernel", "workflow pillar")}),
        ("PILLAR-LAYOUT", {**clean, "modules/keystone/adopt/README.md": clean["modules/keystone/adopt/README.md"].replace("Engineering Pillar", "pillar")}),
        ("PILLAR-LAYOUT", {n: t for n, t in clean.items() if n != "modules/folio/adopt/checklist.md"}),
        ("PILLAR-LAYOUT", add("modules/anvil/AGENTS.md", "# Stale local AGENTS")),
        ("PILLAR-LAYOUT", add("modules/prism/adoption/README.md", "# Legacy adoption dir")),
        ("PILLAR-LAYOUT", clean, real_tracked | {"modules/anvil/.gitignore"}),
    ]
    if clean_findings := check(clean, real_tracked):
        print("POSITIVE CONTROL FAILED: the unmodified repository has findings")
        for finding in clean_findings:
            print(finding)
        return 2
    if retired_findings := check(with_retired_brand, real_tracked):
        print(f"PRECISION CONTROL FAILED (retired row): {retired_findings[0]}")
        return 2
    # Spans that are not this repository's paths must stay quiet.
    quiet = add(planning, "`try/finally`, `src/App.Core`, `docs/engineering/`, `<dir>/x.md`, "
                          "`reference/tracker.md`, `PROJECT/notes.md`, `.github/copilot-instructions.md`, "
                          "`python tools/check_spec.py`, `../README.md`")
    if noisy := [f for f in check(quiet, real_tracked) if f.code == "PATH-UNTRACKED"]:
        print(f"PRECISION CONTROL FAILED: {noisy[0]}")
        return 2
    # Link syntax in code, task boxes and links outside this repository stay quiet.
    quiet = add(closing, "- [ ] Not ticked\n- [x] Ticked\n\n`[c](no-such.md)` and "
                         "[site](https://example.com/a) [mail](mailto:x@example.com) "
                         "[spaced](<../README.md>) [titled](../README.md \"Title\")\n\n"
                         "```\n[fenced](no-such.md)\n```")
    if noisy := [f for f in check(quiet, real_tracked) if f.code.startswith(("LINK", "ANCHOR"))]:
        print(f"PRECISION CONTROL FAILED: {noisy[0]}")
        return 2
    missed = 0
    for case in cases:
        if len(case) == 3:
            expected, texts, tracked = case
        else:
            expected, texts = case
            tracked = real_tracked
        detected = expected in {f.code for f in check(texts, tracked)}
        missed += not detected
        print(f"negative control {expected:<14} {'detected' if detected else 'NOT DETECTED'}")
    print(f"self-test: {len(cases) - missed}/{len(cases)} seeded faults detected")
    return 2 if missed else 0


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    texts = read_files()
    if not texts:
        print("no Markdown files found")
        return 1
    findings = check(texts)
    for finding in findings:
        print(finding)
    print(f"checked {len(texts)} Markdown files: {len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
