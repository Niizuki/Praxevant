#!/usr/bin/env python3
"""List how a project's installed Praxevant files differ from their sources.

Reference script for checking conformance and starting an update
(adoption/README.md, step 7). It needs a Git clone of Praxevant that holds the
commit the project pinned, the folder the task files were installed in and,
optionally, the main file.

    python compare_installed.py --praxevant ../praxevant --pin 25113c1 \
        --installed docs/engineering --main AGENTS.md [--to origin/main] \
        [--deviations FILE] [--normalize-spelling] [--ignore-placeholders] [--id-coverage]
    python compare_installed.py --praxevant ../praxevant --manifest docs/adoption/praxevant.json \
        [--root .] [--to origin/main] [--ignore-placeholders] ...
    python compare_installed.py --self-test

Each installed file is matched by its path inside the installed folder, such as
reference/tracker.md, to modules/<pillar>/instructions/<same path> at the pin.
The main file is matched to the project template. Both sides are compared by
paragraph, list item, table row and heading, with wrapped lines joined, spaces
and typographic quotes/apostrophes normalized, so a project may wrap prose at
any width or use straight punctuation. Pass --normalize-spelling to also treat
common UK/US spelling variants as equal during line matching (off by default).

For each unit in the source that the installed copy does not hold, the script
prints the file and the text. One holding a placeholder such as `<path>` is
marked "placeholder" when the surrounding static prose matches a line in the
installed copy (or when the unit is purely a placeholder), because filling it in
changes it on purpose; pass --ignore-placeholders to omit those expected matches
so a conforming install can exit 0 while still catching missing or altered
clauses around placeholders. Entries in --deviations ignore blank and `#`-prefixed
comment lines and mark matching lines as "recorded deviation" (which does not
count as a difference): bare entries use whole-word/ID matching only when they
mark a single missing paragraph in that file, whereas `<relpath>:<TEXT>`
(matching a relative task path or `--main` filename, including `#` headings
such as `<relpath>:# Heading`) and `*:<TEXT>` are explicitly scoped and may mark
multiple matching paragraphs in the targeted file(s). Any other line is a gap or
a deviation the record does not list. Installed files with no source are listed
as the project's own, and count as differences unless --deviations lists each as
`<relpath>:own file`, such as `reference/local-checks.md:own file`.

With --manifest, an install manifest as update_installed.py describes, the
main file, installed folder and deviations file come from the manifest, paths
taken from --root, and each installed file is compared with its pillar's
revision there and the main file with the manifest's `revision`, so pillars may
sit at different revisions. Only the manifest's pillars count as sources.
Explicit flags override the manifest; --pin compares every file at that one pin.

Pass --id-coverage to extract Praxevant brand rule IDs per matched file and
report upstream rule IDs absent from the installed copy regardless of prose
rewording (honoring --deviations). With --to, it also lists what was added and
removed upstream between the pin and that revision. Exit codes: 0 no
differences, 1 differences, 2 error, no installed Praxevant file to compare, or
self-test failure.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

TEMPLATE = "adoption/templates/project-instructions.md"
PLACEHOLDER = re.compile(r"`<[^`]*>`")
# A line that starts a new paragraph, list item, table row, heading, quote or fence.
BLOCK_START = re.compile(r"#{1,6}\s|[-*+]\s|\d+[.)]\s|\||>|```")
FENCE = re.compile(r"^(```|~~~).*?^\1", re.M | re.S)
PUNCTUATION = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u00a0": " "})
BRAND_ID = re.compile(
    r"(?<![\w-])((?:CORE|ANVIL|PRISM|KEYSTONE|COMPASS|FOLIO|CONCORD|FOUNDATION|INVARIANT)(?:-[A-Z0-9]+)+)(?![\w-])"
)
_UK_US_WORDS = {
    "acknowledgement": "acknowledgment", "acknowledgements": "acknowledgments", "ageing": "aging",
    "aluminium": "aluminum", "amongst": "among", "analogue": "analog", "analogues": "analogs",
    "armour": "armor", "armoured": "armored", "armours": "armors", "artefact": "artifact",
    "artefacts": "artifacts", "behaviour": "behavior", "behavioural": "behavioral",
    "behaviourial": "behavioral", "behaviours": "behaviors", "burnt": "burned", "calibre": "caliber",
    "cancelled": "canceled", "cancelling": "canceling", "candour": "candor", "catalogue": "catalog",
    "catalogued": "cataloged", "catalogues": "catalogs", "cataloguing": "cataloging",
    "centimetre": "centimeter", "centimetres": "centimeters", "centre": "center", "centred": "centered",
    "centrepiece": "centerpiece", "centres": "centers", "centring": "centering", "channelled": "channeled",
    "channelling": "channeling", "clamour": "clamor", "colour": "color", "coloured": "colored",
    "colourful": "colorful", "colouring": "coloring", "colourless": "colorless", "colours": "colors",
    "defence": "defense", "defences": "defenses", "dialled": "dialed", "dialling": "dialing",
    "dialogue": "dialog", "dialogues": "dialogs", "discolour": "discolor", "doughnut": "donut",
    "dreamt": "dreamed", "enquire": "inquire", "enquired": "inquired", "enquires": "inquires",
    "enquiries": "inquiries", "enquiring": "inquiring", "enquiry": "inquiry", "enrol": "enroll",
    "enrolment": "enrollment", "enrols": "enrolls", "epilogue": "epilog", "favour": "favor",
    "favourable": "favorable", "favoured": "favored", "favouring": "favoring", "favourite": "favorite",
    "favourites": "favorites", "favours": "favors", "fibre": "fiber", "fibres": "fibers",
    "flavour": "flavor", "flavoured": "flavored", "flavouring": "flavoring", "flavours": "flavors",
    "fulfil": "fulfill", "fulfilment": "fulfillment", "fulfils": "fulfills", "gaol": "jail",
    "grey": "gray", "greyed": "grayed", "greying": "graying", "greys": "grays", "greyscale": "grayscale",
    "harbour": "harbor", "harboured": "harbored", "harbouring": "harboring", "harbours": "harbors",
    "honour": "honor", "honourable": "honorable", "honoured": "honored", "honouring": "honoring",
    "honours": "honors", "humour": "humor", "humoured": "humored", "humouring": "humoring",
    "humours": "humors", "instalment": "installment", "instalments": "installments",
    "judgement": "judgment", "judgements": "judgments", "kilometre": "kilometer", "kilometres": "kilometers",
    "labelled": "labeled", "labelling": "labeling", "labour": "labor", "laboured": "labored",
    "labouring": "laboring", "labours": "labors", "leapt": "leaped", "learnt": "learned",
    "licence": "license", "licenced": "licensed", "licences": "licenses", "licencing": "licensing",
    "litre": "liter", "litres": "liters", "lustre": "luster", "manoeuvre": "maneuver",
    "manoeuvred": "maneuvered", "manoeuvres": "maneuvers", "manoeuvring": "maneuvering",
    "meagre": "meager", "metre": "meter", "metres": "meters", "millilitre": "milliliter",
    "millilitres": "milliliters", "millimetre": "millimeter", "millimetres": "millimeters",
    "modelled": "modeled", "modelling": "modeling", "monologue": "monolog", "neighbour": "neighbor",
    "neighbourhood": "neighborhood", "neighbourhoods": "neighborhoods", "neighbouring": "neighboring",
    "neighbours": "neighbors", "odour": "odor", "offence": "offense", "offences": "offenses",
    "plough": "plow", "practise": "practice", "practised": "practiced", "practising": "practicing",
    "pretence": "pretense", "pretences": "pretenses", "programme": "program", "programmes": "programs",
    "prologue": "prolog", "rigour": "rigor", "rumour": "rumor", "rumoured": "rumored",
    "rumours": "rumors", "sabre": "saber", "savour": "savor", "savoured": "savored",
    "savouring": "savoring", "savours": "savors", "sceptic": "skeptic", "sceptical": "skeptical",
    "scepticism": "skepticism", "sceptics": "skeptics", "sceptre": "scepter", "signalled": "signaled",
    "signalling": "signaling", "skilful": "skillful", "smelt": "smelled", "sombre": "somber",
    "spectre": "specter", "spelt": "spelled", "spilt": "spilled", "spoilt": "spoiled",
    "storey": "story", "storeys": "stories", "theatre": "theater", "theatres": "theaters",
    "travelled": "traveled", "travelling": "traveling", "tunnelled": "tunneled",
    "tunnelling": "tunneling", "tyre": "tire", "tyres": "tires", "unfavourable": "unfavorable",
    "valour": "valor", "vapour": "vapor", "vapours": "vapors", "vigour": "vigor",
    "whilst": "while", "wilful": "willful",
}
_ISE_STEMS = (
    "apolog|author|bapt|canonical|capital|categor|central|character|colon|computer|conceptual|"
    "container|contextual|critic|crystall|custom|decentral|democrat|deserial|digital|dramat|"
    "econom|emphas|energ|eulog|external|familiar|fantas|fertil|final|formal|fossil|fratern|"
    "general|global|harmon|hospital|human|hybrid|hypothes|ideal|immortal|immun|initial|"
    "institutional|internal|international|ion|item|jeopard|legal|local|magnet|material|maxim|"
    "mechan|memor|metaphor|militar|miniatur|minim|mobil|modern|modular|moistur|monet|monopol|"
    "moral|national|natural|neutral|normal|optim|organ|parallel|parameter|parametr|particular|"
    "patron|penal|personal|philosoph|plagiar|plural|polar|popular|pressur|priorit|privat|"
    "public|random|rational|real|recogn|regular|reinitial|reorgan|revolution|sanit|satir|"
    "scrutin|securit|sensit|serial|signal|social|special|stabil|standard|steril|stigmat|"
    "subsid|summar|symbol|sympath|synchron|synthes|systemat|terror|theor|token|traumat|trivial|"
    "tyrann|unauthor|underutil|union|urban|util|vapor|vector|verbal|victim|visual|vital|vocal|"
    "vulgar"
)
_ISE_PATTERN = re.compile(rf"\b({_ISE_STEMS})is(e|ed|es|ing|er|ers|ation|ations|able|ability|ably)\b", re.I)
_YSE_PATTERN = re.compile(r"\b(analy|cataly|paraly)s(e|ed|es|ing|er|ers)\b", re.I)
_WORD_PATTERN = re.compile(r"\b[A-Za-z]+\b")


def git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if done.returncode:
        raise SystemExit(f"git {' '.join(args)}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout.decode("utf-8")


def _match_case(sample: str, replacement: str) -> str:
    if sample.isupper():
        return replacement.upper()
    if sample and sample[0].isupper():
        return replacement[0].upper() + replacement[1:]
    return replacement


def normalize_spelling_text(text: str) -> str:
    """Map common UK spellings in prose to US forms for comparison."""
    def sub_word(match: re.Match[str]) -> str:
        word = match.group(0)
        mapped = _UK_US_WORDS.get(word.lower())
        return _match_case(word, mapped) if mapped else word

    def sub_ise(match: re.Match[str]) -> str:
        z = "Z" if match.group(0)[len(match.group(1)) + 1].isupper() else "z"
        return f"{match.group(1)}i{z}{match.group(2)}"

    def sub_yse(match: re.Match[str]) -> str:
        z = "Z" if match.group(0)[len(match.group(1))].isupper() else "z"
        return f"{match.group(1)}{z}{match.group(2)}"

    out = _WORD_PATTERN.sub(sub_word, text)
    out = _ISE_PATTERN.sub(sub_ise, out)
    return _YSE_PATTERN.sub(sub_yse, out)


def lines_of(text: str) -> list[str]:
    """Paragraphs, list items, table rows and headings, each as one line with its spaces normalized.

    A project may wrap prose at any width, so lines that continue a paragraph or a
    list item are joined to it before comparing. Typographic quotes, apostrophes
    and non-breaking spaces normalize to ASCII punctuation and spaces.
    """
    units: list[str] = []
    current: list[str] = []
    for raw in text.translate(PUNCTUATION).splitlines():
        line = " ".join(raw.split())
        if not line or BLOCK_START.match(line):
            if current:
                units.append(" ".join(current))
            current = [line] if line else []
            if line.startswith(("#", "|", "```")):
                units.append(line)
                current = []
        else:
            current.append(line)
    if current:
        units.append(" ".join(current))
    return units


def marked(line: str, text: str) -> bool:
    """Whether the text occurs in the line as a whole word or ID, so FOUNDATION-TEMP does not mark FOUNDATION-TEMPLATE."""
    return re.search(r"(?<![\w-])" + re.escape(text) + r"(?![\w-])", line) is not None


def ids_of(text: str) -> list[str]:
    """Return unique Praxevant brand rule IDs in first-seen order outside fenced code blocks."""
    return list(dict.fromkeys(BRAND_ID.findall(FENCE.sub("", text))))


def sources(repo: Path, rev: str, installed: Path, main: Path | None,
            pins: dict[str, str] | None = None) -> tuple[dict[Path, tuple[str, str]], list[Path]]:
    """Map each installed file to its source path and revision; list those with none.

    Without pins every source is taken at rev. With pins, a manifest's pillars,
    only those pillars' files count, each at its pillar's revision; the main file
    stays at rev.
    """
    by_rel: dict[str, list[tuple[str, str]]] = {}
    for pillar, at in (pins or {"*": rev}).items():
        prefix = "modules/" if pins is None else f"modules/{pillar}/instructions/"
        for name in git(repo, "ls-tree", "-r", "--name-only", at, "--", prefix).splitlines():
            parts = name.split("/")
            if len(parts) > 3 and parts[0] == "modules" and parts[2] == "instructions":
                by_rel.setdefault("/".join(parts[3:]), []).append((name, at))
    matched: dict[Path, tuple[str, str]] = {}
    own: list[Path] = []
    for path in sorted(installed.rglob("*.md")):
        found = by_rel.get(path.relative_to(installed).as_posix(), [])
        if len(found) == 1:
            matched[path] = found[0]
        else:
            own.append(path)
    if main is not None:
        matched[main] = (TEMPLATE, rev)
    return matched, own


def matches_placeholder_template(upstream_norm: str, have_norms: set[str]) -> bool:
    """Whether a placeholder-bearing line's static text matches an installed line, or is purely a placeholder."""
    if PLACEHOLDER.fullmatch(upstream_norm):
        return True
    parts = PLACEHOLDER.split(upstream_norm)
    if len(parts) <= 1:
        return False
    pattern = re.compile("^" + ".+".join(re.escape(part) for part in parts) + "$")
    return any(pattern.match(have) for have in have_norms)


