#!/usr/bin/env python3
"""Update a project's installed Praxevant files to a later revision, applying what applies cleanly.

Reference script for updating an adoption (adoption/README.md). It needs a Git
clone of Praxevant holding both the revisions the project is pinned to and the
target, and an install manifest that the project keeps, conventionally
docs/adoption/praxevant.json:

    {
      "schema": 1,
      "source": "https://github.com/Niizuki/Praxevant",
      "main": "AGENTS.md",
      "installed": "docs/engineering",
      "deviations": "docs/adoption/deviations.txt",
      "revision": "v0.2.1",
      "pillars": {"concord": "v0.2.1", "invariant": "v0.2.1", "anvil": "v0.2.0"},
      "copies": {"docs/adoption/list_instruction_reads.py": "modules/invariant/tools/list_instruction_reads.py"}
    }

`revision` is the revision the main file was last synced to (its project
template and adoption/owner-settings.md); `pillars` names every adopted pillar
with the revision its installed files were last synced to; a revision is
anything the clone resolves, a tag or a commit. `deviations` may be null.
`copies` maps a copied helper script in the project to its upstream path. A
pillar's files are the installed files whose source is
modules/<pillar>/instructions/<path inside the installed folder>.

    python update_installed.py init --praxevant ../praxevant --main AGENTS.md \
        --installed docs/engineering --revision <rev> [--deviations FILE] \
        [--copy PROJECT_PATH=UPSTREAM_PATH ...] [--output docs/adoption/praxevant.json] [--force]
    python update_installed.py plan --praxevant ../praxevant --to <rev> \
        [--manifest docs/adoption/praxevant.json] [--pillars a,b] [--main | --no-main]
    python update_installed.py apply --praxevant ../praxevant --to <rev> \
        [--manifest docs/adoption/praxevant.json] [--pillars a,b] [--main | --no-main] \
        [--record FILE [--force]]
    python update_installed.py --self-test

Every command takes --root DIR, the project's repository root (default the
current directory). Relative paths in the manifest and in --manifest, --output,
--record, --main, --installed, --deviations and --copy are taken from it.

A manifest may come with a project someone else wrote, so every path in it has to
stay inside the project, with `..` and links followed. One that leads outside
stops the run with exit code 2 before anything is written, and init refuses to
record it. --manifest, --output and --record are the caller's own and may name
a place elsewhere, but not reach one through a link inside the project.

init writes a manifest for an existing adoption pinned at --revision, recorded
as a tag when it is one and otherwise as its full commit, to --output or else
--manifest: it detects the adopted pillars from the installed
files' sources at that revision, and, without --copy, the copied helper scripts:
files named like an upstream modules/*/tools/*.py, in the manifest's folder or
equal to the upstream file apart from line endings anywhere in the project's Git
files. It names any other file with such a name, which may be a changed copy.
It refuses to overwrite a manifest without --force.

plan is a dry run that writes nothing. apply writes every change that applies
cleanly, leaves the rest untouched, sets the manifest's pins to --to (a tag as
given, otherwise the full commit) for every pillar it updated and for the main
file, and with --record writes a draft Markdown update section: the old and new
revision per pillar, what was applied per file and what is left for the agent;
it refuses an existing --record file without --force. Files are only written whole, once every change in the run is computed. Both
print the same report, one section per file, ending with the line
`applied N change(s) in K file(s); M left for the agent; pillars updated: ...`.
Exit codes: 0 everything applied cleanly, 1 something is left for the agent,
2 error. The pins move even where something is left for the agent, so resolve
each item against --to; compare_installed.py --manifest then shows any left.

--pillars limits the update to those pillars, a partial update. The main file is
updated unless --no-main is given, or --pillars is given without --main.

How a file is merged. BASE is the upstream source at the pin of the file's
pillar (the manifest's revision for the main file's template), NEW the source at
--to, MINE the installed file. All three are split into paragraphs, list items,
table rows, headings and fence lines, with wrapped lines joined and spaces and
typographic quotes normalized, as compare_installed.py does. A BASE unit is
found in MINE exactly or, for a unit with `<placeholder>` slots, by its static
text, which captures each slot's fill; a template match counts only between the
units holding its neighbours, elsewhere in the file only an exact copy does. Each upstream change is then applied:

- a changed or removed unit, when its BASE text is found in MINE, is replaced by
  NEW's text with upstream's wrapping and MINE's indentation, or removed with
  its blank line; each placeholder the BASE unit had carries MINE's fill, and a
  removed unit holding MINE's fills, or a NEW placeholder wrapped across lines,
  is left for the agent;
- an added unit is inserted after the unit before it, when that is found in MINE,
  with NEW's separators, as a tight list keeps them, and a blank line where text of
  MINE's own would otherwise run on from it, or, at the start of the file, before
  the unit after it; a unit upstream moved is removed and inserted, and
  counts as already in MINE only when MINE holds it as often as NEW does,
  outside the units the run removes or rewrites;
- a unit upstream rewrote that MINE removed is left for the agent, since a
  partial adoption removes units on purpose;
- a placeholder the changed BASE unit did not have takes the fill the rest of
  MINE gives it when that fill is the same everywhere, and otherwise is left for
  the agent, which keeps MINE unchanged there;
- anything else is left for the agent with the BASE text, the NEW text and where
  it would go, marked "recorded deviation: review" where the deviations file
  marks the BASE unit. A change MINE already holds, anywhere in the file, including
  a unit both removed, is reported as already applied; a BASE unit counts as removed
  only when nothing of MINE's own resembles it.

Units only MINE has are never touched, and an upstream file unchanged between
BASE and NEW is left alone; the report lists such files on one line. Each file
keeps its byte-order mark, each line's ending (new lines take the file's usual
one) and its final newline. A file that is not UTF-8 stops the run, exit 2. Each unit of an updated file that
still names the commit the file was synced from (or its tag) is left for the
agent, since it usually records what is installed, as an "Adopted at" line does.

In the main file, each owner-setting line that matches a compiled line in BASE
adoption/owner-settings.md, whose `<placeholders>` include the
`(<chosen <date> / inferred <date>>)` marker, is replaced by the same option's line in
NEW when that changed, keeping MINE's fills and marker text as written. A setting
line matching no option is left for the agent when its setting changed, and a
setting new upstream is reported with its default line, not added. A setting
line the template change also touched is left for the agent.

A row the template adds to the main file for an instruction file that already
existed at BASE and that MINE has not installed is left for the agent, not added.

Upstream files added, removed or renamed in an updated pillar are reported, not
installed or removed. A copy is replaced by NEW's bytes when upstream changed it
and MINE equals BASE apart from line endings, and otherwise left for the agent;
the report notes when the copy's line endings changed with it.

After an apply, resolve what is left, then check the result with
compare_installed.py --manifest. The script needs Python 3.10 and Git, and
holds its own copy of the helpers it shares with compare_installed.py, so either
can be copied into a project alone.
"""
import argparse
import concurrent.futures
import difflib
import functools
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

TEMPLATE = "adoption/templates/project-instructions.md"
SETTINGS = "adoption/owner-settings.md"
DEFAULT_MANIFEST = "docs/adoption/praxevant.json"
DEFAULT_SOURCE = "https://github.com/Niizuki/Praxevant"
PLACEHOLDER = re.compile(r"`<[^`]*>`")
# A compiled owner-setting line's placeholder, which may nest one level, as in `<chosen <date>>`.
BARE = re.compile(r"<(?:[^<>]|<[^<>]*>)*>")
# A line that starts a new paragraph, list item, table row, heading, quote or fence.
BLOCK_START = re.compile(r"#{1,6}\s|[-*+]\s|\d+[.)]\s|\||>|```")
LIST_MARKER = re.compile(r"\s*(?:[-*+]|\d+[.)])\s+")
PUNCTUATION = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', " ": " "})
# Two units of the same kind are one changed unit, rather than a removal and an
# addition, when difflib rates them more similar than this.
PAIR_CUTOFF = 0.6


class UpdateError(Exception):
    """A problem that stops the run before anything is written."""


