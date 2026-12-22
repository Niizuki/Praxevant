#!/usr/bin/env python3
"""Check a project's Markdown links, heading anchors and code-span paths.

Reference script for Folio's FOLIO-CHECK (modules/folio/instructions/documentation.md).
It parses each document with cmark-gfm, the parser GitHub renders Markdown with,
and reads links, headings and code spans from the rendered page. Run it inside
the project's Git checkout:

    python check_links.py [PATH ...] [--code-paths] [--skip-path PATH ...]
    python check_links.py --self-test

PATH is a Markdown file or a folder, from the current folder or absolute; the
default is every Markdown file in the checkout that Git tracks or would add. A
PATH that holds no such file is an error, not a clean result. It reports:

    LINK-UNTRACKED a relative link's target is not tracked by Git with that exact case
    ANCHOR         a link names a heading the target document does not have
    LINK-RENDER    link syntax renders as plain text, as with a raw space or an undefined label
    PATH-UNTRACKED with --code-paths, a path written as code is not tracked with that case

It does not check links to other sites, files other than `.md`, anchors in
anything but Markdown, line numbers such as `#L3`, or link syntax and code paths
inside code blocks. Heading anchors follow GitHub's; another renderer may differ.

--skip-path names a path that code spans may cite although it lives in another
repository, such as a file in an adopting project. Exit codes: 0 no findings,
1 findings, 2 error, nothing to read or self-test failure. It needs the
`cmarkgfm` package; install it into a virtual environment in the system temp
folder, not globally:

    python -m venv <temp>/venv && <temp>/venv/bin/pip install cmarkgfm
"""
from __future__ import annotations

import argparse
import posixpath
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

try:
    import cmarkgfm
    from cmarkgfm.cmark import Options
except ImportError:  # pragma: no cover - reported in main()
    cmarkgfm = None

# Link syntax left in rendered text: an inline link, a reference link with a
# label, or a link with a space before its destination.
UNRENDERED = re.compile(r"\]\([^)\n]*\)|\]\[[^\]\n]+\]|\] \([^\s)]+\)")
SCHEME = re.compile(r"[a-z][a-z0-9+.-]*:", re.I)
CODE_PATH = re.compile(r"(?:[\w.-]+/)+[\w-][\w.-]*\.[A-Za-z0-9]+")
LINE_REFERENCE = re.compile(r"L\d+(?:C\d+)?(?:-L\d+(?:C\d+)?)?")
HEADINGS = ("h1", "h2", "h3", "h4", "h5", "h6")


@dataclass(frozen=True)
class Finding:
    code: str
    path: str
    message: str

    def __str__(self) -> str:
        return f"{self.code:<14} {self.path}: {self.message}"


def slugify(heading: str) -> str:
    """Approximate GitHub's anchor for a heading's rendered text."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def anchors_of(text: str) -> set[str]:
    """The anchors a document offers: its headings' and those its HTML places."""
    page = rendered(text)
    seen: dict[str, int] = {}
    result = set(page.placed)
    for heading in page.headings:
        base = slugify(heading)
        count = seen.get(base, 0)
        seen[base] = count + 1
        result.add(base if count == 0 else f"{base}-{count}")
    return result


def tracked_folders(tracked: set[str]) -> set[str]:
    folders = {posixpath.dirname(name) for name in tracked}
    while missing := {posixpath.dirname(f) for f in folders} - folders:
        folders |= missing
    return folders