def parse_deviations(deviations: list[str], rels: set[str]) -> list[tuple[str | None, str]]:
    parsed: list[tuple[str | None, str]] = []
    for raw in deviations:
        # The report prints a line as lines_of normalizes it, so an entry copied from the source is normalized too.
        entry = " ".join(raw.translate(PUNCTUATION).split())
        if not entry or entry.startswith("#"):
            continue
        scope, sep, rest = entry.partition(":")
        stripped = rest.strip()
        if sep and stripped and (
            scope == "*" or scope in rels or (scope.endswith(".md") and not any(c.isspace() for c in scope))
        ):
            parsed.append((scope, stripped))
        else:
            parsed.append((None, entry))
    return parsed


def compare(repo: Path, pin: str, installed: Path, main: Path | None, to: str | None,
            deviations: list[str], *, normalize_spelling: bool = False,
            ignore_placeholders: bool = False, id_coverage: bool = False,
            pins: dict[str, str] | None = None) -> list[str]:
    matched, own = sources(repo, pin, installed, main, pins)
    if all(path == main for path in matched):
        raise ValueError(f"{installed} holds no installed Praxevant file, so nothing was compared")
    rel_of = {
        path: (main.name if path == main else path.relative_to(installed).as_posix())
        for path in matched
    }
    parsed_devs = parse_deviations(deviations, set(rel_of.values()))
    norm_fn = normalize_spelling_text if normalize_spelling else (lambda s: s)

    report = []
    for pillar in pins or {}:
        if not any(source.startswith(f"modules/{pillar}/") for source, _ in matched.values()):
            report.append(f"pillar {pillar}: no installed file found")
    for path in own:
        # A project's own instruction file, such as a map of rules to local checks, is
        # recorded with a deviation entry `<relpath>:own file`.
        rel = path.relative_to(installed).as_posix() if path.is_relative_to(installed) else path.name
        if (rel, "own file") in parse_deviations(deviations, {rel}):
            report.append(f"{path.as_posix()}: recorded deviation: own file")
        else:
            report.append(f"own file, no source: {path.as_posix()}")
    for path, (source, at) in matched.items():
        rel = rel_of[path]
        bare_devs = [text for scope, text in parsed_devs if scope is None]
        scoped_devs = [text for scope, text in parsed_devs if scope == "*" or scope == rel]
        upstream_text = git(repo, "show", f"{at}:{source}")
        have_text = path.read_text(encoding="utf-8")

        if id_coverage:
            have_ids = set(ids_of(have_text))
            missing_ids = [rid for rid in ids_of(upstream_text) if rid not in have_ids]
            applicable = bare_devs + scoped_devs
            for rid in missing_ids:
                if any(marked(rid, text) or marked(text, rid) for text in applicable):
                    report.append(f"{path.as_posix()}: recorded deviation: {rid}")
                else:
                    report.append(f"{path.as_posix()}: missing id: {rid}")
            if to is not None:
                old_ids = ids_of(upstream_text)
                listed = git(repo, "ls-tree", "--name-only", to, "--", source).strip()
                new_ids = ids_of(git(repo, "show", f"{to}:{source}")) if listed else []
                old_set, new_set = set(old_ids), set(new_ids)
                for rid in [i for i in old_ids if i not in new_set]:
                    report.append(f"{path.as_posix()}: removed upstream id: {rid}")
                for rid in [i for i in new_ids if i not in old_set]:
                    report.append(f"{path.as_posix()}: added upstream id: {rid}")
            continue

        have_keys = {norm_fn(line) for line in lines_of(have_text)}
        missing = [line for line in lines_of(upstream_text) if norm_fn(line) not in have_keys]
        # A bare deviation marks a paragraph only when it marks no other missing one in
        # the file, so a rule ID on several rows cannot hide a gap; scoped deviations override per entry.
        marks = {text: [line for line in missing if marked(line, text)] for text in bare_devs}
        for line in missing:
            if any(lines == [line] for lines in marks.values()) or any(marked(line, text) for text in scoped_devs):
                kind = "recorded deviation"
            elif PLACEHOLDER.search(line) and matches_placeholder_template(norm_fn(line), have_keys):
                if ignore_placeholders:
                    continue
                kind = "placeholder"
            else:
                kind = "missing or changed"
            report.append(f"{path.as_posix()}: {kind}: {line}")
        if to is not None:
            old = lines_of(upstream_text)
            listed = git(repo, "ls-tree", "--name-only", to, "--", source).strip()
            new = lines_of(git(repo, "show", f"{to}:{source}")) if listed else []
            old_keys = {norm_fn(l) for l in old}
            new_keys = {norm_fn(l) for l in new}
            for line in [l for l in old if norm_fn(l) not in new_keys]:
                report.append(f"{path.as_posix()}: removed upstream: {line}")
            for line in [l for l in new if norm_fn(l) not in old_keys]:
                report.append(f"{path.as_posix()}: added upstream: {line}")
    return report


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        repo, project = root / "praxevant", root / "project"

        def write(path: Path, text: str) -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

        def commit(message: str) -> str:
            git(repo, "add", "-A")
            git(repo, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", message)
            return git(repo, "rev-parse", "HEAD").strip()

        repo.mkdir()
        git(repo, "init", "-q")
        wrapped = "A long rule that the project wraps over two lines. [ONE-WRAP]\n"
        listed = "- A list item, wrapped too.\n"
        write(repo / "modules/one/instructions/work.md", "# Work\n\nKeep this line.\n\nDrop this line.\n\n"
              + wrapped + "\n" + listed + "- Our own wording. [ONE-OWN]\n\nThe plan is in `<path>`.\n")
        write(repo / "modules/two/instructions/reference/tracker.md", "# Tracker\n\nUse the tracker.\n")
        write(repo / TEMPLATE, "# Main\n\nA primary rule.\n\nAnother primary rule.\n")
        pin = commit("pin")
        write(repo / "modules/one/instructions/work.md", "# Work\n\nKeep this line.\n\nA new upstream rule.\n\n"
              + wrapped + "\n" + listed + "- Our own wording. [ONE-OWN]\n\nThe plan is in `<path>`.\n")
        later = commit("later")

        write(project / "docs/work.md", "# Work\n\nKeep this line.\n\nA long rule that the project wraps\nover two"
              " lines. [ONE-WRAP]\n\n- A list item,\n  wrapped too.\n- The project's wording. [ONE-OWN]\n\n"
              "The plan is in `docs/plan.md`.\n")
        write(project / "docs/reference/tracker.md", "# Tracker\n\nUse the tracker.\n")
        write(project / "docs/local.md", "# Our own file\n")
        write(project / "AGENTS.md", "# Main\n\nA primary rule.\n")

        report = compare(repo, pin, project / "docs", project / "AGENTS.md", later, ["ONE-OWN"])
        # A project's own instruction file, listed as such, is a recorded deviation, not a difference.
        own_listed = compare(repo, pin, project / "docs", None, None, ["ONE-OWN", "local.md:own file"])
        # A deviation's ID matches whole IDs only: ONE does not mark a paragraph tagged ONE-WRAP.
        write(project / "twice/work.md", "# Work\n\nKeep this line.\n\nDrop this line.\n\n"
              "- A list item, wrapped too.\n- Our own wording. [ONE-OWN]\n\nThe plan is in `<path>`.\n")
        twice = compare(repo, pin, project / "twice", None, None, ["ONE"])
        # One ID marking two missing paragraphs cannot tell the recorded one from a gap.
        write(repo / "modules/one/instructions/pair.md", "# Pair\n\n- First rule. [ONE-PAIR]\n- Second rule. [ONE-PAIR]\n")
        write(repo / "modules/one/instructions/other.md", "# Other\n\n- Third rule. [ONE-PAIR]\n")
        pair_pin = commit("pair")
        write(project / "pair/pair.md", "# Pair\n\n- Our first rule. [ONE-PAIR]\n")
        pair = compare(repo, pair_pin, project / "pair", None, None, ["ONE-PAIR"])

        # Typographic quotes/apostrophes and NBSP normalize to ASCII punctuation/spaces.
        write(repo / "modules/one/instructions/punct.md", "# Punct\n\nDon\u2019t say \u201chello\u201d\u00a0now.\n")
        punct_pin = commit("punct")
        write(project / "punct/punct.md", "# Punct\n\nDon't say \"hello\" now.\n")
        punct = compare(repo, punct_pin, project / "punct", None, None, [])
        # A deviation may be copied from the source, with the typography and spacing it has there.
        write(project / "punct-dev/punct.md", "# Punct\n")
        punct_dev = compare(repo, punct_pin, project / "punct-dev", None, None,
                            ["punct.md:Don\u2019t say  \u201chello\u201d\u00a0now."])

        # Scoped deviations allow multi-paragraph matches and target relpath/main or wildcard *.
        write(project / "scoped/pair.md", "# Pair\n\n- Our first rule. [ONE-PAIR]\n")
        write(project / "scoped/other.md", "# Other\n\n- Our third rule.\n")
        write(project / "scoped-main/AGENTS.md", "# Main\n\nA primary rule.\n")
        write(project / "scoped-main/docs/pair.md", "# Pair\n\n- First rule. [ONE-PAIR]\n- Second rule. [ONE-PAIR]\n")
        scoped_file = compare(repo, pair_pin, project / "scoped", None, None, ["pair.md:ONE-PAIR"])
        scoped_all = compare(repo, pair_pin, project / "scoped", None, None, ["*:ONE-PAIR"])
        scoped_main = compare(repo, pair_pin, project / "scoped-main/docs", project / "scoped-main/AGENTS.md",
                              None, ["AGENTS.md:Another primary rule."])

        def run_cli(installed: Path, dev_lines: list[str], *extra: str, cli_pin: str,
                    encoding: str | None = None) -> tuple[int, str]:
            dev_arg: list[str] = []
            if dev_lines:
                dev_file = root / "devs.txt"
                write(dev_file, "\n".join(dev_lines) + "\n")
                dev_arg = ["--deviations", str(dev_file)]
            cmd = [sys.executable, str(Path(__file__).resolve()), "--praxevant", str(repo),
                   "--pin", cli_pin, "--installed", str(installed), *dev_arg, *extra]
            env = None if encoding is None else {**os.environ, "PYTHONIOENCODING": encoding}
            done = subprocess.run(cmd, capture_output=True, text=True, env=env)
            return done.returncode, done.stdout + done.stderr

        # A folder that is missing, empty or holds nothing of Praxevant's is an error, not a clean result.
        (project / "empty").mkdir(parents=True)
        nothing = [run_cli(project / name, [], cli_pin=pin) for name in ("absent", "empty")]
        write(project / "only-own/notes.md", "# Notes\n")
        nothing.append(run_cli(project / "only-own", ["notes.md:own file"], cli_pin=pin))

        # Optional UK/US spelling normalization stays off by default.
        write(repo / "modules/one/instructions/spell.md",
              "# Spell\n\nCheck behavior, color, customize and center.\n")
        spell_pin = commit("spell")
        write(project / "spell/spell.md", "# Spell\n\nCheck behaviour, colour, customise and centre.\n")
        spell_default_rc, spell_default_out = run_cli(project / "spell", [], cli_pin=spell_pin)
        spell_norm_rc, spell_norm_out = run_cli(project / "spell", [], "--normalize-spelling", cli_pin=spell_pin)

        # A difference holding a character the output's encoding lacks, as Windows' cp1252 lacks
        # U+2260, is still printed, escaped, rather than ending the run part-way through the report.
        write(repo / "modules/one/instructions/sign.md", "# Sign\n\nKeep a \u2260 b in the rule.\n")
        sign_pin = commit("sign")
        write(project / "sign/sign.md", "# Sign\n")
        sign_rc, sign_out = run_cli(project / "sign", [], cli_pin=sign_pin, encoding="cp1252")

        # --id-coverage checks brand rule IDs per file regardless of prose rewording and honors deviations.
        write(repo / "modules/one/instructions/rules.md",
              "# Rules\n\n- Keep wording concise with UTF-8. [CONCORD-KEEP]\n"
              "- Report gaps early. [CONCORD-GAP]\n- Record overrides. [CONCORD-OVERRIDE]\n")
        cov_pin = commit("cov")
        write(repo / "modules/one/instructions/rules.md",
              "# Rules\n\n- Keep wording concise with UTF-8. [CONCORD-KEEP]\n"
              "- Record overrides. [CONCORD-OVERRIDE]\n- Check new delta. [CONCORD-ADDED]\n")
        cov_later = commit("cov-later")
        write(project / "cov/rules.md", "# Rules\n\n- Reworded locally for our repo. [CONCORD-KEEP]\n")
        cov_rc, cov_out = run_cli(project / "cov", ["rules.md:CONCORD-OVERRIDE"], "--id-coverage", cli_pin=cov_pin)
        cov_ok_rc, cov_ok_out = run_cli(
            project / "cov", ["*:CONCORD-GAP", "rules.md:CONCORD-OVERRIDE"], "--id-coverage", cli_pin=cov_pin
        )
        cov_to_rc, cov_to_out = run_cli(
            project / "cov", ["*:CONCORD-GAP", "rules.md:CONCORD-OVERRIDE"],
            "--id-coverage", "--to", cov_later, cli_pin=cov_pin,
        )

        # --ignore-placeholders matches static prose around filled <placeholder> slots while allowing pure placeholders.
        write(repo / "modules/one/instructions/place.md",
              "# Place\n\n`<Remove when installing: note>`\n\n"
              "The plan is in `<path>`.\n\nThe branch is `<branch>`. Run full checks.\n\nKeep this.\n")
        place_pin = commit("place")
        write(project / "place-ok/place.md",
              "# Place\n\nThe plan is in [the plan](docs/plan.md).\n\n"
              "The branch is `main`. Run full checks.\n\nKeep this.\n")
        write(project / "place-bad/place.md",
              "# Place\n\nThe plan is in [the plan](docs/plan.md).\n\n"
              "The branch is `main`. Skip checks.\n")
        write(project / "place-dropped/place.md",
              "# Place\n\nThe plan is in [the plan](docs/plan.md).\n\nKeep this.\n")
        place_default_rc, place_default_out = run_cli(project / "place-ok", [], cli_pin=place_pin)
        place_ign_ok_rc, place_ign_ok_out = run_cli(
            project / "place-ok", [], "--ignore-placeholders", cli_pin=place_pin
        )
        place_ign_bad_rc, place_ign_bad_out = run_cli(
            project / "place-bad", [], "--ignore-placeholders", cli_pin=place_pin
        )
        place_ign_drop_rc, place_ign_drop_out = run_cli(
            project / "place-dropped", [], "--ignore-placeholders", cli_pin=place_pin
        )

        # --deviations ignores blank and # comment lines; use <relpath>:# ... to deviate on headings.
        write(repo / "modules/one/instructions/headings.md",
              "# Title\n\n## Optional section\n\n## Unrelated section\n")
        headings_pin = commit("headings")
        write(project / "headings/headings.md", "# Title\n")
        dev_comment_lines = [
            "# Rationale: Optional section does not apply.",
            "",
            "   # Unrelated section",
            "headings.md:## Optional section",
        ]
        dev_comments_rc, dev_comments_out = run_cli(
            project / "headings", dev_comment_lines, cli_pin=headings_pin
        )
        parsed_with_comments = parse_deviations(dev_comment_lines, {"headings.md"})

        # --manifest compares each installed file at its own pillar's revision and the main file at `revision`.
        write(repo / "modules/mixa/instructions/a.md", "# A\n\nA first.\n")
        write(repo / "modules/mixb/instructions/b.md", "# B\n\nB first.\n")
        mix_old = commit("mix-old")
        write(repo / "modules/mixa/instructions/a.md", "# A\n\nA second.\n")
        write(repo / "modules/mixb/instructions/b.md", "# B\n\nB second.\n")
        # The template changes too, so a main file compared at a pillar's revision shows a difference.
        write(repo / TEMPLATE, "# Main\n\nA primary rule.\n\nAnother primary rule.\n\nA later primary rule.\n")
        mix_new = commit("mix-new")

        def mixed(name: str, a: str, main_text: str, devs: str | None = None) -> Path:
            where = root / name
            write(where / "docs/a.md", a)
            write(where / "docs/b.md", "# B\n\nB first.\n")
            write(where / "AGENTS.md", main_text)
            if devs is not None:
                write(where / "docs/adoption/devs.txt", devs)
            write(where / "docs/adoption/praxevant.json", json.dumps({
                "schema": 1, "source": "https://example.invalid/praxevant", "main": "AGENTS.md",
                "installed": "docs", "deviations": None if devs is None else "docs/adoption/devs.txt",
                "revision": mix_old, "pillars": {"mixa": mix_new, "mixb": mix_old}, "copies": {}}))
            return where

        def run_manifest(where: Path, *extra: str) -> tuple[int, str]:
            cmd = [sys.executable, str(Path(__file__).resolve()), "--praxevant", str(repo),
                   "--manifest", "docs/adoption/praxevant.json", "--root", str(where), *extra]
            done = subprocess.run(cmd, capture_output=True, text=True)
            return done.returncode, done.stdout + done.stderr

        full_main = "# Main\n\nA primary rule.\n\nAnother primary rule.\n"
        mix_ok_rc, mix_ok_out = run_manifest(mixed("mix-ok", "# A\n\nA second.\n", full_main))
        mix_stale_rc, mix_stale_out = run_manifest(mixed("mix-stale", "# A\n\nA first.\n", full_main))
        mix_main_rc, mix_main_out = run_manifest(mixed("mix-main", "# A\n\nA second.\n", "# Main\n\nA primary rule.\n"))
        mix_pin_rc, mix_pin_out = run_manifest(root / "mix-ok", "--pin", mix_new)
        mix_dev_rc, mix_dev_out = run_manifest(mixed("mix-dev", "# A\n", full_main, "a.md:A second.\n"))

        (mixed("mix-gone", "# A\n\nA second.\n", full_main) / "docs/b.md").unlink()
        mix_gone_rc, mix_gone_out = run_manifest(root / "mix-gone")

        expected = {
            "ID matched whole": any("missing or changed" in r and "ONE-WRAP" in r for r in twice),
            "shared ID not a deviation": sum("missing or changed" in r for r in pair) == 2,
            "wrapped paragraph quiet": not any("ONE-WRAP" in r or "A list item" in r for r in report),
            "recorded deviation marked": any(r.endswith("docs/work.md: recorded deviation: - Our own wording. [ONE-OWN]")
                                             for r in report),
            "dropped line": any(r.endswith("docs/work.md: missing or changed: Drop this line.") for r in report),
            "filled placeholder": any(r.endswith("docs/work.md: placeholder: The plan is in `<path>`.") for r in report),
            "own file": any(r.endswith("own file, no source: " + (project / "docs/local.md").as_posix()) for r in report),
            "own file listed": (any(r.endswith((project / "docs/local.md").as_posix() + ": recorded deviation: own file")
                                    for r in own_listed)
                                and not any("own file, no source" in r for r in own_listed)),
            "removed upstream": any(r.endswith("docs/work.md: removed upstream: Drop this line.") for r in report),
            "added upstream": any(r.endswith("docs/work.md: added upstream: A new upstream rule.") for r in report),
            "nested file matched": not any("tracker.md" in r for r in report),
            "main file compared": any(r.endswith("AGENTS.md: missing or changed: Another primary rule.") for r in report),
            "kept lines quiet": not any("Keep this line." in r or "A primary rule." in r for r in report),
            "typographic punctuation normalized": not punct,
            "typographic deviation matches": (len(punct_dev) == 1 and "recorded deviation:" in punct_dev[0]),
            "scoped file matches multi": sum("pair.md: recorded deviation:" in r for r in scoped_file) == 2,
            "scoped file spares other": any("other.md: missing or changed: - Third rule. [ONE-PAIR]" in r
                                            for r in scoped_file),
            "wildcard scope matches all": (sum(": recorded deviation:" in r for r in scoped_all) == 3
                                           and not any("missing or changed" in r for r in scoped_all)),
            "main file scoped": any(r.endswith("AGENTS.md: recorded deviation: Another primary rule.")
                                    for r in scoped_main),
            "spelling diff by default": (spell_default_rc == 1
                                         and "missing or changed: Check behavior" in spell_default_out),
            "normalize spelling quiet": spell_norm_rc == 0 and "0 difference(s)" in spell_norm_out,
            "id-coverage missing gap": cov_rc == 1 and "rules.md: missing id: CONCORD-GAP" in cov_out,
            "id-coverage ignores prose": ("CONCORD-KEEP" not in cov_out and "UTF-8" not in cov_out
                                          and "1 difference(s)" in cov_out),
            "id-coverage deviation": ("rules.md: recorded deviation: CONCORD-OVERRIDE" in cov_out
                                      and "1 difference(s), 1 recorded deviation(s)" in cov_out),
            "id-coverage all deviated": cov_ok_rc == 0 and "0 difference(s), 2 recorded deviation(s)" in cov_ok_out,
            "id-coverage to delta": (cov_to_rc == 1
                                     and "rules.md: removed upstream id: CONCORD-GAP" in cov_to_out
                                     and "rules.md: added upstream id: CONCORD-ADDED" in cov_to_out),
            "placeholder shown by default": (place_default_rc == 1
                                             and "placeholder: `<Remove when installing: note>`" in place_default_out
                                             and "placeholder: The plan is in `<path>`." in place_default_out
                                             and "placeholder: The branch is `<branch>`. Run full checks." in place_default_out),
            "ignore-placeholders exits 0": (place_ign_ok_rc == 0
                                            and "placeholder:" not in place_ign_ok_out
                                            and "0 difference(s)" in place_ign_ok_out),
            "ignore-placeholders catches changed prose": (
                place_ign_bad_rc == 1
                and "placeholder:" not in place_ign_bad_out
                and "missing or changed: The branch is `<branch>`. Run full checks." in place_ign_bad_out
                and "missing or changed: Keep this." in place_ign_bad_out
            ),
            "ignore-placeholders catches dropped line": (
                place_ign_drop_rc == 1
                and "placeholder:" not in place_ign_drop_out
                and "missing or changed: The branch is `<branch>`. Run full checks." in place_ign_drop_out
            ),
            "narrow output encoding": (sign_rc == 1 and "Traceback" not in sign_out
                                       and "sign.md: missing or changed: Keep a \\u2260 b in the rule." in sign_out
                                       and "1 difference(s)" in sign_out),
            "deviations ignore hash comments": (
                parsed_with_comments == [("headings.md", "## Optional section")]
                and dev_comments_rc == 1
                and "headings.md: recorded deviation: ## Optional section" in dev_comments_out
                and "headings.md: missing or changed: ## Unrelated section" in dev_comments_out
            ),
            "manifest mixed pins conform": mix_ok_rc == 0 and "0 difference(s)" in mix_ok_out,
            "manifest pin per pillar": (mix_stale_rc == 1 and "a.md: missing or changed: A second." in mix_stale_out
                                        and "b.md" not in mix_stale_out),
            "manifest main at revision": (mix_main_rc == 1
                                          and "AGENTS.md: missing or changed: Another primary rule." in mix_main_out),
            "pin overrides manifest": mix_pin_rc == 1 and "b.md: missing or changed: B second." in mix_pin_out,
            "nothing read is an error": all(rc == 2 and "holds no installed Praxevant file" in out for rc, out in nothing),
            "manifest pillar without files": (mix_gone_rc == 1
                                              and "pillar mixb: no installed file found" in mix_gone_out),
            "manifest deviations": mix_dev_rc == 0 and "0 difference(s), 1 recorded deviation(s)" in mix_dev_out,
        }
        write(project / "clean/reference/tracker.md", "# Tracker\n\nUse the tracker.\n")
        clean = compare(repo, pin, project / "clean", None, None, [])
    failed = [name for name, ok in expected.items() if not ok]
    if clean:
        failed.append("identical copy reported a difference")
    for name in failed:
        print(f"FAILED: {name}")
    print(f"self-test {'failed' if failed else 'passed'}: {len(expected) + 1 - len(failed)}/{len(expected) + 1} cases")
    return 2 if failed else 0


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--praxevant", type=Path, required=True, help="a Git clone of Praxevant")
    parser.add_argument("--pin", help="the commit the project pinned (required without --manifest)")
    parser.add_argument("--installed", type=Path, help="the folder the task files are in (required without --manifest)")
    parser.add_argument("--main", type=Path, help="the main file, compared with the project template")
    parser.add_argument("--to", help="a later revision, to list what changed upstream since the pin")
    parser.add_argument("--deviations", type=Path,
                        help="a file of texts (bare, `<relpath>:<TEXT>`, or `*:<TEXT>`), one per line; blank and `#` comment lines are ignored")
    parser.add_argument("--normalize-spelling", action="store_true",
                        help="treat common UK/US spelling variants as equal during line matching")
    parser.add_argument("--ignore-placeholders", action="store_true",
                        help="omit expected filled `<placeholder>` differences whose surrounding static text still matches so conforming installs can exit 0")
    parser.add_argument("--id-coverage", action="store_true",
                        help="check per-file brand rule ID coverage instead of paragraph text matching")
    parser.add_argument("--manifest", type=Path,
                        help="an install manifest (see update_installed.py): compare each pillar's files at its "
                             "revision and the main file at `revision`; explicit flags override its values")
    parser.add_argument("--root", type=Path, default=Path("."),
                        help="the project root that --manifest and the paths in it are relative to (default .)")
    args = parser.parse_args()
    pins = None
    if args.manifest is not None:
        manifest_path = args.manifest if args.manifest.is_absolute() else args.root / args.manifest
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            parser.error(f"cannot read the manifest {manifest_path}: {error}")
        if not isinstance(manifest, dict) or manifest.get("schema") != 1:
            parser.error(f"{manifest_path}: not an install manifest with schema 1")

        def from_root(key: str) -> Path | None:
            value = manifest.get(key)
            return None if value is None else (Path(value) if Path(value).is_absolute() else args.root / value)

        if args.pin is None:
            args.pin, pins = manifest.get("revision"), manifest.get("pillars") or {}
        args.installed = args.installed or from_root("installed")
        args.main = args.main or from_root("main")
        args.deviations = args.deviations or from_root("deviations")
    if args.pin is None or args.installed is None:
        parser.error("--pin and --installed are required without --manifest")
    deviations = []
    if args.deviations is not None:
        deviations = [
            s
            for line in args.deviations.read_text(encoding="utf-8").splitlines()
            for s in (line.strip(),)
            if s and not s.startswith("#")
        ]
    try:
        report = compare(
            args.praxevant, args.pin, args.installed, args.main, args.to, deviations,
            normalize_spelling=args.normalize_spelling, ignore_placeholders=args.ignore_placeholders,
            id_coverage=args.id_coverage, pins=pins,
        )
    except ValueError as error:
        print(f"compare_installed.py: {error}", file=sys.stderr)
        return 2
    # Instruction files hold characters a console or pipe may not, such as Windows' cp1252;
    # escape those rather than stop part-way through the report.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    for line in report:
        print(line)
    differences = [line for line in report if ": recorded deviation: " not in line]
    print(f"{len(differences)} difference(s), {len(report) - len(differences)} recorded deviation(s)")
    return 1 if differences else 0


if __name__ == "__main__":
    sys.exit(main())