def git_bytes(repo: Path, *args: str) -> bytes:
    done = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", *args], capture_output=True)
    if done.returncode:
        raise UpdateError(f"git {' '.join(args)}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout


def git(repo: Path, *args: str) -> str:
    return git_bytes(repo, *args).decode("utf-8")


def normalize(text: str) -> str:
    return " ".join(text.translate(PUNCTUATION).split())


def blank(line: str) -> bool:
    return not line.strip()


def short(text: str, width: int = 100) -> str:
    return text if len(text) <= width else text[: width - 3] + "..."


@dataclass
class Unit:
    """A paragraph, list item, table row, heading or fence line, and the lines [start, end) it spans."""
    norm: str
    raw: str
    start: int
    end: int

    @property
    def kind(self) -> str:
        if self.norm.startswith("#"):
            return "heading"
        if self.norm.startswith("|"):
            return "table"
        if self.norm.startswith("```"):
            return "fence"
        if self.norm.startswith(">"):
            return "quote"
        return "list" if LIST_MARKER.match(self.norm) else "paragraph"


def split_units(lines: list[str]) -> list[Unit]:
    """Split lines into units as compare_installed.py's lines_of does, keeping each unit's line span.

    `norm` is the unit with wrapped lines joined, spaces collapsed and typographic
    punctuation made plain; `raw` is the same without the punctuation change, so a
    position in one is the same position in the other.
    """
    units: list[Unit] = []
    norms: list[str] = []
    raws: list[str] = []
    start = 0
    for index, line in enumerate(lines):
        norm, raw = normalize(line), " ".join(line.split())
        if not norm or BLOCK_START.match(norm):
            if norms:
                units.append(Unit(" ".join(norms), " ".join(raws), start, index))
            norms, raws, start = ([norm], [raw], index) if norm else ([], [], index)
            if norm.startswith(("#", "|", "```")):
                units.append(Unit(norm, raw, index, index + 1))
                norms, raws = [], []
        else:
            if not norms:
                start = index
            norms.append(norm)
            raws.append(raw)
    if norms:
        units.append(Unit(" ".join(norms), " ".join(raws), start, len(lines)))
    return units


class Doc:
    """A text file as lines, remembering its byte-order mark, each line's ending and the final newline."""

    def __init__(self, data: bytes):
        text = data.decode("utf-8")
        self.bom = text.startswith("\ufeff")
        text = text[1:] if self.bom else text
        self.final = text.endswith("\n")
        self.lines: list[str] = []
        self.ends: list[str] = []
        parts = text.split("\n")
        for index, part in enumerate(parts):
            if index == len(parts) - 1:
                if part or not index:
                    self.lines.append(part)
                    self.ends.append("")
            elif part.endswith("\r"):
                self.lines.append(part[:-1])
                self.ends.append("\r\n")
            else:
                self.lines.append(part)
                self.ends.append("\n")
        crlf = self.ends.count("\r\n")
        self.eol = "\r\n" if crlf > len(self.ends) - crlf - self.ends.count("") else "\n"
        self.units = split_units(self.lines)

    def render(self, rows: list[tuple[str, str]]) -> bytes:
        """The file from (line, ending) rows; a new line takes the file's usual ending."""
        out = []
        for index, (line, ending) in enumerate(rows):
            if index < len(rows) - 1:
                out.append(line + (ending or self.eol))
            else:
                out.append(line + ((ending or self.eol) if self.final else ""))
        return (("\ufeff" if self.bom else "") + "".join(out)).encode("utf-8")


def marked(line: str, text: str) -> bool:
    """Whether the text occurs in the line as a whole word or ID."""
    return re.search(r"(?<![\w-])" + re.escape(text) + r"(?![\w-])", line) is not None


def parse_deviations(lines: list[str]) -> list[tuple[str | None, str]]:
    """Deviation entries as (scope, text): scope is None for a bare entry, `*`, or a relative path."""
    parsed: list[tuple[str | None, str]] = []
    for raw in lines:
        # Units are normalized, so an entry copied from the source is normalized too.
        entry = normalize(raw)
        if not entry or entry.startswith("#"):
            continue
        scope, sep, rest = entry.partition(":")
        if sep and rest.strip() and (scope == "*" or (scope.endswith(".md") and not any(c.isspace() for c in scope))):
            parsed.append((scope, rest.strip()))
        else:
            parsed.append((None, entry))
    return parsed


# --- Placeholders -------------------------------------------------------------------------------

def template_of(norm: str) -> tuple[re.Pattern[str], list[str]] | None:
    """A pattern matching filled copies of a unit with `<placeholder>` slots, and the slots in order."""
    keys = PLACEHOLDER.findall(norm)
    parts = PLACEHOLDER.split(norm)
    if not keys or not "".join(parts).strip():
        return None
    return re.compile("^" + "(.+?)".join(re.escape(part) for part in parts) + "$", re.S), keys


def match_unit(base: Unit, mine: Unit) -> list[tuple[str, str]] | None:
    """MINE's fills, as (placeholder, text), when MINE holds the BASE unit; None when it does not."""
    if base.norm == mine.norm:
        return []
    template = template_of(base.norm)
    if template is None:
        return None
    found = template[0].match(mine.norm)
    if found is None:
        return None
    return [(key, mine.raw[found.start(n + 1):found.end(n + 1)]) for n, key in enumerate(template[1])]


class Fills:
    """Chooses the text for each placeholder of a new unit."""

    def __init__(self, local: list[tuple[str, str]], local_keys: set[str], file_fills: dict[str, set[str]],
                 file_keys: set[str]):
        self.local: dict[str, list[str]] = {}
        for key, text in local:
            self.local.setdefault(key, []).append(text)
        self.local_keys, self.file_fills, self.file_keys = local_keys, file_fills, file_keys

    def apply(self, lines: list[str], finder: re.Pattern[str] = PLACEHOLDER,
              key_of=normalize) -> tuple[list[str], list[str]]:
        """The lines with their placeholders filled, and the placeholders that still need a value."""
        counts: dict[str, int] = {}
        for line in lines:
            for found in finder.finditer(line):
                counts[key_of(found.group(0))] = counts.get(key_of(found.group(0)), 0) + 1
        seen: dict[str, int] = {}
        missing: list[str] = []

        def fill(found: re.Match[str]) -> str:
            key = key_of(found.group(0))
            index = seen.get(key, 0)
            seen[key] = index + 1
            values = self.local.get(key)
            if values:
                if len(set(values)) == 1:
                    return values[0]
                if counts[key] == len(values):
                    return values[index]
            elif key in self.local_keys:
                return found.group(0)
            else:
                others = self.file_fills.get(key, set())
                if len(others) == 1:
                    return next(iter(others))
                if not others and key in self.file_keys:
                    return found.group(0)
            missing.append(found.group(0))
            return found.group(0)

        out = [finder.sub(fill, line) for line in lines]
        return out, list(dict.fromkeys(missing))


# --- Merging one file ---------------------------------------------------------------------------

@dataclass
class Edit:
    start: int
    end: int
    lines: list[str]


@dataclass
class Report:
    """What happened to one file, or to one pillar's list of files."""
    title: str
    name: str
    applied: list[str] = field(default_factory=list)
    already: list[str] = field(default_factory=list)
    agent: list[list[str]] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    unchanged: bool = False
    path: Path | None = None
    output: bytes | None = None


def align(base: list[Unit], mine: list[Unit]) -> dict[int, tuple[int, list[tuple[str, str]]]]:
    """Map each BASE unit MINE holds to its MINE unit and fills, keeping the order where it can.

    A unit with placeholders is found by its template only between the MINE units
    its mapped neighbours hold; elsewhere in the file only an exact copy counts.
    """
    mapping: dict[int, tuple[int, list[tuple[str, str]]]] = {}
    matcher = difflib.SequenceMatcher(None, [u.norm for u in base], [u.norm for u in mine], autojunk=False)
    for a, b, size in matcher.get_matching_blocks():
        for k in range(size):
            mapping[a + k] = (b + k, [])
    used = {m for m, _ in mapping.values()}
    for i, unit in enumerate(base):
        if i in mapping:
            continue
        low = max((mapping[k][0] for k in range(i) if k in mapping), default=-1) + 1
        high = min((mapping[k][0] for k in range(i + 1, len(base)) if k in mapping), default=len(mine))

        found = []
        for m in range(low, max(low, high)):
            fills = None if m in used else match_unit(unit, mine[m])
            if fills is not None:
                found.append((m, fills))
        if len(found) != 1:
            # Out of order, only an exact copy counts: a template would match the project's own text.
            found = [(m, []) for m in range(len(mine)) if m not in used and mine[m].norm == unit.norm]
        if len(found) == 1:
            mapping[i] = found[0]
            used.add(found[0][0])
    return mapping


def rule_ids(norm: str) -> list[str]:
    return re.findall(r"(?<![\w-])[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+(?![\w-])", norm)


def similarity(a: Unit, b: Unit, above: float = PAIR_CUTOFF) -> float:
    """How alike two units are, from 0 to 1, plus 1 where they carry the same rule IDs; 0 for units of
    different kinds or no more alike than `above`."""
    if a.kind != b.kind:
        return 0.0
    ids = rule_ids(a.norm)
    bonus = 1.0 if ids and rule_ids(b.norm) == ids else 0.0
    matcher = difflib.SequenceMatcher(None, a.norm, b.norm, autojunk=False)
    if matcher.real_quick_ratio() + bonus <= above or matcher.quick_ratio() + bonus <= above:
        return 0.0
    ratio = matcher.ratio() + bonus
    return ratio if ratio > above else 0.0


def pair_up(base: list[Unit], new: list[Unit], i1: int, i2: int, j1: int,
            j2: int) -> list[tuple[str, int, int, int, int]]:
    """Split a changed run into changed pairs and unpaired runs, pairing the most similar units first.

    Units of the same kind pair when difflib rates them above PAIR_CUTOFF, or when
    they carry the same rule IDs, which counts first. An unpaired run that both
    removes and adds units is one "swap", applied whole or not at all.
    """
    best, bi, bj = PAIR_CUTOFF, -1, -1
    for i in range(i1, i2):
        for j in range(j1, j2):
            ratio = similarity(base[i], new[j], best)
            if ratio > best:
                best, bi, bj = ratio, i, j
    if bi < 0:
        if i2 > i1 and j2 > j1:
            return [("swap", i1, i2, j1, j2)]
        if i2 > i1:
            return [("delete", i1, i2, j1, j1)]
        return [("insert", i1, i1, j1, j2)] if j2 > j1 else []
    return (pair_up(base, new, i1, bi, j1, bj) + [("replace", bi, bi + 1, bj, bj + 1)]
            + pair_up(base, new, bi + 1, i2, bj + 1, j2))


def change_ops(base: list[Unit], new: list[Unit]) -> list[tuple[str, int, int, int, int]]:
    matcher = difflib.SequenceMatcher(None, [u.norm for u in base], [u.norm for u in new], autojunk=False)
    ops: list[tuple[str, int, int, int, int]] = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "delete":
            ops.append(("delete", i1, i2, j1, j1))
        elif tag == "insert":
            ops.append(("insert", i1, i1, j1, j2))
        elif tag == "replace":
            ops.extend(pair_up(base, new, i1, i2, j1, j2))
    return ops


def runs_on(line: str, following: str) -> bool:
    """Whether the following line would continue the text of the one above it."""
    return not blank(line) and not blank(following) and not BLOCK_START.match(normalize(following))


def reindent(lines: list[str], mine_line: str) -> list[str]:
    """Give upstream's lines the indentation MINE's unit has, so a nested item stays nested."""
    have = mine_line[:len(mine_line) - len(mine_line.lstrip())]
    old = lines[0][:len(lines[0]) - len(lines[0].lstrip())] if lines else ""
    if have == old:
        return lines
    return [have + line[len(old):] if line.strip() and line.startswith(old) else line for line in lines]


REWROTE_REMOVED = "conflict: upstream rewrote text your copy removed; add the new text only if you want it"


class Leave(Exception):
    """A change that does not apply cleanly; its message says why."""


def merge(rel: str, base: Doc, new: Doc, mine: Doc, deviations: list[tuple[str | None, str]],
          report: Report) -> tuple[list[Edit], set[int]]:
    """Work out the edits that bring BASE-to-NEW changes into MINE, recording each in the report.

    Returns the edits and the MINE units they touch.
    """
    bu, nu, mu = base.units, new.units, mine.units
    mapping = align(bu, mu)
    file_fills: dict[str, set[str]] = {}
    file_keys: set[str] = set()
    for i, (_, fills) in mapping.items():
        file_keys.update(PLACEHOLDER.findall(bu[i].norm))
        for key, text in fills:
            file_fills.setdefault(key, set()).add(text)
    applicable = [text for scope, text in deviations if scope in (None, "*", rel)]
    ops = change_ops(bu, nu)
    removed = {i for op in ops if op[0] in ("delete", "swap") for i in range(op[1], op[2])}
    leaving = {mapping[i][0] for i in removed if i in mapping}
    changing = leaving | {mapping[op[1]][0] for op in ops if op[0] == "replace" and op[1] in mapping}
    held = {m for m, _ in mapping.values()}
    own = [unit for m, unit in enumerate(mu)
           if m not in held and not any(match_unit(n, unit) is not None for n in nu)]
    edits: list[Edit] = []
    touched: set[int] = set()

    def gone(i: int) -> bool:
        """Whether MINE dropped this BASE unit: nothing stands between the units holding its neighbours, and
        nothing of MINE's own elsewhere resembles it."""
        if i in mapping or any(similarity(bu[i], unit) > PAIR_CUTOFF for unit in own):
            return False
        low = max((mapping[k][0] for k in range(i) if k in mapping), default=-1) + 1
        high = min((mapping[k][0] for k in range(i + 1, len(bu)) if k in mapping), default=len(mu))
        return low >= high

    def where(i: int) -> str:
        before = [k for k in range(i - 1, -1, -1) if k in mapping]
        if not before:
            return "where: at the start of your file"
        unit = mu[mapping[before[0]][0]]
        return f"where: after your line {unit.end}: {short(unit.norm, 70)}"

    def leave(reason: str, i1: int, i2: int, j1: int, j2: int) -> None:
        if any(marked(u.norm, text) for u in bu[i1:i2] for text in applicable):
            reason = "recorded deviation: review"
        base_text = " / ".join(u.norm for u in bu[i1:i2]) or "(nothing)"
        new_text = " / ".join(u.norm for u in nu[j1:j2]) or "(removed)"
        report.agent.append([reason, f"base: {base_text}", f"new: {new_text}", where(i1)])

    def holds_new(j1: int, j2: int) -> bool:
        """Whether MINE already holds these NEW units, as often as NEW has them, outside the units this run
        removes or rewrites (a move)."""
        def count(n: Unit, units: list[Unit], skip: set[int] = set()) -> int:
            return sum(match_unit(n, u) is not None for k, u in enumerate(units) if k not in skip)
        return all(count(n, mu, changing) >= count(n, nu) for n in nu[j1:j2])

    def filled(lines: list[str], i1: int, i2: int) -> list[str]:
        if len(PLACEHOLDER.findall(normalize(" ".join(lines)))) > sum(len(PLACEHOLDER.findall(l)) for l in lines):
            raise Leave("conflict: a placeholder wraps across lines in the new text; fill it by hand")
        fills = [fill for i in range(i1, i2) if i in mapping for fill in mapping[i][1]]
        keys = {key for unit in bu[i1:i2] for key in PLACEHOLDER.findall(unit.norm)}
        lines, missing = Fills(fills, keys, file_fills, file_keys).apply(lines)
        if missing:
            raise Leave(f"conflict: new placeholder {', '.join(missing)} needs a value")
        return lines

    def deletions(i1: int, i2: int, kept: frozenset[str] = frozenset()) -> list[Edit]:
        """Edits removing BASE units i1..i2 from MINE; `kept` are the placeholders the new text carries on."""
        if not all(i in mapping or gone(i) for i in range(i1, i2)):
            raise Leave("conflict: upstream removed text your copy words differently")
        values = [text for i in range(i1, i2) if i in mapping for key, text in mapping[i][1] if key not in kept]
        if values:
            raise Leave(f"conflict: upstream removed text that holds your values: {', '.join(values)}; carry them"
                        " where they now belong, then remove it")
        # apply_edits takes the blank lines, once every removal in the file is known.
        return [Edit(mu[m].start, mu[m].end, [])
                for m in sorted(mapping[i][0] for i in range(i1, i2) if i in mapping)]

    def insertion(i1: int, i2: int, j1: int, j2: int) -> Edit:
        before = [k for k in range(i1 - 1, -1, -1) if k not in removed]
        after = [k for k in range(i1, len(bu)) if k not in removed]
        if before and before[0] in mapping and j1 > 0:
            anchor = mapping[before[0]][0]
            if nu[j1].start > nu[j1 - 1].end and mu[anchor].kind in ("list", "table"):
                # The addition starts a new block, so the project's own last items of the list or rows of the
                # table before it stay with that list or table.
                while (anchor + 1 < len(mu) and mu[anchor + 1].start == mu[anchor].end
                       and mu[anchor + 1].kind == mu[anchor].kind and anchor + 1 not in held):
                    anchor += 1
            at = mu[anchor].end
            lines = new.lines[nu[j1 - 1].end:nu[j2 - 1].end]
            follow = next((m for m in range(anchor + 1, len(mu)) if m not in leaving), None)
            if after and after[0] in mapping and mapping[after[0]][0] == follow and j2 < len(nu) and (
                    (mu[follow].start > at) == (nu[j1].start > nu[j1 - 1].end)):
                # MINE goes on with the unit NEW places next, and its gap after the anchor already separates
                # like NEW's: insert before that unit, with NEW's separator after the addition, as a tight
                # list keeps it.
                at = mu[follow].start
                lines = new.lines[nu[j1].start:nu[j2].start]
        elif not before and after and after[0] in mapping:
            at = mu[mapping[after[0]][0]].start
            lines = new.lines[nu[j1].start:(nu[j2].start if j2 < len(nu) else len(new.lines))]
        else:
            raise Leave("conflict: no place found in your copy for an upstream addition")
        if at < len(mine.lines) and runs_on(lines[-1], mine.lines[at]):
            lines = lines + [""]
        return Edit(at, at, filled(lines, i1, i2))

    for tag, i1, i2, j1, j2 in ops:
        try:
            if tag == "replace":
                if i1 not in mapping:
                    if holds_new(j1, j2):
                        report.already.append(short(nu[j1].norm))
                        continue
                    if gone(i1):
                        raise Leave(REWROTE_REMOVED)
                    raise Leave("conflict: upstream changed text your copy words differently")
                m = mapping[i1][0]
                lines = filled(new.lines[nu[j1].start:nu[j1].end], i1, i2)
                change = [Edit(mu[m].start, mu[m].end, reindent(lines, mine.lines[mu[m].start]))]
                done = [f"replaced: {short(nu[j1].norm)}"]
            elif tag == "delete":
                change = deletions(i1, i2)
                for i in range(i1, i2):
                    (report.applied if i in mapping else report.already).append(
                        f"deleted: {short(bu[i].norm)}" if i in mapping else short(bu[i].norm))
                if change:
                    edits.extend(change)
                    touched.update(mapping[i][0] for i in range(i1, i2) if i in mapping)
                continue
            elif tag == "insert":
                if holds_new(j1, j2):
                    report.already.append(short(nu[j1].norm))
                    continue
                change = [insertion(i1, i2, j1, j2)]
                done = [f"inserted: {short(n.norm)}" for n in nu[j1:j2]]
            else:
                if holds_new(j1, j2) and not any(i in mapping for i in range(i1, i2)):
                    report.already.append(short(nu[j1].norm))
                    continue
                if all(gone(i) for i in range(i1, i2)):
                    raise Leave(REWROTE_REMOVED)
                carried = frozenset(k for u in nu[j1:j2] for k in PLACEHOLDER.findall(u.norm))
                change = deletions(i1, i2, carried) + [insertion(i1, i2, j1, j2)]
                done = ["replaced: " + " / ".join(short(bu[i].norm) for i in range(i1, i2) if i in mapping)
                        + " -> " + " / ".join(short(n.norm) for n in nu[j1:j2])]
                report.already.extend(short(bu[i].norm) for i in range(i1, i2) if i not in mapping)
        except Leave as reason:
            leave(str(reason), i1, i2, j1, j2)
            continue
        edits.extend(change)
        touched.update(mapping[i][0] for i in range(i1, i2) if i in mapping)
        report.applied.extend(done)
    return edits, touched


def apply_edits(doc: Doc, edits: list[Edit]) -> list[tuple[str, str]]:
    """Apply the edits to the file's lines; a replacing line keeps the ending of the line it replaces."""
    ordered: list[Edit] = []
    for edit in sorted(edits, key=lambda e: (e.start, e.end)):
        last = ordered[-1] if ordered else None
        if last and not last.lines and not edit.lines and all(map(blank, doc.lines[last.end:edit.start])):
            # Removals with nothing left between them are one removal.
            ordered[-1] = Edit(last.start, max(last.end, edit.end), [])
        else:
            ordered.append(edit)
    for k, edit in enumerate(ordered):
        if edit.lines:
            continue
        # A removal takes the blank lines after it where a blank line, or nothing, stands before it, and
        # those before it where it reaches the end of the file.
        start, end, kept = edit.start, edit.end, []
        floor = ordered[k - 1].end if k else 0
        ceiling = ordered[k + 1].start if k + 1 < len(ordered) else len(doc.lines)
        if start == 0 or blank(doc.lines[start - 1]):
            while end < ceiling and blank(doc.lines[end]):
                end += 1
        elif end < len(doc.lines) and runs_on(doc.lines[start - 1], doc.lines[end]):
            kept = [""]
        if end == len(doc.lines):
            while start > floor and blank(doc.lines[start - 1]):
                start -= 1
        ordered[k] = Edit(start, end, kept)
    for earlier, later in zip(ordered, ordered[1:]):
        if earlier.end > later.start:
            raise UpdateError("two upstream changes overlap in one file")
    rows = list(zip(doc.lines, doc.ends))
    for edit in reversed(ordered):
        ends = doc.ends[edit.start:edit.end]
        rows[edit.start:edit.end] = [(line, ends[k] if k < len(ends) else "") for k, line in enumerate(edit.lines)]
    return rows


# --- Owner settings in the main file ------------------------------------------------------------

def setting_key(placeholder: str) -> str:
    """The key that carries a fill from one compiled line to another; every `<chosen ...>` marker is one key."""
    inner = normalize(placeholder[1:-1])
    return "marker" if inner.startswith("chosen") else inner


@dataclass
class Setting:
    section: str
    title: str
    label: str
    line: str
    default: bool

    @property
    def norm(self) -> str:
        return normalize(self.line)

    @property
    def rule(self) -> str:
        """The compiled line without the wording of its `<chosen ...>` marker, which every option fills its own way."""
        return BARE.sub(lambda found: "<marker>" if setting_key(found.group(0)) == "marker" else found.group(0), self.norm)

    def pattern(self) -> tuple[re.Pattern[str], list[str]]:
        norm = self.norm
        parts, keys, last = [], [], 0
        for found in BARE.finditer(norm):
            parts.append(re.escape(norm[last:found.start()]))
            keys.append(setting_key(found.group(0)))
            last = found.end()
        parts.append(re.escape(norm[last:]))
        return re.compile("^" + "(.+?)".join(parts) + "$"), keys


def table_cells(row: str) -> list[str]:
    cells, current, code = [], "", False
    for char in row.strip().strip("|"):
        if char == "`":
            code = not code
        if char == "|" and not code:
            cells.append(current.strip())
            current = ""
        else:
            current += char
    cells.append(current.strip())
    return cells


def label_key(text: str) -> str:
    return re.sub(r"\s*\([^)]*\)", "", text.replace("**", "")).strip(" :.")


def parse_settings(text: str) -> list[Setting]:
    """Every compiled line in owner-settings.md; a line meant to be appended to another is also combined with it."""
    settings: list[Setting] = []
    section = title = ""
    rows: list[Setting] = []
    appended: list[Setting] = []

    def close() -> None:
        settings.extend(rows + appended)
        for row in rows:
            if not row.norm.endswith("]"):
                for extra in appended:
                    settings.append(Setting(section, title, f"{row.label} + {extra.label}",
                                            f"{row.line} {extra.line}", row.default))

    lines = text.replace("\r\n", "\n").split("\n")
    for index, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("## "):
            close()
            title = stripped[3:].strip()
            section = re.sub(r"^\d+\.\s*", "", title)
            rows, appended = [], []
        elif stripped.startswith("|"):
            cells = table_cells(stripped)
            last = cells[-1]
            if len(cells) > 1 and last.startswith("`") and last.endswith("`") and "<chosen" in last:
                rows.append(Setting(section, title, label_key(cells[0]), last[1:-1], "(default" in cells[0]))
        elif re.match(r"[-*+]\s", stripped):
            item = stripped
            for more in lines[index + 1:]:
                if not more.strip() or BLOCK_START.match(more.strip()):
                    break
                item += " " + more.strip()
            bold = re.match(r"[-*+]\s+\*\*(.+?)\*\*", item)
            for span in re.findall(r"`([^`]+)`", item):
                if "<chosen" in span:
                    appended.append(Setting(section, title, label_key(bold.group(1) if bold else span), span,
                                            bool(bold and "(default" in bold.group(1))))
    close()
    return settings


def merge_settings(base_text: str, new_text: str, mine: Doc, touched: set[int], report: Report) -> list[Edit]:
    """Edits that carry changed compiled owner-setting lines into MINE, keeping MINE's fills and marker."""
    base, new = parse_settings(base_text), parse_settings(new_text)
    new_by_key = {(s.section, s.label): s for s in new}
    base_keys = {(s.section, s.label) for s in base}
    base_sections = {s.section for s in base}
    # An option whose name or marker wording alone changed is no change: a project holds the compiled line, filled.
    base_lines = {(s.section, s.rule) for s in base}
    new_lines = {(s.section, s.rule) for s in new}
    changed = {section for section, _ in base_lines ^ new_lines}
    labels: dict[str, set[str]] = {}
    for setting in base:
        labels.setdefault(setting.norm.split(":")[0], set()).add(setting.section)
    patterns = [(s, *s.pattern()) for s in base]
    edits: list[Edit] = []
    for index, unit in enumerate(mine.units):
        marker = LIST_MARKER.match(unit.norm)
        cut = marker.end() if marker else 0
        body_norm, body_raw = unit.norm[cut:], unit.raw[cut:]
        found = [(s, keys, m) for s, pattern, keys in patterns for m in [pattern.match(body_norm)] if m]
        if not found:
            sections = labels.get(body_norm.split(":")[0], set()) & changed if ":" in body_norm else set()
            if sections:
                report.agent.append(["conflict: setting line differs from every upstream option, and upstream"
                                     " changed that setting", f"yours: {unit.norm}",
                                     *(f"new option: {s.norm}" for s in new if s.section in sections)])
            continue
        setting, keys, matched = max(found, key=lambda f: len(BARE.sub("", f[0].norm)))
        if (setting.section, setting.rule) in new_lines:
            continue
        successor = new_by_key.get((setting.section, setting.label))
        if index in touched:
            report.agent.append(["conflict: setting line also changed by the project template; carry the setting"
                                 " change by hand", f"yours: {unit.norm}",
                                 f"new option: {successor.norm if successor else '(removed)'}"])
            continue
        if successor is None:
            report.agent.append(["conflict: upstream no longer offers this setting option",
                                 f"base: {setting.norm}", f"yours: {unit.norm}"])
            continue
        fills = [(key, body_raw[matched.start(n + 1):matched.end(n + 1)]) for n, key in enumerate(keys)]
        lines, missing = Fills(fills, set(keys), {}, set()).apply([successor.line], BARE, setting_key)
        if missing:
            report.agent.append([f"conflict: new placeholder {', '.join(missing)} needs a value",
                                 f"base: {setting.norm}", f"new: {successor.norm}", f"yours: {unit.norm}"])
            continue
        first = LIST_MARKER.match(mine.lines[unit.start])
        prefix = mine.lines[unit.start][:first.end()] if marker and first else ""
        edits.append(Edit(unit.start, unit.end, [prefix + lines[0]]))
        report.applied.append(f"setting: {short(normalize(lines[0]))}")
    for section in dict.fromkeys(s.section for s in new if s.section not in base_sections):
        options = [s for s in new if s.section == section and " + " not in s.label]
        default = next((s for s in options if s.default), options[0])
        report.agent.append([f"new setting: {default.title}, not added", f"default: {default.line}"])
    for setting in new:
        if setting.section in base_sections and (setting.section, setting.label) not in base_keys \
                and (setting.section, setting.rule) not in base_lines and " + " not in setting.label:
            report.notes.append(f"new setting option: {setting.title}: {setting.label}: {setting.line}")
    return edits


# --- The manifest and the run -------------------------------------------------------------------

def at_root(root: Path, path: str | Path) -> Path:
    path = Path(path)
    return path if path.is_absolute() else root / path


def leads_outside(root: Path, path: Path) -> bool:
    """Whether a path ends up outside the project, with every `..` and link in it followed."""
    try:
        return not path.resolve().is_relative_to(root)
    except (OSError, RuntimeError):  # a link that leads to itself
        return True


def in_project(root: Path, path: str | Path, what: str) -> Path:
    """A path the manifest names. The manifest may have come with a cloned project, so it stays inside."""
    full = at_root(root, path)
    if leads_outside(root, full):
        raise UpdateError(f"{what} {str(path)!r} leads outside the project {root}; nothing was written")
    return full


def as_given(root: Path, path: str | Path, what: str) -> Path:
    """A path from the command line, which may be anywhere, but not outside through a link in the project."""
    full = at_root(root, path)
    if Path(os.path.normpath(full)).is_relative_to(root) and leads_outside(root, full):
        raise UpdateError(f"{what} {str(path)!r} leads outside the project {root} through a link; nothing was written")
    return full


def load_manifest(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise UpdateError(f"cannot read the manifest {path}: {error}") from error
    if not isinstance(data, dict) or data.get("schema") != 1:
        raise UpdateError(f"{path}: not an install manifest with schema 1")
    for key in ("installed", "revision"):
        if not isinstance(data.get(key), str):
            raise UpdateError(f"{path}: `{key}` must be a string")
    for key in ("main", "deviations"):
        if data.get(key) is not None and not isinstance(data.get(key), str):
            raise UpdateError(f"{path}: `{key}` must be a string or null")
    for key in ("pillars", "copies"):
        value = data.setdefault(key, {})
        if not isinstance(value, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in value.items()):
            raise UpdateError(f"{path}: `{key}` must map strings to strings")
    return data


def resolve(repo: Path, rev: str) -> str:
    return git(repo, "rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}").strip()


def label_for(repo: Path, rev: str) -> str:
    """How the manifest records a target: a tag as given, anything else as its full commit."""
    tagged = subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify", "--quiet", f"refs/tags/{rev}"],
                            capture_output=True)
    return rev if tagged.returncode == 0 else resolve(repo, rev)


@functools.lru_cache(maxsize=None)
def instruction_files(repo: Path, rev: str, pillar: str) -> dict[str, str]:
    """Each instruction file of a pillar at a revision, by its path inside the installed folder."""
    prefix = f"modules/{pillar}/instructions/"
    names = git(repo, "ls-tree", "-r", "--name-only", rev, "--", prefix).splitlines()
    return {name[len(prefix):]: name for name in names if name.startswith(prefix)}


def left_out_rows(base: Doc, new: Doc, mine: Doc, left_out: set[str], report: Report) -> Doc:
    """NEW without the task rows it adds for a file the project left out, each reported for the agent."""
    def names(unit: Unit) -> set[str]:
        return set(re.findall(r"`([^`]+)`", unit.norm)) & left_out if unit.kind == "table" else set()
    known = {name for unit in base.units for name in names(unit)}
    drop: set[int] = set()
    for unit in new.units:
        missing = names(unit) - known
        if missing and not any(match_unit(unit, own) is not None for own in mine.units):
            report.agent.append([f"new task row names {', '.join(sorted(missing))}, which your copy leaves out:"
                                 " install the file and add the row, or record the row as left out",
                                 f"new: {unit.norm}"])
            drop.update(range(unit.start, unit.end))
    return Doc(new.render([row for k, row in enumerate(zip(new.lines, new.ends)) if k not in drop])) if drop else new


def show(repo: Path, rev: str, path: str) -> bytes | None:
    listed = git(repo, "ls-tree", "--name-only", rev, "--", path).strip()
    return git_bytes(repo, "show", f"{rev}:{path}") if listed else None


def same_but_endings(a: bytes, b: bytes) -> bool:
    return a.replace(b"\r\n", b"\n") == b.replace(b"\r\n", b"\n")


def write_whole(path: Path, data: bytes) -> None:
    """Replace a file in one step, so it is never left half-written."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(data)
        os.replace(temp, path)
    except BaseException:
        Path(temp).unlink(missing_ok=True)
        raise


def code(text: str) -> str:
    """Text as a Markdown code span, so `<placeholders>` and `|` show as written."""
    ticks = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * (ticks + 1)
    return f"{fence} {text} {fence}" if ticks else f"{fence}{text}{fence}"


def coded(line: str) -> str:
    """A report line `label: text` with its text as a code span."""
    label, sep, text = line.partition(": ")
    return f"{label}: {code(text)}" if sep and text else line


def record_text(reports: list[Report], revisions: list[tuple[str, str, str]], target: str) -> str:
    lines = [f"## Update to {target}", "",
             "Drafted by update_installed.py apply; check it, then complete what is left.", "",
             "| Part | From | To |", "| --- | --- | --- |"]
    lines += [f"| {part} | {old} | {new} |" for part, old, new in revisions]
    lines += ["", "### Applied", ""]
    for report in reports:
        if report.applied:
            lines.append(f"- {code(report.name)}:")
            lines += [f"  - {coded(change)}" for change in report.applied]
    if lines[-1] == "":
        lines.append("- Nothing.")
    lines += ["", "### Left for the agent", ""]
    for report in reports:
        for item in report.agent:
            lines.append(f"- {code(report.name)}: {item[0]}")
            lines += [f"  - {coded(detail)}" for detail in item[1:]]
    if lines[-1] == "":
        lines.append("- Nothing.")
    return "\n".join(lines) + "\n"


def update(args: argparse.Namespace, root: Path, write: bool) -> int:
    repo = args.praxevant
    manifest_path = as_given(root, args.manifest, "--manifest")
    manifest = load_manifest(manifest_path)
    # Every path is checked before anything is read through it or written.
    installed = in_project(root, manifest["installed"], "the manifest's `installed`")
    main_path = in_project(root, manifest["main"], "the manifest's `main`") if manifest.get("main") else None
    dev_path = (in_project(root, manifest["deviations"], "the manifest's `deviations`")
                if manifest.get("deviations") else None)
    copy_paths = {name: in_project(root, name, "the manifest's `copies` entry") for name in manifest["copies"]}
    pins: dict[str, str] = dict(manifest["pillars"])
    if not args.to:
        raise UpdateError("--to is required")
    target = resolve(repo, args.to)
    if args.pillars:
        scope = [p.strip() for p in args.pillars.split(",") if p.strip()]
        unknown = [p for p in scope if p not in pins]
        if unknown:
            raise UpdateError(f"not adopted in the manifest: {', '.join(unknown)}")
    else:
        scope = list(pins)
    with_main = main_path is not None and not args.no_main and (args.main_flag or not args.pillars)
    for rev in [pins[p] for p in pins] + [manifest["revision"]]:
        resolve(repo, rev)
    to_label = label_for(repo, args.to)
    record = as_given(root, args.record, "--record") if write and getattr(args, "record", None) else None
    if record is not None and record.exists() and not args.force:
        raise UpdateError(f"{record} exists; pass --force to overwrite it")
    deviations: list[tuple[str | None, str]] = []
    if dev_path is not None and dev_path.exists():
        try:
            deviations = parse_deviations(dev_path.read_text(encoding="utf-8").splitlines())
        except UnicodeDecodeError as error:
            raise UpdateError(f"{dev_path} is not UTF-8 text ({error.reason})") from error
    reports: list[Report] = []

    def display(path: Path) -> str:
        try:
            return path.relative_to(root).as_posix()
        except ValueError:
            return path.as_posix()

    def merge_into(report: Report, path: Path, rel: str, old: str, base: bytes, new: bytes,
                   settings: tuple[str, str] | None = None, left_out: set[str] = frozenset()) -> None:
        mine_data = path.read_bytes()
        try:
            mine, edits, touched = Doc(mine_data), [], set()
            base_doc, new_doc = Doc(base), Doc(new)
        except UnicodeDecodeError as error:
            raise UpdateError(f"{display(path)} or its upstream source is not UTF-8 text ({error.reason}); "
                              "convert it or update it by hand") from error
        new_doc = left_out_rows(base_doc, new_doc, mine, left_out, report)
        template_changed = [u.norm for u in base_doc.units] != [u.norm for u in new_doc.units]
        settings_changed = settings is not None and normalize(settings[0]) != normalize(settings[1])
        if template_changed:
            edits, touched = merge(rel, base_doc, new_doc, mine, deviations, report)
        if settings_changed:
            edits += merge_settings(settings[0], settings[1], mine, touched, report)
        report.unchanged = not template_changed and not settings_changed
        if edits:
            output = mine.render(apply_edits(mine, edits))
            if output != mine_data:
                report.path, report.output = path, output
        names_old(report, Doc(report.output or mine_data), old)

    def names_old(report: Report, doc: Doc, old: str) -> None:
        """List each unit naming the revision the file was synced to, which the update moves on from."""
        commit = resolve(repo, old)
        if commit == target:
            return
        patterns = [re.compile(r"(?<![0-9A-Za-z])" + commit[:7] + r"[0-9a-f]*(?![0-9A-Za-z])")]
        if not re.fullmatch(r"[0-9a-f]{4,40}", old):
            patterns.append(re.compile(r"(?<![\w.-])" + re.escape(old) + r"(?![\w-]|\.\w)"))
        for unit in doc.units:
            hits = [m.group(0) for pattern in patterns for m in pattern.finditer(unit.raw)]
            if any(commit.startswith(hit) or hit == old for hit in hits):
                report.agent.append([f"names the old revision {commit[:7]}: update it where it records what is"
                                     " installed", f"line {unit.start + 1}: {unit.norm}"])

    if with_main:
        old = manifest["revision"]
        report = Report(f"{display(main_path)} (main file, {old} -> {args.to})", display(main_path))
        base_template, new_template = show(repo, old, TEMPLATE), show(repo, target, TEMPLATE)
        base_settings, new_settings = show(repo, old, SETTINGS), show(repo, target, SETTINGS)
        settings = None
        if base_settings is not None and new_settings is not None:
            settings = (base_settings.decode("utf-8"), new_settings.decode("utf-8"))
        if base_template is None or new_template is None:
            report.agent.append([f"conflict: {TEMPLATE} is missing at {old} or {args.to}"])
        elif not main_path.exists():
            report.agent.append([f"conflict: the main file {display(main_path)} does not exist"])
        else:
            there = {rel for name in git(repo, "ls-tree", "--name-only", old, "modules/").splitlines()
                     for rel in instruction_files(repo, old, name.split("/")[1])}
            merge_into(report, main_path, main_path.name, old, base_template, new_template, settings,
                       {rel for rel in there if not (installed / rel).exists()})
        reports.append(report)

    owners: dict[str, list[str]] = {}
    for pillar, rev in pins.items():
        for rel in instruction_files(repo, rev, pillar):
            owners.setdefault(rel, []).append(pillar)
    for pillar in scope:
        old = pins[pillar]
        prefix = f"modules/{pillar}/instructions/"
        base_files = instruction_files(repo, old, pillar)
        files_report = Report(f"pillar {pillar} ({old} -> {args.to})", f"pillar {pillar}")
        for change in git(repo, "diff", "--name-status", "-M", old, target, "--", prefix).splitlines():
            status, *paths = change.split("\t")
            paths = [p[len(prefix):] for p in paths]
            if status.startswith("A"):
                files_report.agent.append([f"new upstream file: {paths[0]}, not installed"])
            elif status.startswith("D") and (installed / paths[0]).exists():
                files_report.agent.append([f"upstream file removed: {paths[0]}, your copy is kept"])
            elif status.startswith("R") and (installed / paths[0]).exists():
                files_report.agent.append([f"upstream file renamed: {paths[0]} -> {paths[1]}, your copy is kept"])
        if files_report.agent:
            reports.append(files_report)
        for path in sorted(installed.rglob("*.md")):
            rel = path.relative_to(installed).as_posix()
            if owners.get(rel) != [pillar]:
                continue
            in_project(root, path, "the installed file")
            new = show(repo, target, base_files[rel])
            if new is None:
                continue
            report = Report(f"{display(path)} ({pillar}, {old} -> {args.to})", display(path))
            merge_into(report, path, rel, old, git_bytes(repo, "show", f"{old}:{base_files[rel]}"), new)
            reports.append(report)

    for project_path, upstream in sorted(manifest["copies"].items()):
        parts = upstream.split("/")
        owner = parts[1] if len(parts) > 2 and parts[0] == "modules" and parts[1] in pins else None
        if (owner is None and not with_main) or (owner is not None and owner not in scope):
            continue
        old = pins[owner] if owner else manifest["revision"]
        path = copy_paths[project_path]
        report = Report(f"{display(path)} (copy of {upstream}, {old} -> {args.to})", display(path))
        base, new = show(repo, old, upstream), show(repo, target, upstream)
        mine = path.read_bytes() if path.exists() else None
        if mine is None:
            report.agent.append([f"conflict: your copy is missing; copy {upstream} at {args.to}"])
        elif new is None:
            report.agent.append([f"upstream file removed: {upstream}, your copy is kept"])
        elif same_but_endings(mine, new) or base is not None and base == new:
            report.unchanged = True
        elif base is not None and same_but_endings(mine, base):
            report.path, report.output = path, new
            report.applied.append(f"copied: {upstream}")
            if (b"\r\n" in mine) != (b"\r\n" in new):
                theirs, ours = ("CRLF", "LF") if b"\r\n" in new else ("LF", "CRLF")
                report.notes.append(f"written with upstream's line endings ({theirs}); yours had {ours}")
        else:
            report.agent.append([f"conflict: local copy differs from upstream at {old}; compare it with"
                                 f" {upstream} at {args.to}"])
        reports.append(report)

    applied = sum(len(r.applied) for r in reports)
    files = sum(1 for r in reports if r.output is not None)
    left = sum(len(r.agent) for r in reports)
    summary = (f"applied {applied} change(s) in {files} file(s); {left} left for the agent; "
               f"pillars updated: {', '.join(scope) or 'none'}" + (", and the main file" if with_main else ""))
    quiet = [r.name for r in reports if r.unchanged and not (r.applied or r.already or r.agent or r.notes)]
    for report in reports:
        if report.name in quiet:
            continue
        print(f"== {report.title}: {len(report.applied)} applied, {len(report.agent)} left for the agent")
        for line in report.applied:
            print(f"  applied: {line}")
        for line in report.already:
            print(f"  already applied: {line}")
        for item in report.agent:
            print(f"  {item[0]}")
            for detail in item[1:]:
                print(f"      {detail}")
        for line in report.notes:
            print(f"  note: {line}")
    if quiet:
        print(f"unchanged upstream: {len(quiet)} file(s): {', '.join(quiet)}")
    if not write:
        print("dry run: nothing written")
    print(summary)
    if write:
        revisions = [(p, pins[p], to_label) for p in scope]
        if with_main:
            revisions.insert(0, ("main file", manifest["revision"], to_label))
            manifest["revision"] = to_label
        for pillar in scope:
            manifest["pillars"][pillar] = to_label
        for report in reports:
            if report.output is not None and report.path is not None:
                write_whole(report.path, report.output)
        write_whole(manifest_path, (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
        if record is not None:
            write_whole(record, record_text(reports, revisions, args.to).encode("utf-8"))
    return 1 if left else 0


def init(args: argparse.Namespace, root: Path) -> int:
    out = as_given(root, args.output or args.manifest, "--output" if args.output else "--manifest")
    if out.exists() and not args.force:
        raise UpdateError(f"{out} exists; pass --force to overwrite it")
    repo = args.praxevant
    # A branch or other moving name would move under the pins; record it as its commit, a tag as given.
    rev = label_for(repo, args.revision)
    tree = git(repo, "ls-tree", "-r", "--name-only", rev).splitlines()
    by_rel: dict[str, set[str]] = {}
    tools: dict[str, list[str]] = {}
    for name in tree:
        parts = name.split("/")
        if len(parts) > 3 and parts[0] == "modules" and parts[2] == "instructions":
            by_rel.setdefault("/".join(parts[3:]), set()).add(parts[1])
        if len(parts) == 4 and parts[0] == "modules" and parts[2] == "tools" and name.endswith(".py"):
            tools.setdefault(parts[3], []).append(name)
    in_project(root, args.main_path, "--main")
    if args.deviations:
        in_project(root, args.deviations, "--deviations")
    installed = in_project(root, args.installed, "--installed")
    if not installed.is_dir():
        raise UpdateError(f"the installed folder {installed} does not exist")
    pillars = sorted({p for path in installed.rglob("*.md")
                      for found in [by_rel.get(path.relative_to(installed).as_posix(), set())]
                      if len(found) == 1 for p in found})
    copies: dict[str, str] = {}
    for given in args.copy or []:
        project_path, sep, upstream = given.partition("=")
        if not sep or not project_path or not upstream:
            raise UpdateError(f"--copy takes PROJECT_PATH=UPSTREAM_PATH, not {given!r}")
        in_project(root, project_path, "--copy")
        copies[project_path] = upstream
    unsure: list[str] = []
    if not args.copy:
        home = at_root(root, args.manifest).parent
        listed = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--cached", "--others",
                                 "--exclude-standard"], capture_output=True)
        found = {root / name for name in listed.stdout.decode("utf-8", "replace").split("\0") if name}
        if home.is_dir():
            found.update(home.iterdir())
        for path in sorted(found):
            if (not path.is_relative_to(root) or leads_outside(root, path) or not path.is_file()
                    or len(tools.get(path.name, [])) != 1):
                continue
            name, upstream = path.relative_to(root).as_posix(), tools[path.name][0]
            if path.parent == home or same_but_endings(path.read_bytes(), show(repo, rev, upstream) or b""):
                copies[name] = upstream
            else:
                unsure.append(f"{name} is named like {upstream} but differs from it, so it was not counted; "
                              "if it is a copy, add it to \"copies\" in the manifest")
    manifest = {
        "schema": 1,
        "source": args.source,
        "main": Path(args.main_path).as_posix(),
        "installed": Path(args.installed).as_posix(),
        "deviations": Path(args.deviations).as_posix() if args.deviations else None,
        "revision": rev,
        "pillars": {p: rev for p in pillars},
        "copies": dict(sorted(copies.items())),
    }
    write_whole(out, (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    print(f"wrote {out}: pillars {', '.join(pillars) or 'none'} at {rev}; "
          f"{len(copies)} cop{'y' if len(copies) == 1 else 'ies'}")
    for line in unsure:
        print(line)
    return 0


def self_test() -> int:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        root = Path(tmp)
        repo, project = root / "praxevant", root / "project"

        def write(path: Path, text: str | bytes) -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(text, bytes):
                path.write_bytes(text)
            else:
                path.write_bytes(text.encode("utf-8"))

        def read(path: Path) -> str:
            return path.read_bytes().decode("utf-8") if path.exists() else ""

        def load(path: Path) -> dict:
            return json.loads(read(path)) if path.exists() else {}

        def commit(message: str) -> str:
            git(repo, "add", "-A")
            git(repo, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", message)
            return git(repo, "rev-parse", "HEAD").strip()

        def run(where: Path, *args: str) -> tuple[int, str]:
            cmd = [sys.executable, str(Path(__file__).resolve()), *args, "--praxevant", str(repo),
                   "--root", str(where)]
            done = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                                  env={**os.environ, "PYTHONIOENCODING": "utf-8"})
            return done.returncode, done.stdout + done.stderr

        def snapshot(where: Path) -> dict[str, str]:
            return {p.relative_to(where).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in sorted(where.rglob("*")) if p.is_file()}

        settings_base = (
            "# Owner settings\n\n## 1. Outside · X-OUT\n\n"
            "| Option | Compiled line for `AGENTS.md` |\n| --- | --- |\n"
            "| **Ask (default)** | `Outside: ask first; stop by PID (<chosen <date> / inferred>). [X-OUT]` |\n"
            "| **Free** | `Outside: allowed for <kinds>; stop by PID (<chosen <date>>). [X-OUT]` |\n\n"
            "## 2. Candor · X-CANDOR\n\n"
            "| Option | When | Compiled line for `AGENTS.md` |\n| --- | --- | --- |\n"
            "| **Risks (default)** | Hear risks | `Candor: risks; push back (<chosen <date> / inferred>). [X-CANDOR]` |\n"
        )
        settings_new = (
            settings_base
            .replace("stop by PID (<chosen <date>>)", "stop by PID, never by name (<chosen <date>>)")
            .replace("push back (<chosen", "push back with evidence (<chosen")
            + "\n## 3. Tempo · X-TEMPO\n\n"
            "| Option | Compiled line for `AGENTS.md` |\n| --- | --- |\n"
            "| **Steady (default)** | `Tempo: steady (<chosen <date> / inferred>). [X-TEMPO]` |\n"
            "| **Fast** | `Tempo: fast (<chosen <date>>). [X-TEMPO]` |\n"
        )
        template_base = (
            "# `<Project>`\n\n## Owner\n\n"
            "- Outside: `<compiled line from adoption/owner-settings.md>` [X-OUT]\n"
            "- Candor: `<compiled line from adoption/owner-settings.md>` [X-CANDOR]\n\n"
            "A primary rule.\n\n| Task | File |\n| --- | --- |\n| Old task wording | `work.md` |\n"
            "| Other task | `two.md` |\n"
        )
        template_new = template_base.replace("| Old task wording |", "| New task wording |")
        work_base = (
            "# Work\n\nKeep this line.\n\nA rule that changes upstream. [ONE-A]\n\n"
            "A rule the project rewrote. [ONE-B]\n\nDrop this rule. [ONE-DROP]\n\n- First item.\n- Second item.\n\n"
            "The branch is `<default branch>`. Merge there. [ONE-PH]\n\nRun the checks. [ONE-CMD]\n\n"
            "Deviated rule. [ONE-DEV]\n\nLast line.\n"
        )
        work_new = (
            "# Work\n\nKeep this line.\n\nA new rule after the kept line. [ONE-NEW]\n\n"
            "A rule that changed upstream, now wrapped\nover two lines. [ONE-A]\n\n"
            "A rule the project rewrote, changed upstream. [ONE-B]\n\n- First item.\n- Second item.\n- Third item.\n\n"
            "The branch is `<default branch>`. Merge there once checks pass. [ONE-PH]\n\n"
            "Run `<command>` before merging. [ONE-CMD]\n\nDeviated rule, changed. [ONE-DEV]\n\nLast line.\n\n"
            "Delete merged branches from `<default branch>`. [ONE-DEL]\n"
        )
        upstream_base = {
            "modules/one/instructions/work.md": work_base,
            "modules/one/instructions/start.md": "Opening rule.\n\nSecond rule.\n",
            "modules/one/instructions/same.md": "# Same\n\nUnchanged.\n",
            "modules/one/instructions/crlf.md": "# Crlf\n\nOld text.\n\nKeep.\n",
            "modules/one/instructions/kinds.md": "# Kinds\n\n- a\n- b\n\nTail.\n",
            "modules/one/instructions/applied.md": "# Applied\n\nOld wording.\n",
            "modules/one/instructions/swap.md": "# Swap\n\nPlain old sentence here.\n\nEnd.\n",
            "modules/one/instructions/gone.md": "# Gone\n\nThis file goes.\n",
            "modules/one/instructions/old-name.md": "# Moving\n\nThis file is renamed upstream, unchanged.\n",
            "modules/two/instructions/two.md": "# Two\n\nTwo old.\n",
            "modules/one/tools/helper.py": "print('v1')\n",
            "modules/one/tools/edited.py": "print('e1')\n",
            "adoption/owner-settings.md": settings_base,
            "adoption/templates/project-instructions.md": template_base,
        }
        repo.mkdir()
        git(repo, "init", "-q")
        for name, text in upstream_base.items():
            write(repo / name, text)
        base = commit("base")
        write(repo / "modules/one/instructions/work.md", work_new)
        write(repo / "modules/one/instructions/start.md", "A rule now first.\n\nOpening rule.\n\nSecond rule.\n")
        write(repo / "modules/one/instructions/crlf.md", "# Crlf\n\nNew text.\n\nKeep.\n")
        write(repo / "modules/one/instructions/kinds.md", "# Kinds\n\n- a\n\nA paragraph now.\n\nTail.\n")
        write(repo / "modules/one/instructions/applied.md", "# Applied\n\nNew wording.\n")
        write(repo / "modules/one/instructions/swap.md", "# Swap\n\nUse `<tool>` for it.\n\nEnd.\n")
        (repo / "modules/one/instructions/gone.md").unlink()
        (repo / "modules/one/instructions/old-name.md").rename(repo / "modules/one/instructions/new-name.md")
        write(repo / "modules/one/instructions/added.md", "# Added\n\nA new file.\n")
        write(repo / "modules/two/instructions/two.md", "# Two\n\nTwo new.\n")
        write(repo / "modules/one/tools/helper.py", "print('v2')\n")
        write(repo / "modules/one/tools/edited.py", "print('e2')\n")
        write(repo / "adoption/owner-settings.md", settings_new)
        write(repo / "adoption/templates/project-instructions.md", template_new)
        new = commit("new")
        git(repo, "tag", "v9", new)

        mine_work = (
            "# Work\n\nKeep this line.\n\nA rule that changes\nupstream. [ONE-A]\n\nA rule we rewrote our way. [ONE-B]\n\n"
            "Drop this rule. [ONE-DROP]\n\n- First item.\n- Second item.\n\n"
            "The branch is `trunk`. Merge there. [ONE-PH]\n\nRun the checks. [ONE-CMD]\n\nLast line.\n\n"
            "Our own closing paragraph.\n"
        )
        mine_main = (
            "# Demo\n\n## Owner\n\n"
            "- Outside: allowed for package installs; stop by PID (inferred 2026-01-02, awaiting owner confirmation)."
            " [X-OUT]\n"
            "- Candor: risks, and say it twice; push back (chosen 2026-01-02). [X-CANDOR]\n\n"
            "A primary rule.\n\n| Task | File |\n| --- | --- |\n| Old task wording | `work.md` |\n"
            "| Other task | `two.md` |\n\n## Our own section\n\nProject text.\n\n"
            f"Adopted at `{base}`.\n"
        )
        write(project / "AGENTS.md", mine_main)
        write(project / "docs/engineering/work.md", mine_work)
        write(project / "docs/engineering/start.md", "Opening rule.\n\nSecond rule.\n")
        write(project / "docs/engineering/same.md", "# Same\n\nOur own wording of an unchanged file.\n")
        write(project / "docs/engineering/crlf.md", b"# Crlf\r\n\r\nOld text.\r\n\r\nKeep.")
        write(project / "docs/engineering/kinds.md", "# Kinds\n\n- a\n- b\n\nTail.\n")
        write(project / "docs/engineering/applied.md", "# Applied\n\nNew wording.\n")
        write(project / "docs/engineering/swap.md", "# Swap\n\nPlain old sentence here.\n\nEnd.\n")
        write(project / "docs/engineering/gone.md", "# Gone\n\nThis file goes.\n")
        write(project / "docs/engineering/old-name.md", "# Moving\n\nThis file is renamed upstream, unchanged.\n")
        write(project / "docs/engineering/two.md", "# Two\n\nTwo old.\n")
        write(project / "docs/engineering/local.md", "# Our own file\n")
        write(project / "docs/adoption/helper.py", b"print('v1')\r\n")
        write(project / "docs/adoption/edited.py", "print('mine')\n")
        write(project / "docs/adoption/deviations.txt",
              "# Kept out on purpose.\nwork.md:ONE-DEV\n# Scoped to another file, so it marks nothing here.\nother.md:ONE-B\n")
        manifest = project / "docs/adoption/praxevant.json"
        common = ["--manifest", "docs/adoption/praxevant.json"]

        init_rc, init_out = run(project, "init", *common, "--main", "AGENTS.md", "--installed", "docs/engineering",
                                "--revision", base, "--deviations", "docs/adoption/deviations.txt")
        made = load(manifest)
        before_again = snapshot(project)
        again_rc, again_out = run(project, "init", *common, "--main", "AGENTS.md", "--installed",
                                  "docs/engineering", "--revision", base)
        refused = again_rc == 2 and snapshot(project) == before_again

        git(repo, "branch", "moving", base)
        spread = root / "spread"
        write(spread / "AGENTS.md", "# Demo\n")
        write(spread / "docs/engineering/work.md", work_base)
        write(spread / "tools/helper.py", b"print('v1')\r\n")
        write(spread / "tools/edited.py", "print('our own script')\n")
        write(root / "elsewhere/helper.py", "print('v1')\n")
        git(spread, "init", "-q")
        spread_rc, spread_out = run(spread, "init", *common, "--main", "AGENTS.md", "--installed", "docs/engineering",
                                    "--revision", base, "--output", str(root / "elsewhere/praxevant.json"))
        spread_made = load(root / "elsewhere/praxevant.json")
        run(project, "init", "--manifest", "docs/adoption/moving.json", "--main", "AGENTS.md", "--installed",
            "docs/engineering", "--revision", "moving")
        moving = load(project / "docs/adoption/moving.json")
        (project / "docs/adoption/moving.json").unlink(missing_ok=True)

        for name in ("partial", "broken"):
            shutil.copytree(project, root / name)
        broken_manifest = root / "broken/docs/adoption/praxevant.json"
        if broken_manifest.exists():
            data = json.loads(read(broken_manifest))
            data.setdefault("pillars", {})["two"] = "no-such-revision"
            write(broken_manifest, json.dumps(data))
        broken_before = snapshot(root / "broken")
        broken_rc, broken_out = run(root / "broken", "apply", *common, "--to", "v9")
        broken_after = snapshot(root / "broken")

        before = snapshot(project)
        plan_rc, plan_out = run(project, "plan", *common, "--to", "v9")
        plan_wrote = snapshot(project) != before
        part_plan_rc, part_plan_out = run(root / "partial", "plan", *common, "--to", "v9", "--pillars", "two")

        partial_before = snapshot(root / "partial")
        part_rc, part_out = run(root / "partial", "apply", *common, "--to", "v9", "--pillars", "two")
        partial_after = snapshot(root / "partial")
        part_manifest = load(root / "partial/docs/adoption/praxevant.json")
        part_changed = {k for k in partial_after if partial_after.get(k) != partial_before.get(k)}

        apply_rc, apply_out = run(project, "apply", *common, "--to", "v9", "--record", "update-record.md")
        applied_manifest = load(manifest)
        record = read(project / "update-record.md")
        got_work = read(project / "docs/engineering/work.md")
        got_main = read(project / "AGENTS.md")
        # The agent records the new revision, then checks that nothing is left to apply.
        write(project / "AGENTS.md", got_main.replace(f"Adopted at `{base}`.", "Adopted at `v9`."))
        rerun_rc, rerun_out = run(project, "apply", *common, "--to", "v9")
        expected_work = (
            "# Work\n\nKeep this line.\n\nA new rule after the kept line. [ONE-NEW]\n\n"
            "A rule that changed upstream, now wrapped\nover two lines. [ONE-A]\n\nA rule we rewrote our way. [ONE-B]\n\n"
            "- First item.\n- Second item.\n- Third item.\n\n"
            "The branch is `trunk`. Merge there once checks pass. [ONE-PH]\n\nRun the checks. [ONE-CMD]\n\nLast line.\n\n"
            "Delete merged branches from `trunk`. [ONE-DEL]\n\nOur own closing paragraph.\n"
        )
        expected_main = (
            "# Demo\n\n## Owner\n\n"
            "- Outside: allowed for package installs; stop by PID, never by name (inferred 2026-01-02, awaiting owner"
            " confirmation). [X-OUT]\n"
            "- Candor: risks, and say it twice; push back (chosen 2026-01-02). [X-CANDOR]\n\n"
            "A primary rule.\n\n| Task | File |\n| --- | --- |\n| New task wording | `work.md` |\n"
            "| Other task | `two.md` |\n\n## Our own section\n\nProject text.\n\n"
            f"Adopted at `{base}`.\n"
        )

        def play(name: str, base_files: dict, new_files: dict, mine_files: dict, *args: str,
                 command: str = "apply", prepare=None) -> tuple[int, str, Path, bool]:
            """A small upstream repository and project of its own; returns exit code, output, project, changed."""
            where = root / "edge" / name
            up, proj = where / "up", where / "proj"
            up.mkdir(parents=True)
            git(up, "init", "-q")

            def save(message: str) -> str:
                git(up, "add", "-A")
                git(up, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", message,
                    "--allow-empty")
                return git(up, "rev-parse", "HEAD").strip()

            first = {TEMPLATE: "# `<Project>`\n\nA primary rule.\n", **base_files}
            for rel, text in first.items():
                write(up / rel, text)
            old = save("base")
            for rel in first:
                if rel not in new_files and rel != TEMPLATE:
                    (up / rel).unlink()
            for rel, text in new_files.items():
                write(up / rel, text)
            later = save("new")
            write(proj / "AGENTS.md", "# Demo\n\nA primary rule.\n")
            for rel, text in mine_files.items():
                write(proj / rel, text)
            pillars = sorted({rel.split("/")[1] for rel in first if rel.startswith("modules/")})
            write(proj / "docs/adoption/praxevant.json", json.dumps({
                "schema": 1, "source": "https://example.invalid", "main": "AGENTS.md", "installed": "docs/eng",
                "deviations": None, "revision": old, "pillars": {p: old for p in pillars}, "copies": {}}))
            if prepare is not None:
                prepare(proj)
            before_run = snapshot(proj)
            cmd = [sys.executable, str(Path(__file__).resolve()), command, "--praxevant", str(up), "--root", str(proj),
                   "--to", later, *args]
            done = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                                  env={**os.environ, "PYTHONIOENCODING": "utf-8"})
            after_run = snapshot(proj)
            changed = {k for k in after_run.keys() | before_run.keys() if after_run.get(k) != before_run.get(k)}
            return done.returncode, done.stdout + done.stderr, proj, bool(changed - {"docs/adoption/praxevant.json"})

        # Each scenario has its own folders, so they run side by side; `cases` holds them by name.
        pool = concurrent.futures.ThreadPoolExecutor(max_workers=8)
        cases: dict[str, concurrent.futures.Future] = {}

        def scenario(name: str, *files: dict | str, **options) -> None:
            cases[name] = pool.submit(play, name, *files, **options)

        def one(text: str) -> dict:
            return {"modules/p/instructions/f.md": text}

        def mine(text: str | bytes) -> dict:
            return {"docs/eng/f.md": text}

        def got(proj: Path) -> bytes:
            return (proj / "docs/eng/f.md").read_bytes()

        rows = "# T\n\n| Name | File |\n| --- | --- |\n"
        scenario(
            "moved", one(rows + "| Alpha | a.md |\n| Beta | b.md |\n| Gamma | c.md |\n"),
            one(rows + "| Beta | b.md |\n| Alpha | a.md |\n| Gamma | c.md |\n"),
            mine(rows + "| Alpha | a.md |\n| Beta | b.md |\n| Gamma | c.md |\n"))
        scenario(
            "sections", one("# T\n\n## A\n\nA text.\n\n## B\n\nB text.\n"),
            one("# T\n\n## B\n\nB text.\n\n## A\n\nA text.\n"), mine("# T\n\n## A\n\nA text.\n\n## B\n\nB text.\n"))
        scenario(
            "tail", one("# T\n\nKeep.\n\n## Old section\n\nOld text.\n"), one("# T\n\nKeep.\n"),
            mine("# T\n\nKeep.\n\n## Old section\n\nOld text.\n"))
        scenario(
            "ours", one("# W\n\n- Build: `<command>`\n- Test: run tests.\n"), one("# W\n\n- Test: run tests.\n"),
            mine("# W\n\n- Test: run tests.\n\n## Ours\n\n- Build: never run this on prod\n"))
        scenario(
            "both-removed", one("# T\n\nKeep.\n\nGone.\n\nEnd.\n"), one("# T\n\nKeep.\n\nEnd.\n"),
            mine("# T\n\nKeep.\n\nEnd.\n"))
        scenario(
            "far", one("# T\n\nA.\n\nThe B rule, old wording.\n\nC.\n"),
            one("# T\n\nA.\n\nThe B rule, new wording.\n\nC.\n"), mine("# T\n\nThe B rule, old wording.\n\nA.\n\nC.\n"))
        scenario(
            "mixed-endings", one("# M\n\nThe rule, old text.\n\nKeep.\n"), one("# M\n\nThe rule, new text.\n\nKeep.\n"),
            mine(b"# M\r\n\r\nThe rule, old text.\n\nKeep.\r\n"))
        scenario(
            "bom", one("# B\n\nOld.\n"), one("# B\n\nNew.\n"), mine("﻿# B\n\nOld.\n"))
        scenario(
            "wrapped-placeholder", one("# P\n\nMerge to `<default branch>` daily.\n"),
            one("# P\n\nMerge to `<default\nbranch>` daily, after checks.\n"), mine("# P\n\nMerge to `trunk` daily.\n"))
        scenario(
            "nested", one("# L\n\n- Parent.\n  - Child rule.\n"), one("# L\n\n- Parent.\n  - Child rule, changed.\n"),
            mine("# L\n\n- Parent.\n    - Child rule.\n"))
        scenario(
            "not-utf8", {**one("# U\n\nOld.\n"), "modules/p/instructions/g.md": "# G\n\nOld.\n"},
            {**one("# U\n\nNew.\n"), "modules/p/instructions/g.md": "# G\n\nNew.\n"},
            {"docs/eng/f.md": "# U\n\nOld.\n", "docs/eng/g.md": "# G\n\nOld café.\n".encode("latin-1")})
        scenario(
            "fills-disagree", one("# F\n\nUse `<tool>` here.\n\nAnd `<tool>` there.\n"),
            one("# F\n\nUse `<tool>` here.\n\nAnd `<tool>` there.\n\nRun `<tool>` last.\n"),
            mine("# F\n\nUse `make` here.\n\nAnd `ninja` there.\n"))
        scenario(
            "fills-in-order", one("# O\n\nCopy `<path>` to `<path>`.\n"), one("# O\n\nCopy `<path>` to `<path>` now.\n"),
            mine("# O\n\nCopy `a.txt` to `b.txt`.\n"))
        scenario(
            "rule-ids", one("# R\n\nFirst rule. [R-ONE]\n\nSecond rule. [R-TWO]\n"),
            one("# R\n\nBegin every task by reading the brief aloud. [R-ONE]\n\n"
                "Close each task with a short written summary. [R-TWO]\n"),
            mine("# R\n\nFirst rule. [R-ONE]\n\nOur second rule. [R-TWO]\n"))
        scenario(
            "unpaired", one("# C\n\nApples are red.\n\nBananas are yellow.\n"), one("# C\n\nCherries grow on trees.\n"),
            mine("# C\n\nBananas are yellow.\n"))
        scenario(
            "filled-removal", one("# P\n\nThe plan is in `<path>`.\n\nKeep.\n"), one("# P\n\nKeep.\n"),
            mine("# P\n\nThe plan is in `docs/plan.md`.\n\nKeep.\n"))
        scenario(
            "removals-apart", one("# T\n\nKeep.\n\nX.\n\nY.\n\nZ.\n"), one("# T\n\nKeep.\n\nY.\n"),
            mine("# T\n\nKeep.\n\nX.\n\nZ.\n"))

        def latin_deviations(proj: Path) -> None:
            write(proj / "docs/adoption/deviations.txt", "f.md:caf\u00e9\n".encode("latin-1"))
            manifest = json.loads((proj / "docs/adoption/praxevant.json").read_text(encoding="utf-8"))
            manifest["deviations"] = "docs/adoption/deviations.txt"
            write(proj / "docs/adoption/praxevant.json", json.dumps(manifest))

        scenario(
            "deviations-not-utf8", one("# X\n\nOld.\n"), one("# X\n\nNew.\n"), mine("# X\n\nOld.\n"),
            prepare=latin_deviations)
        rewrite = (one("# T\n\nKeep.\n\nOld rule about apples.\n\nEnd.\n"),
                   one("# T\n\nKeep.\n\nTotally different wording now.\n\nEnd.\n"), mine("# T\n\nKeep.\n\nEnd.\n"))
        scenario("dropped-rewritten", *rewrite)

        def apples_deviation(proj: Path) -> None:
            write(proj / "docs/adoption/deviations.txt", "f.md:apples\n")
            manifest = json.loads((proj / "docs/adoption/praxevant.json").read_text(encoding="utf-8"))
            manifest["deviations"] = "docs/adoption/deviations.txt"
            write(proj / "docs/adoption/praxevant.json", json.dumps(manifest))

        scenario("dropped-rewritten-deviation", *rewrite,
                                                         prepare=apples_deviation)

        def curly_deviation(proj: Path) -> None:
            apples_deviation(proj)
            write(proj / "docs/adoption/deviations.txt", "f.md:The owner\u2019s  old rule.\n")

        scenario(
            "curly-deviation", one("# T\n\nKeep.\n\nThe owner\u2019s old rule.\n\nEnd.\n"),
            one("# T\n\nKeep.\n\nThe owner\u2019s new rule.\n\nEnd.\n"), mine("# T\n\nKeep.\n\nEnd.\n"),
            prepare=curly_deviation)
        scenario(
            "tight-list", one("# A\n\n- one\n- two\n- three\n"), one("# A\n\n- two\n- one\n- three\n"),
            mine("# A\n\n- one\n- two\n- three\n"))
        scenario(
            "after-list", one("# A\n\n- one\n\nNext.\n"), one("# A\n\n- one\n- two\n\nNext.\n"),
            mine("# A\n\n- one\n\nNext.\n"))
        twice = "# A\n\nSee above.\n\nOne.\n\nSee above.\n\nTwo.\n"
        scenario(
            "duplicates", one(twice), one("# A\n\nOne.\n\nSee above.\n\nTwo.\n\nSee above.\n"), mine(twice))
        scenario(
            "reworded-rewritten", rewrite[0], rewrite[1], mine("# T\n\nKeep.\n\nOur rule instead.\n\nEnd.\n"))
        scenario(
            "removed-reworded", one("# T\n\nKeep.\n\nOld rule.\n\nEnd.\n"), one("# T\n\nKeep.\n\nEnd.\n"),
            mine("# T\n\nKeep.\n\nOur rule instead.\n\nEnd.\n"))
        scenario(
            "fill-through-rewrite", one("# B\n\nCopy to `<path>` daily.\n"),
            one("# B\n\nEvery night, back up `<path>` offsite with the vault tool.\n"),
            mine("# B\n\nCopy to `backups/` daily.\n"))
        scenario(
            "two-inserted", one("# T\n\nA.\n\nC.\n"), one("# T\n\nA.\n\nB one.\n\nB two.\n\nC.\n"),
            mine("# T\n\nA.\n\nC.\n"))
        scenario(
            "removed-then-changed", one("# T\n\nKeep.\n\nOld rule about apples, kept short.\n\nEnd.\n"),
            one("# T\n\nKeep.\n\nOld rule about apples, kept much shorter.\n\nEnd.\n"), mine("# T\n\nKeep.\n\nEnd.\n"))
        scenario(
            "insert-before-own", one("# A\n\nPara.\n\n- b\n"), one("# A\n\nPara.\n\n- a\n- b\n"),
            mine("# A\n\nPara.\n\nOurs.\n\n- b\n"))
        scenario(
            "insert-before-own-item", one("# A\n\n- one\n\nNext.\n"), one("# A\n\n- one\n- two\n\nNext.\n"),
            mine("# A\n\n- one\n- ours\n\nNext.\n"))
        scenario(
            "insert-before-own-tight", one("# A\n\nNext.\n"), one("# A\n\n- a\n\nNext.\n"),
            mine("# A\nOurs.\n\nNext.\n"))
        displaced = "# A\n\nXenon zinc ochre amber ivory heron.\n\nWillow.\n\nMaple.\n\nEnd.\n"
        scenario("moved-and-displaced", one(displaced),
                 one("# A\n\nZinc ochre amber ivory delta heron.\n\nWillow.\n\nMaple.\n\nXenon zinc ochre amber ivory heron.\n\nEnd.\n"),
                 mine(displaced))
        for n, old in enumerate(("# T\n\nKeep.\n\n- a\n- b\n", "# T\n\n| a |\n| --- |\n| b |\n\nKeep.\n",
                                 "- a\n- b\n\nKeep.\n")):
            scenario(f"block-{n}", one(old), one("# T\n\nKeep.\n" if n < 2 else "Keep.\n"), mine(old))
        scenario(
            "removal-between-paragraphs", one("Alpha.\n## H\nBeta.\n"), one("Alpha.\n\nBeta.\n"),
            mine("Alpha.\n## H\nBeta.\n"))
        swap_old = "# A\n\nKeep.\n\nAlpha old.\n\nBeta old.\n\nEnd.\n"
        scenario(
            "swap-reported", one(swap_old), one("# A\n\nKeep.\n\nXylophone new.\n\nYak new.\n\nEnd.\n"), mine(swap_old))
        scenario(
            "swap-part-removed", one(swap_old), one("# A\n\nKeep.\n\nXylophone new.\n\nEnd.\n"),
            mine("# A\n\nKeep.\n\nBeta old.\n\nEnd.\n"))
        scenario(
            "moved-reworded", one("# A\n\nOne.\n\nRule X here.\n\nTwo.\n"), one("# A\n\nOne.\n\nTwo.\n"),
            mine("# A\n\nOne.\n\nTwo.\n\n## Ours\n\nRule X here, our way.\n"))
        scenario(
            "unknown-pillar", one("# X\n\nOld.\n"), one("# X\n\nNew.\n"), mine("# X\n\nOld.\n"), "--pillars", "nosuch")
        scenario(
            "record-kept", one("# X\n\nOld.\n"), one("# X\n\nNew.\n"), mine("# X\n\nOld.\n"), "--record", "notes.md",
            prepare=lambda proj: write(proj / "notes.md", "Our notes.\n"))
        plain = "*In plain words:* Whether agents act outside, as in `Outside: ask first (<chosen <date>>)`.\n\n"
        table = "| Option | Compiled line for `AGENTS.md` |\n| --- | --- |\n"
        settings_old = (
            "# Owner settings\n\n## 1. Outside · X-OUT\n\n" + plain + table
            + "| **Ask (default)** | `Outside: ask first; stop by PID (<chosen <date> / inferred>). [X-OUT]` |\n"
            "| **Free** | `Outside: allowed for <kinds>; stop by PID (<chosen <date>>). [X-OUT]` |\n"
            "| **Open** | `Outside: anything goes (<chosen <date>>). [X-OUT]` |\n\n"
            "## 2. Pace · X-PACE\n\n*In plain words:* How fast agents go.\n\n" + table
            + "| **Slow (default)** | `Pace: slow (<chosen <date> / inferred>). [X-PACE]` |\n\n"
            "## Scope by adoption set\n\n- **Full:** install all of them.\n")
        settings_later = (
            "# Owner settings\n\n## 1. Outside · X-OUT\n\n" + plain.replace("ask first (", "ask first, then act (") + table
            + "| **Ask (default)** | `Outside: ask first about <things>; stop by PID (<chosen <date> / inferred>). [X-OUT]` |\n"
            "| **Free** | `Outside: allowed for <kinds>; stop by PID (<chosen <date>>). [X-OUT]` |\n\n"
            "## 2. Pace · X-PACE\n\n*In plain words:* How fast agents go.\n\n" + table
            + "| **Slow (default)** | `Pace: slow and steady (<chosen <date> / inferred>). [X-PACE]` |\n\n"
            "## 3. Tempo · X-TEMPO\n\n*In plain words:* How often agents report.\n\n" + table
            + "| **Steady (default)** | `Tempo: steady (<chosen <date> / inferred>). [X-TEMPO]` |\n")
        owner_template = ("# `<Project>`\n\n- Outside: `<compiled line from adoption/owner-settings.md>` [X-OUT]\n"
                          "- Pace: `<compiled line from adoption/owner-settings.md>` [X-PACE]\n")
        scenario(
            "settings", {SETTINGS: settings_old, TEMPLATE: owner_template},
            {SETTINGS: settings_later, TEMPLATE: owner_template.replace("[X-PACE]\n", "[X-PACE] (see the settings)\n")},
            {}, prepare=lambda proj: write(proj / "AGENTS.md", (
                "# Demo\n\n- Outside: ask first; stop by PID (chosen 2026-01-01). [X-OUT]\n"
                "- Outside: anything goes (chosen 2026-01-01). [X-OUT]\n"
                "- Pace: slow (inferred 2026-01-01). [X-PACE]\n")))


        # `g.md` was there at the last update and left out; `h.md` is new, and `f.md` is installed.
        routed = {f"modules/p/instructions/{name}.md": f"# {name}\n" for name in "fg"}
        routes = "# `<Project>`\n\n| Task | File |\n| --- | --- |\n| Using f | `f.md` |\n"
        rerouted = routes + "| Using g | `g.md` |\n| Using f late | `f.md` |\n| Using h | `h.md` |\n"
        routing = {TEMPLATE: routes, **routed}, {TEMPLATE: rerouted, "modules/p/instructions/h.md": "# h\n", **routed}
        for name, there in (("row-left-out", {}), ("row-installed", {"docs/eng/g.md": "# g\n"})):
            scenario(name, *routing, {"docs/eng/f.md": "# f\n", "AGENTS.md": routes.replace("`<Project>`", "Demo"), **there})

        # A manifest may have come with a cloned project, so no path in it may lead out of the project. Each of
        # these leads to files the update would change; `linked` cases do it through a link inside the project.
        outward = {TEMPLATE: "# `<Project>`\n\nA primary rule.\n", "modules/p/instructions/f.md": "# X\n\nOld.\n",
                   "modules/p/tools/h.py": "print(1)\n"}
        outward_new = {TEMPLATE: "# `<Project>`\n\nA new rule.\n", "modules/p/instructions/f.md": "# X\n\nNew.\n",
                       "modules/p/tools/h.py": "print(2)\n"}
        out_files = {"main.md": "# Demo\n\nA primary rule.\n", "eng/f.md": "# X\n\nOld.\n", "h.py": "print(1)\n",
                     "deviations.txt": "f.md:Old.\n"}

        def link(place: Path, target: Path) -> None:
            """A folder link; Windows lets every user make a junction, but not a symbolic link."""
            place.parent.mkdir(parents=True, exist_ok=True)
            if os.name == "nt":
                subprocess.run(["cmd", "/c", "mklink", "/J", str(place), str(target)], check=True, capture_output=True)
            else:
                place.symlink_to(target, target_is_directory=True)

        def leads_out(change):
            def prepare(proj: Path) -> None:
                for rel, text in out_files.items():
                    write(proj.parent / "out" / rel, text)
                manifest = json.loads((proj / "docs/adoption/praxevant.json").read_text(encoding="utf-8"))
                manifest.update(change(proj, proj.parent / "out"))
                write(proj / "docs/adoption/praxevant.json", json.dumps(manifest))
                write(proj.parent / "manifest-before.json", json.dumps(manifest))
            return prepare

        def linked(place: str, change: dict):
            def make(proj: Path, out: Path) -> dict:
                link(proj / place, out)
                return change
            return make

        def linked_part(proj: Path, out: Path) -> dict:
            """Path.rglob enters a junction but not a symbolic folder link, so link the file itself there."""
            if os.name == "nt":
                link(proj / "docs/eng/sub", out / "eng")
            else:
                (proj / "docs/eng/sub").mkdir()
                (proj / "docs/eng/sub/f.md").symlink_to(out / "eng/f.md")
            return {}

        def moved_adoption(proj: Path) -> None:
            leads_out(lambda _proj, _out: {})(proj)
            shutil.move(proj / "docs/adoption", proj.parent / "out/adoption")
            link(proj / "docs/adoption", proj.parent / "out/adoption")

        outside = {
            "main": lambda proj, out: {"main": "../out/main.md"},
            "main-absolute": lambda proj, out: {"main": str(out / "main.md")},
            "installed": lambda proj, out: {"installed": "docs/../../out/eng"},
            "installed-absolute": lambda proj, out: {"installed": str(out / "eng")},
            "deviations": lambda proj, out: {"deviations": "../out/deviations.txt"},
            "copies": lambda proj, out: {"copies": {"../out/h.py": "modules/p/tools/h.py"}},
            "copies-absolute": lambda proj, out: {"copies": {str(out / "h.py"): "modules/p/tools/h.py"}},
            "main-linked": linked("shared", {"main": "shared/main.md"}),
            "installed-linked": linked("shared", {"installed": "shared/eng"}),
            "installed-part-linked": linked_part,
        }
        for name, change in outside.items():
            upstream_files = [outward, outward_new]
            if name == "installed-part-linked":
                upstream_files = [{**files, "modules/p/instructions/sub/f.md": files["modules/p/instructions/f.md"]}
                                  for files in upstream_files]
            scenario(f"outside-{name}", *upstream_files, mine("# X\n\nOld.\n"), prepare=leads_out(change))
        scenario("outside-manifest-linked", outward, outward_new, mine("# X\n\nOld.\n"), prepare=moved_adoption)
        scenario("outside-plan", outward, outward_new, mine("# X\n\nOld.\n"), command="plan",
                 prepare=leads_out(outside["main"]))
        scenario("inside-absolute", outward, outward_new, mine("# X\n\nOld.\n"), prepare=leads_out(
            lambda proj, out: {"installed": str(proj / "docs/eng"), "main": "docs/../AGENTS.md"}))

        init_outside = [pool.submit(run, spread, "init", "--manifest", "refused.json", "--revision", base,
                            *(part for flag, value in {"--main": "AGENTS.md", "--installed": "docs/engineering",
                                                       **bad}.items() for part in (flag, value)))
                        for bad in ({"--main": "../project/AGENTS.md"}, {"--installed": "../project/docs/engineering"},
                                    {"--deviations": "../project/docs/adoption/deviations.txt"},
                                    {"--copy": "../elsewhere/helper.py=modules/one/tools/helper.py"})]

        pool.shutdown()

        def kept_in(name: str) -> bool:
            """The run was refused, and neither the project nor a file outside it changed."""
            rc, output, proj, changed = cases[name].result()
            out = proj.parent / "out"
            same_pins = load(proj / "docs/adoption/praxevant.json") == load(proj.parent / "manifest-before.json")
            return (rc == 2 and "outside the project" in output and not changed and same_pins
                    and all(read(out / rel) == text for rel, text in out_files.items()))

        inside_rc, _, inside_proj, _ = cases["inside-absolute"].result()
        _, left_out_said, left_out, _ = cases["row-left-out"].result()
        left_out, there_all = read(left_out / "AGENTS.md"), read(cases["row-installed"].result()[2] / "AGENTS.md")
        moved_rc, moved_out, moved, _ = cases["moved"].result()
        sections_rc, _, sections, _ = cases["sections"].result()
        tail_rc, tail_out, tail, _ = cases["tail"].result()
        ours_rc, ours_out, ours, ours_changed = cases["ours"].result()
        both_rc, both_out, _, both_changed = cases["both-removed"].result()
        far_rc, _, far, _ = cases["far"].result()
        mixed_rc, _, mixed_eol, _ = cases["mixed-endings"].result()
        bom_rc, _, bom, _ = cases["bom"].result()
        wrap_rc, wrap_out, _, wrap_changed = cases["wrapped-placeholder"].result()
        nest_rc, _, nest, _ = cases["nested"].result()
        latin_rc, latin_out, _, latin_changed = cases["not-utf8"].result()
        disagree_rc, disagree_out, _, disagree_changed = cases["fills-disagree"].result()
        order_rc, _, order, _ = cases["fills-in-order"].result()
        ids_rc, ids_out, ids, _ = cases["rule-ids"].result()
        unpaired_rc, _, unpaired, _ = cases["unpaired"].result()
        values_rc, values_out, _, values_changed = cases["filled-removal"].result()
        apart_rc, _, apart, _ = cases["removals-apart"].result()
        dev_rc, dev_out, _, dev_changed = cases["deviations-not-utf8"].result()
        dropped_rc, dropped_out, _, dropped_changed = cases["dropped-rewritten"].result()
        dropped_dev_rc, dropped_dev_out, _, _ = cases["dropped-rewritten-deviation"].result()
        curly_rc, curly_out, _, _ = cases["curly-deviation"].result()
        tight_rc, _, tight, _ = cases["tight-list"].result()
        after_list_rc, _, after_list, _ = cases["after-list"].result()
        twice_rc, _, twice_proj, _ = cases["duplicates"].result()
        rewritten_rc, rewritten_out, _, rewritten_changed = cases["reworded-rewritten"].result()
        reworded_rc, reworded_out, _, reworded_changed = cases["removed-reworded"].result()
        carried_rc, _, carried, _ = cases["fill-through-rewrite"].result()
        two_rc, two_out, two, _ = cases["two-inserted"].result()
        paired_rc, paired_out, _, paired_changed = cases["removed-then-changed"].result()
        own_next_rc, _, own_next, _ = cases["insert-before-own"].result()
        own_item_rc, _, own_item, _ = cases["insert-before-own-item"].result()
        own_tight_rc, _, own_tight, _ = cases["insert-before-own-tight"].result()
        joined_rc, _, joined, _ = cases["removal-between-paragraphs"].result()
        swap_rc, swap_out, swapped, _ = cases["swap-reported"].result()
        part_swap_rc, part_swap_out, _, _ = cases["swap-part-removed"].result()
        moved_own_rc, moved_own_out, _, moved_own_changed = cases["moved-reworded"].result()
        pillar_rc, pillar_out, _, pillar_changed = cases["unknown-pillar"].result()
        kept_rc, kept_out, kept, kept_changed = cases["record-kept"].result()
        settings_rc, settings_out, settings_proj, _ = cases["settings"].result()
        displaced_rc, _, displaced_proj, _ = cases["moved-and-displaced"].result()
        blocks = [cases[f"block-{n}"].result() for n in range(3)]

        def merged(base_text: str, new_text: str, mine_text: str) -> str:
            doc = Doc(mine_text.encode("utf-8"))
            changes, _ = merge("x.md", Doc(base_text.encode("utf-8")), Doc(new_text.encode("utf-8")), doc, [],
                               Report("x.md", "x.md"))
            return doc.render(apply_edits(doc, changes)).decode("utf-8")

        # The project ended upstream's list or table with an entry of its own; new text goes below that entry.
        own_last = merged("# A\n\n- one\n\n## B\n", "# A\n\n- one\n\nNever:\n- x\n\n## B\n",
                          "# A\n\n- one\n- ours\n  goes on\n- ours too\n\n## B\n")
        own_row = merged("# A\n\n| a |\n\n## B\n", "# A\n\n| a |\n\nNever.\n\n## B\n", "# A\n\n| a |\n| ours |\n\n## B\n")
        own_apart = merged("# A\n\n- one\n\n## B\n", "# A\n\n- one\n\nNever.\n\n## B\n",
                           "# A\n\n- one\n\n- ours\n\n## B\n")
        # Upstream renames an option and leaves its compiled line as it is.
        renamed_new = settings_base.replace("**Ask (default)**", "**Ask first (default)**")
        renamed = Report("AGENTS.md", "AGENTS.md")
        renamed_edits = merge_settings(settings_base, renamed_new, Doc(
            b"- Outside: ask first; stop by PID (inferred 2026-01-02). [X-OUT]\n- Outside: our own words.\n"),
            set(), renamed)
        # Upstream words the marker of every option differently and leaves the rest of each line as it is.
        remarked = Report("AGENTS.md", "AGENTS.md")
        remarked_edits = merge_settings(settings_base, settings_base.replace("/ inferred>", "/ inferred <date>>"), Doc(
            b"- Outside: ask first; stop by PID (inferred 2026-01-02). [X-OUT]\n- Outside: our own words.\n"),
            set(), remarked)

        expected = {
            "a marker worded differently is no change": not (
                remarked_edits or remarked.agent or remarked.applied or remarked.notes),
            "insert below the project's own last items": own_last == (
                "# A\n\n- one\n- ours\n  goes on\n- ours too\n\nNever:\n- x\n\n## B\n"),
            "insert below the project's own last row": own_row == "# A\n\n| a |\n| ours |\n\nNever.\n\n## B\n",
            "insert above the project's own later list": own_apart == "# A\n\n- one\n\nNever.\n\n- ours\n\n## B\n",
            "renamed setting option is no change": not renamed_edits and not renamed.agent and not renamed.notes,
            "init detects pillars": made.get("pillars") == {"one": base, "two": base} and init_rc == 0,
            "init records paths": (made.get("main"), made.get("installed"), made.get("deviations"), made.get("revision"))
                                  == ("AGENTS.md", "docs/engineering", "docs/adoption/deviations.txt", base),
            "init detects copies": made.get("copies") == {"docs/adoption/edited.py": "modules/one/tools/edited.py",
                                                          "docs/adoption/helper.py": "modules/one/tools/helper.py"},
            "init finds copies anywhere in the project only": (
                spread_rc == 0 and spread_made.get("copies") == {"tools/helper.py": "modules/one/tools/helper.py"}),
            "init names a script it did not count": (
                "tools/edited.py is named like modules/one/tools/edited.py" in spread_out),
            "init refuses to overwrite": refused,
            "plan writes nothing": plan_rc == 1 and not plan_wrote,
            "plan exits 0 when clean": part_plan_rc == 0,
            "replace with upstream wrapping": "A rule that changed upstream, now wrapped\nover two lines. [ONE-A]" in got_work,
            "insert after a kept unit": "Keep this line.\n\nA new rule after the kept line. [ONE-NEW]\n\n" in got_work,
            "insert into a list": "- Second item.\n- Third item.\n\n" in got_work,
            "delete with its separator": "Drop this rule." not in got_work and "\n\n\n" not in got_work,
            "placeholder fill carried": "The branch is `trunk`. Merge there once checks pass. [ONE-PH]" in got_work,
            "file fill for an inserted placeholder": "Delete merged branches from `trunk`. [ONE-DEL]" in got_work,
            "new placeholder is a conflict": ("Run the checks. [ONE-CMD]" in got_work
                                              and "new placeholder `<command>` needs a value" in apply_out),
            "customized unit is a conflict": ("A rule we rewrote our way. [ONE-B]" in got_work
                                              and "conflict: upstream changed text your copy words differently\n"
                                                  "      base: A rule the project rewrote. [ONE-B]" in apply_out
                                              and "new: A rule the project rewrote, changed upstream. [ONE-B]" in apply_out),
            "recorded deviation to review": "recorded deviation: review" in apply_out and "Deviated rule" not in got_work,
            "own units untouched": got_work.endswith("Our own closing paragraph.\n"),
            "whole merged file": got_work == expected_work,
            "insert at the start": read(project / "docs/engineering/start.md")
                                   == "A rule now first.\n\nOpening rule.\n\nSecond rule.\n",
            "list item to paragraph": read(project / "docs/engineering/kinds.md")
                                      == "# Kinds\n\n- a\n\nA paragraph now.\n\nTail.\n",
            "line endings kept": (project / "docs/engineering/crlf.md").read_bytes()
                                 == b"# Crlf\r\n\r\nNew text.\r\n\r\nKeep.",
            "unchanged file untouched": (read(project / "docs/engineering/same.md")
                                         == "# Same\n\nOur own wording of an unchanged file.\n"
                                         and "unchanged upstream" in apply_out),
            "unpaired change whole or not at all": (
                read(project / "docs/engineering/swap.md") == "# Swap\n\nPlain old sentence here.\n\nEnd.\n"
                and "new placeholder `<tool>` needs a value" in apply_out),
            "already applied": "already applied" in apply_out and "Old wording" not in apply_out,
            "new upstream file reported": "new upstream file: added.md" in apply_out,
            "removed upstream file reported": "upstream file removed: gone.md" in apply_out,
            "renamed upstream file reported": "upstream file renamed: old-name.md -> new-name.md" in apply_out,
            "setting line updated with marker": "stop by PID, never by name (inferred 2026-01-02, awaiting owner" in got_main,
            "customized setting is a conflict": ("push back (chosen 2026-01-02)" in got_main
                                                 and "setting line differs from every upstream option" in apply_out),
            "new setting reported": ("new setting: 3. Tempo · X-TEMPO" in apply_out
                                     and "default: Tempo: steady (<chosen <date> / inferred>). [X-TEMPO]" in apply_out
                                     and "Tempo" not in got_main),
            "template change in main file": got_main == expected_main,
            "row for a file left out is reported, not added": (
                left_out == rerouted.replace("`<Project>`", "Demo").replace("| Using g | `g.md` |\n", "")
                and "names g.md, which your copy leaves out" in left_out_said),
            "row for an installed file added": there_all == rerouted.replace("`<Project>`", "Demo"),
            "copy updated": ((project / "docs/adoption/helper.py").read_bytes() == b"print('v2')\n"
                             and "written with upstream's line endings" in apply_out),
            "edited copy is a conflict": (read(project / "docs/adoption/edited.py") == "print('mine')\n"
                                          and "local copy differs from upstream" in apply_out),
            "apply exit code": apply_rc == 1,
            "summary line": "change(s) in" in apply_out and "left for the agent; pillars updated: one, two" in apply_out,
            "manifest pins updated": (applied_manifest.get("pillars") == {"one": "v9", "two": "v9"}
                                      and applied_manifest.get("revision") == "v9"),
            "record drafted": ("| one | " + base in record and "| v9 |" in record
                               and "docs/engineering/work.md" in record and "Left for the agent" in record),
            "record keeps texts as code": ("- base: `A rule the project rewrote. [ONE-B]`" in record
                                           and "`` Run `<command>` before merging. [ONE-CMD] ``" in record),
            "old revision named": (f"names the old revision {base[:7]}" in apply_out
                                   and f"Adopted at `{base}`." in got_main),
            "unchanged files listed once": ("unchanged upstream: 1 file(s): docs/engineering/same.md" in apply_out
                                            and "== docs/engineering/same.md" not in apply_out),
            "re-run applies nothing": rerun_rc == 0 and "applied 0 change(s)" in rerun_out,
            "partial update limited": (part_rc == 0 and part_changed == {"docs/engineering/two.md",
                                                                          "docs/adoption/praxevant.json"}
                                       and part_manifest.get("pillars") == {"one": base, "two": "v9"}
                                       and part_manifest.get("revision") == base),
            "error writes nothing": broken_rc == 2 and broken_after == broken_before,
            "init records a moving ref as its commit": (moving.get("revision") == base
                                                        and moving.get("pillars", {}).get("one") == base),
            "moved unit kept": moved_rc == 0 and got(moved) == (rows + "| Beta | b.md |\n| Alpha | a.md |\n"
                                                              "| Gamma | c.md |\n").encode(),
            "sections swapped": sections_rc == 0 and got(sections) == b"# T\n\n## B\n\nB text.\n\n## A\n\nA text.\n",
            "adjacent removals at the end": tail_rc == 0 and got(tail) == b"# T\n\nKeep.\n",
            "own unit never matched out of place": (not ours_changed and "Build: never" in got(ours).decode()
                                                    and ours_rc == 0 and "already applied" in ours_out),
            "removed on both sides": both_rc == 0 and not both_changed and "already applied: Gone." in both_out,
            "unit the project moved": far_rc == 0 and got(far) == b"# T\n\nThe B rule, new wording.\n\nA.\n\nC.\n",
            "mixed line endings kept": mixed_rc == 0 and got(mixed_eol) == b"# M\r\n\r\nThe rule, new text.\n\nKeep.\r\n",
            "byte-order mark kept": bom_rc == 0 and got(bom) == "\ufeff# B\n\nNew.\n".encode(),
            "wrapped placeholder left": (wrap_rc == 1 and not wrap_changed
                                         and "placeholder wraps across lines" in wrap_out),
            "nesting kept": nest_rc == 0 and got(nest) == b"# L\n\n- Parent.\n    - Child rule, changed.\n",
            "file not UTF-8 is an error": (latin_rc == 2 and not latin_changed and "not UTF-8" in latin_out
                                           and "Traceback" not in latin_out),
            "disagreeing fills not used": (disagree_rc == 1 and not disagree_changed
                                           and "new placeholder `<tool>` needs a value" in disagree_out),
            "several fills kept in order": order_rc == 0 and got(order) == b"# O\n\nCopy `a.txt` to `b.txt` now.\n",
            "same rule IDs pair": (ids_rc == 1 and b"Begin every task by reading the brief aloud. [R-ONE]" in got(ids)
                                   and b"Our second rule. [R-TWO]" in got(ids)),
            "unrelated units not paired": unpaired_rc == 0 and got(unpaired) == b"# C\n\nCherries grow on trees.\n",
            "removed text with the project's values left": (
                values_rc == 1 and not values_changed and "holds your values: `docs/plan.md`" in values_out),
            "removals apart meeting at the end": apart_rc == 0 and got(apart) == b"# T\n\nKeep.\n",
            "deviations file not UTF-8 is an error": (dev_rc == 2 and not dev_changed and "deviations.txt" in dev_out
                                                      and "Traceback" not in dev_out),
            "rewrite of a unit the project removed left": (
                dropped_rc == 1 and not dropped_changed
                and "conflict: upstream rewrote text your copy removed" in dropped_out),
            "rewrite of a removed unit with a deviation": (dropped_dev_rc == 1
                                                           and "recorded deviation: review" in dropped_dev_out),
            "deviation copied with its typography": curly_rc == 1 and "recorded deviation: review" in curly_out,
            "insert into a tight list": tight_rc == 0 and got(tight) == b"# A\n\n- two\n- one\n- three\n",
            "insert after a list item": after_list_rc == 0 and got(after_list) == b"# A\n\n- one\n- two\n\nNext.\n",
            "duplicate units counted": (twice_rc == 0 and got(twice_proj)
                                        == b"# A\n\nOne.\n\nSee above.\n\nTwo.\n\nSee above.\n"),
            "rewrite of reworded text left": (rewritten_rc == 1 and not rewritten_changed
                                              and "your copy words differently" in rewritten_out),
            "removal of reworded text left": (reworded_rc == 1 and not reworded_changed
                                              and "conflict: upstream removed text your copy words differently"
                                              in reworded_out),
            "fill carried through a rewrite": (carried_rc == 0 and got(carried)
                                               == b"# B\n\nEvery night, back up `backups/` offsite with the vault tool.\n"),
            "each inserted unit reported": (two_rc == 0 and "inserted: B one." in two_out
                                            and "inserted: B two." in two_out
                                            and got(two) == b"# T\n\nA.\n\nB one.\n\nB two.\n\nC.\n"),
            "change to a unit the project removed left": (
                paired_rc == 1 and not paired_changed and "conflict: upstream rewrote text your copy removed" in paired_out),
            "insert before the project's own paragraph": (
                own_next_rc == 0 and got(own_next) == b"# A\n\nPara.\n\n- a\n\nOurs.\n\n- b\n"),
            "insert before the project's own item": (own_item_rc == 0
                                                     and got(own_item) == b"# A\n\n- one\n- two\n- ours\n\nNext.\n"),
            "insert before own text without a gap": (own_tight_rc == 0
                                                     and got(own_tight) == b"# A\n\n- a\n\nOurs.\n\nNext.\n"),
            "whole tight list or table removed": (
                [b[0] for b in blocks] == [0, 0, 0]
                and [got(b[2]) for b in blocks] == [b"# T\n\nKeep.\n", b"# T\n\nKeep.\n", b"Keep.\n"]),
            "moved unit whose old place is rewritten": (
                displaced_rc == 0 and got(displaced_proj) == b"# A\n\nZinc ochre amber ivory delta heron.\n\nWillow.\n\nMaple."
                                                             b"\n\nXenon zinc ochre amber ivory heron.\n\nEnd.\n"),
            "removal keeps paragraphs apart": joined_rc == 0 and got(joined) == b"Alpha.\n\nBeta.\n",
            "rewrite reports every unit": (
                swap_rc == 0 and "replaced: Alpha old. / Beta old. -> Xylophone new. / Yak new." in swap_out
                and got(swapped) == b"# A\n\nKeep.\n\nXylophone new.\n\nYak new.\n\nEnd.\n"),
            "rewrite reports only units held": (part_swap_rc == 0 and "replaced: Beta old. -> Xylophone new." in part_swap_out
                                                and "already applied: Alpha old." in part_swap_out),
            "removed text moved and reworded left": (
                moved_own_rc == 1 and not moved_own_changed and "already applied" not in moved_own_out
                and "conflict: upstream removed text your copy words differently" in moved_own_out),
            "unknown pillar refused": pillar_rc == 2 and not pillar_changed and "nosuch" in pillar_out,
            "record not overwritten": (kept_rc == 2 and not kept_changed
                                       and (kept / "notes.md").read_text(encoding="utf-8") == "Our notes.\n"),
            "setting option removed upstream": "upstream no longer offers this setting option" in settings_out,
            "new placeholder in a setting": "new placeholder <things> needs a value" in settings_out,
            "setting the template also changed": (settings_rc == 1
                                                  and "also changed by the project template" in settings_out),
            **{f"path outside the project refused: {name[len('outside-'):]}": kept_in(name)
               for name in cases if name.startswith("outside-")},
            "absolute path inside the project": (inside_rc == 0 and got(inside_proj) == b"# X\n\nNew.\n"
                                                 and "A new rule." in read(inside_proj / "AGENTS.md")),
            "init refuses paths outside the project": (
                all(rc == 2 and "outside the project" in output
                    for rc, output in (done.result() for done in init_outside))
                and not (spread / "refused.json").exists()),
            "plain words are not options": ("new setting: 3. Tempo · X-TEMPO" in settings_out
                                            and "new setting option" not in settings_out
                                            and "Scope by adoption set" not in settings_out),
        }
    failed = [name for name, ok in expected.items() if not ok]
    for name in failed:
        print(f"FAILED: {name}")
    print(f"self-test {'failed' if failed else 'passed'}: {len(expected) - len(failed)}/{len(expected)} cases")
    return 2 if failed else 0


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)

    def common(sub: argparse.ArgumentParser) -> None:
        sub.add_argument("--praxevant", type=Path, required=True,
                         help="a Git clone of Praxevant holding the pinned revisions and the target")
        sub.add_argument("--manifest", default=DEFAULT_MANIFEST,
                         help=f"the install manifest (default {DEFAULT_MANIFEST})")
        sub.add_argument("--root", type=Path, default=Path("."),
                         help="the project's repository root; relative paths are taken from it (default .)")

    first = commands.add_parser("init", help="write a manifest for an existing adoption")
    common(first)
    first.add_argument("--main", dest="main_path", required=True, help="the main file, such as AGENTS.md")
    first.add_argument("--installed", required=True, help="the folder the task files are in")
    first.add_argument("--revision", required=True, help="the revision the adoption is pinned to")
    first.add_argument("--deviations", help="the project's deviations file, read by compare_installed.py")
    first.add_argument("--copy", action="append", metavar="PROJECT_PATH=UPSTREAM_PATH",
                       help="a copied helper script and its upstream path; repeat for each")
    first.add_argument("--output", help="where to write the manifest (default --manifest)")
    first.add_argument("--source", default=DEFAULT_SOURCE, help=f"the Praxevant repository (default {DEFAULT_SOURCE})")
    first.add_argument("--force", action="store_true", help="overwrite an existing manifest")
    for name, text in (("plan", "list what an update would change, writing nothing"),
                       ("apply", "apply what applies cleanly and list what is left")):
        sub = commands.add_parser(name, help=text)
        common(sub)
        sub.add_argument("--to", required=True, help="the revision to update to, such as a release tag")
        sub.add_argument("--pillars", help="update only these pillars, comma-separated")
        which = sub.add_mutually_exclusive_group()
        which.add_argument("--main", dest="main_flag", action="store_true",
                           help="also update the main file when --pillars is given")
        which.add_argument("--no-main", action="store_true", help="leave the main file alone")
        if name == "apply":
            sub.add_argument("--record", help="write a draft Markdown update section to this file")
            sub.add_argument("--force", action="store_true", help="overwrite an existing --record file")
    args = parser.parse_args()
    # Instruction files hold characters a console or pipe may not, such as Windows' cp1252;
    # escape those rather than stop part-way through the report.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    root = args.root.resolve()
    try:
        if args.command == "init":
            return init(args, root)
        return update(args, root, write=args.command == "apply")
    except (UpdateError, UnicodeDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