class _Rendered(HTMLParser):
    """Links, headings, code spans and the plain text outside code, read from rendered HTML."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.targets: list[str] = []
        self.text: list[str] = []
        self.headings: list[str] = []
        self.placed: set[str] = set()
        self.spans: list[str] = []
        self.in_code = 0
        self.in_pre = 0
        self.in_heading = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag in HEADINGS:
            self.in_heading = True
            self.headings.append("")
        if tag in ("code", "pre"):
            self.in_code += 1
            self.text.append("\n")
            if tag == "pre":
                self.in_pre += 1
            elif not self.in_pre:
                self.spans.append("")
        self.placed.update(v for v in (values.get("id"), values.get("name") if tag == "a" else None) if v)
        target = values.get("href") if tag == "a" else values.get("src") if tag == "img" else None
        if target is not None:
            self.targets.append(target)

    def handle_endtag(self, tag: str) -> None:
        if tag in HEADINGS:
            self.in_heading = False
        if tag in ("code", "pre") and self.in_code:
            self.in_code -= 1
        if tag == "pre" and self.in_pre:
            self.in_pre -= 1

    def handle_data(self, data: str) -> None:
        if self.in_heading:
            self.headings[-1] += data
        if not self.in_code:
            self.text.append(data)
        elif not self.in_pre:
            self.spans[-1] += data


def rendered(text: str) -> _Rendered:
    html = cmarkgfm.github_flavored_markdown_to_html(text, options=Options.CMARK_OPT_UNSAFE)
    reader = _Rendered()
    reader.feed(html)
    reader.close()
    return reader


def check_tracked_links(texts: dict[str, str], tracked: set[str], root: Path) -> list[Finding]:
    """Links must render, reach a tracked file with exact case and name a heading there."""
    folders = tracked_folders(tracked)
    anchors: dict[str, set[str]] = {}
    findings = []
    for name, text in texts.items():
        page = rendered(text)
        # Join the text across tags, as an autolink can split unrendered syntax,
        # but never across code, which holds link syntax on purpose.
        for match in UNRENDERED.finditer("".join(page.text)):
            findings.append(Finding("LINK-RENDER", name, f"not rendered as a link: {match.group(0)}"))
        for href in page.targets:
            if SCHEME.match(href) or href.startswith("//"):
                continue
            address, _, fragment = href.partition("#")
            target, fragment = unquote(address.partition("?")[0]), unquote(fragment)
            folder = "" if target.startswith("/") else posixpath.dirname(name)
            path = posixpath.normpath(posixpath.join(folder, target.lstrip("/"))) if target else name
            if target and path not in tracked and path.rstrip("/") not in folders:
                findings.append(Finding("LINK-UNTRACKED", name, f"{target} is not tracked with that case"))
                continue
            if fragment and path.endswith(".md") and not LINE_REFERENCE.fullmatch(fragment):
                if path not in anchors:
                    source = texts.get(path)
                    if source is None and (root / path).is_file():
                        source = read(root, path)
                    anchors[path] = anchors_of(source or "")
                if fragment not in anchors[path]:
                    findings.append(Finding("ANCHOR", name, f"no heading for {href}"))
    return findings


def check_code_paths(texts: dict[str, str], tracked: set[str], skip: set[str] | frozenset[str] = frozenset()) -> list[Finding]:
    """A path written as code must name a tracked file or folder, as a link would."""
    entries = tracked | tracked_folders(tracked)
    findings = []
    for name, text in texts.items():
        folder = posixpath.dirname(name)
        bases = [folder]
        while bases[-1]:
            bases.append(posixpath.dirname(bases[-1]))
        for path in filter(CODE_PATH.fullmatch, rendered(text).spans):
            first = path.split("/")[0]
            if first in (".", ".."):
                anchored = [folder]
            else:
                anchored = [b for b in bases if posixpath.join(b, first) in entries]
            if not anchored or path in skip:
                continue
            if not any(posixpath.normpath(posixpath.join(b, path)) in entries for b in anchored):
                findings.append(Finding("PATH-UNTRACKED", name, f"`{path}` is not tracked with that case"))
    return findings


def git_output(root: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True).stdout.decode("utf-8")


def git_files(root: Path, *args: str) -> list[str]:
    return [name for name in git_output(root, "ls-files", "-z", *args).split("\0") if name]


def read(root: Path, name: str) -> str:
    try:
        return (root / name).read_text(encoding="utf-8")
    except UnicodeDecodeError as error:
        raise ValueError(f"{name} is not UTF-8: {error}") from error


def check(start: Path, paths: list[str] | None = None, *, code_paths: bool = False,
          skip: set[str] | frozenset[str] = frozenset(), read_names: list[str] | None = None) -> list[Finding]:
    """Check the Markdown files under the given paths (default: all) of the Git checkout that holds start.

    Paths are relative to start or absolute. Raises ValueError where a path holds nothing to read.
    """
    root = Path(git_output(start, "rev-parse", "--show-toplevel").rstrip("\r\n"))
    prefix = git_output(start, "rev-parse", "--show-prefix").rstrip("\r\n")
    tracked = set(git_files(root))
    names = [n for n in sorted(set(git_files(root, "--cached", "--others", "--exclude-standard", "*.md")))
             if (root / n).is_file()]
    if not names:
        raise ValueError(f"no Markdown file (.md) to read in {root}")
    if paths:
        chosen: set[str] = set()
        for given in paths:
            if Path(given).is_absolute():
                try:
                    wanted = Path(given).resolve().relative_to(root.resolve()).as_posix()
                except ValueError:
                    raise ValueError(f"{given} is outside the checkout {root}") from None
            else:
                wanted = posixpath.normpath(posixpath.join(prefix, given.replace("\\", "/")))
            found = {n for n in names if wanted == "." or n == wanted or n.startswith(wanted + "/")}
            if not found:
                raise ValueError(f"{given} holds no Markdown file (.md) that Git tracks or would add")
            chosen |= found
        names = sorted(chosen)
    texts = {n: read(root, n) for n in names}
    if read_names is not None:
        read_names += names
    findings = check_tracked_links(texts, tracked, root)
    if code_paths:
        findings += check_code_paths(texts, tracked, skip)
    return findings


def self_test() -> int:
    """Seed one fault per case into a temporary checkout and require exactly its finding."""
    clean = {
        "README.md": "# Project\n\n## Getting started\n\nSee [docs](docs/guide.md#setup), [the folder](docs/),"
                     " [the site](https://example.com/a) and `docs/guide.md`.\n\n```text\n[not a link](missing.md)\n```\n",
        "docs/guide.md": "# Guide\n\n## Setup\n\nBack to [the start](../README.md#getting-started).\n\n## Setup\n\n"
                         "The second one is [here](#setup-1).\n",
    }
    cases = [
        ("LINK-UNTRACKED", "docs/guide.md", "[Wrong case](../readme.md)"),
        ("LINK-UNTRACKED", "docs/guide.md", "[Never added](missing.md)"),
        ("LINK-UNTRACKED", "README.md", "See [the record][rec].\n\n[rec]: docs/missing-reference.md"),
        ("LINK-UNTRACKED", "README.md", "| a | b |\n| --- | --- |\n| [In a cell](docs/cell.md) | x |"),
        ("LINK-UNTRACKED", "README.md", '<p><a href="docs/html.md">In HTML</a></p>'),
        ("LINK-UNTRACKED", "README.md", "![Picture](docs/picture.svg)"),
        ("ANCHOR", "README.md", "[No such heading](docs/guide.md#install)"),
        ("ANCHOR", "docs/guide.md", "[Third setup](#setup-2)"),
        ("LINK-RENDER", "README.md", "[Stage 7](Stage 7 - world.md)"),
        ("LINK-RENDER", "README.md", "See [the plan][no-such-label]."),
        ("LINK-RENDER", "README.md", "See [the plan] (docs/guide.md)."),
        ("ANCHOR", "README.md", "```text\n## Not a heading\n```\n\n[Fenced](#not-a-heading)"),
        ("LINK-UNTRACKED", "docs/guide.md", "[Not at the root](/guide.md)"),
        ("PATH-UNTRACKED", "README.md", "Open `docs/Guide.md`."),
        ("PATH-UNTRACKED", "docs/guide.md", "See `../READ-ME.md`."),
    ]
    valid = [
        ("README.md", "Underlined\n----------\n\n[Underlined](#underlined)"),
        ("README.md", "  ## Indented heading\n\n[Indented](#indented-heading)"),
        ("README.md", "## With _emphasis_ and `code`\n\n[Marked](#with-emphasis-and-code)"),
        ("README.md", "## A [linked](docs/guide.md) heading\n\n[Linked](#a-linked-heading)"),
        ("README.md", '<a id="placed"></a>\n\n[Placed](#placed) and <a name="old"></a>[old](#old)'),
        ("docs/guide.md", "[From the root](/docs/guide.md#setup)"),
        ("README.md", "[Plain view](docs/guide.md?plain=1) and [a line](docs/guide.md#L3) or [lines](docs/guide.md?plain=1#L3-L5)"),
        ("README.md", "[Another host](//example.com/x)"),
        ("README.md", "````text\n```\n`docs/fenced.md`\n```\n````"),
    ]
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        subprocess.run(["git", "config", "core.autocrlf", "false"], cwd=root, check=True)

        def write(files: dict[str, str]) -> None:
            for old in root.rglob("*.md"):
                old.unlink()
            for name, text in files.items():
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(text, encoding="utf-8", newline="\n")
            subprocess.run(["git", "add", "-A"], cwd=root, check=True)

        write(clean)
        if found := check(root, code_paths=True):
            print("self-test: the clean checkout has findings:", *found, sep="\n  ")
            failures += 1
        for code, name, fault in cases:
            files = dict(clean)
            files[name] = files[name] + "\n" + fault + "\n"
            write(files)
            found = check(root, code_paths=True)
            if [f.code for f in found] != [code] or found[0].path != name:
                print(f"self-test: seeding {fault!r} into {name} gave {[str(f) for f in found]}, expected one {code}")
                failures += 1
        for name, extra in valid:
            files = dict(clean)
            files[name] = files[name] + "\n" + extra + "\n"
            write(files)
            if found := check(root, code_paths=True):
                print(f"self-test: {extra!r} in {name} is valid, but gave:", *found, sep="\n  ")
                failures += 1
        write(clean)
        (root / "empty").mkdir()
        for start, paths in ((root, ["nosuch.md"]), (root, ["docs", "empty"]), (root, [str(root.parent)])):
            try:
                check(start, paths)
            except ValueError:
                continue
            print(f"self-test: {paths} read nothing, but passed")
            failures += 1
        for start, paths in ((root / "docs", None), (root / "docs", ["guide.md"]), (root, [str(root / "docs")])):
            if found := check(start, paths, code_paths=True):
                print(f"self-test: a run from {start.name} on {paths} gave:", *found, sep="\n  ")
                failures += 1
        (root / "docs/latin.md").write_bytes("# Caf\u00e9".encode("latin-1"))
        try:
            check(root)
        except ValueError as error:
            if "docs/latin.md" not in str(error):
                print(f"self-test: a file that is not UTF-8 is not named: {error}")
                failures += 1
        (root / "docs/latin.md").unlink()
        files = dict(clean)
        files["README.md"] += "\nThe adopting project keeps `docs/engineering/ui.md`.\n"
        write(files)
        if found := check(root, code_paths=True, skip={"docs/engineering/ui.md"}):
            print("self-test: --skip-path did not skip:", *found, sep="\n  ")
            failures += 1
        if found := check(root, ["docs"], code_paths=True):
            print("self-test: a path limited to docs/ still read README.md:", *found, sep="\n  ")
            failures += 1
        files = dict(clean)
        files["README.md"] += "\nA path written as code outside --code-paths: `docs/absent.md`.\n"
        write(files)
        if found := check(root):
            print("self-test: code paths were checked without --code-paths:", *found, sep="\n  ")
            failures += 1
    total = len(cases) + len(valid) + 11
    print(f"self-test: {total - failures}/{total} passed")
    return 2 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("paths", nargs="*", help="Markdown files or folders (default: all)")
    parser.add_argument("--code-paths", action="store_true", help="also check paths written as code")
    parser.add_argument("--skip-path", action="append", default=[], help="a code-span path that lives elsewhere")
    parser.add_argument("--root", type=Path, default=Path("."), help="the Git checkout (default: current folder)")
    parser.add_argument("--self-test", action="store_true", help="run the built-in self-test")
    args = parser.parse_args()
    if cmarkgfm is None:
        print("check_links.py needs the cmarkgfm package; see the module docstring.", file=sys.stderr)
        return 2
    if args.self_test:
        return self_test()
    names: list[str] = []
    try:
        findings = check(args.root.resolve(), args.paths, code_paths=args.code_paths, skip=set(args.skip_path),
                         read_names=names)
    except (subprocess.CalledProcessError, OSError, ValueError) as error:
        print(f"check_links.py: {error}", file=sys.stderr)
        return 2
    for finding in findings:
        print(finding)
    print(f"checked links in {len(names)} Markdown file(s): {len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
