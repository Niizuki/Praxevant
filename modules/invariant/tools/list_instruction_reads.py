#!/usr/bin/env python3
"""List, in order, the instruction files that a session's tool calls read.

Reference script for Invariant's in-use evaluation (modules/invariant/feedback.md).
It reads Claude Code transcripts, one JSON object per line, and counts a file as
read when a Read tool call opens it or a shell command reads it with cat, head,
tail, sed, awk, less, more, nl, type or Get-Content. Searches, listings, echoes,
edits and file names that appear only in tool results are not reads. File names
are matched on whole path segments, so a file read after `cd` into its folder
counts and a look-alike name does not. A file outside the folder the session
started in, or the project above it that holds the instruction files (found on
the machine running this script, not past the repository's root), such as
another repository's AGENTS.md, is not counted, unless it is
under a folder given with --root, such as a worktree a delegate made in the
temporary folder. A full path must name the instruction file itself in one of
those folders, so a file of the same name deeper in the tree does not count.

A command can read a file in ways no parser follows, such as through a variable,
`git show` or a script. So a tool result that shows the file's own text also
counts, marked "shown": at least three lines, each long enough to recognize and
held by no other instruction file across working-tree files and committed Git
history, with nothing else between them. Results of the edit and search tools
and diffs never count, and a search in the shell counts only where it prints
three such lines in a row. Matching committed Git history lets reads of versions
changed since the session still count.

    python list_instruction_reads.py --instructions AGENTS.md docs/engineering -- SESSION.jsonl...
    python list_instruction_reads.py --self-test

A folder given to --instructions stands for the Markdown files under it, with
paths relative to the current directory, which should be the checkout. Each
output line gives the tool call's number in the transcript, the tool, the file,
"part" when only part of it was read, and "shown" when only the result showed
it. For another harness, register an event adapter in ADAPTERS and pass
--harness <name>, keeping the self-test cases.
"""
import argparse
import json
import os
import re
import subprocess
import tempfile
import sys
from collections.abc import Callable, Iterable, Iterator
from pathlib import Path

READ_TOOLS = {"Read": "file_path", "NotebookRead": "notebook_path"}
SHELL_TOOLS = {"Bash", "PowerShell"}
# Their results show a file's lines without the agent having read it: an edited snippet or matches.
NOT_SHOWN = {"Edit", "MultiEdit", "Write", "NotebookEdit", "Grep", "Glob"}
# A diff shows lines around a change, not the file.
DIFF = re.compile(r"^(?:@@ |diff --git )", re.MULTILINE)
READERS = {"cat", "head", "tail", "sed", "awk", "less", "more", "nl", "type", "gc", "get-content"}
PARTIAL = {"head", "tail", "sed", "awk"}
LOOPS = {"for", "foreach", "foreach-object", "%"}
# Braces separate only when they stand alone, so `{a,b}.md` stays one word to expand.
SEPARATORS = re.compile(r";|&&|\|\||\||\n|[()]|(?<!\S)(?:[{}]|do|then)(?!\S)")
TOKEN = re.compile(r"""[^\s'"=]+""")
BRACES = re.compile(r"\{([^{}]*,[^{}]*)\}")
# Text shown in a tool result: a line counts toward a file when it is at least MIN_LINE
# characters long and no other instruction file holds it. A result shows a file when
# it holds MIN_RUN such lines of that file with no other text between them, and all
# of the file when that run covers WHOLE of the file's lines.
MIN_LINE, MIN_RUN, WHOLE = 25, 3, 0.9
# Git Bash on Windows shows the temporary folder as /tmp.
TEMP = tempfile.gettempdir() if os.name == "nt" else None
# A line number or a search's file and line number in front of a shown line.
NUMBERED = re.compile(r"^\s*(?:[\w./\\-]+[:-])?\d+(?:\t|→|:|-)")


def expand_braces(token: str) -> list[str]:
    match = BRACES.search(token)
    if not match:
        return [token]
    head, tail = token[:match.start()], token[match.end():]
    return [word for part in match.group(1).split(",") for word in expand_braces(head + part + tail)]


def matches(token: str, instructions: list[str]) -> list[str]:
    """Instruction files the token names, on whole path segments."""
    token = token.replace("\\", "/").removeprefix("./")
    whole = [f for f in instructions if token == f or token.endswith("/" + f)]
    if whole:
        return [max(whole, key=len)]
    # A shorter name, as after `cd` into the folder or in a loop's list.
    return [f for f in instructions if f.endswith("/" + token)]


def normalized(path: str) -> str:
    """One spelling for C:\\x, C:/x and /c/x, so paths from Windows and Git Bash compare."""
    path = os.path.expanduser(path).replace("\\", "/")
    if TEMP and re.match(r"/tmp(/|$)", path):
        path = TEMP.replace("\\", "/") + path[len("/tmp"):]
    return re.sub(r"^/([a-z])/|^([a-z]):/", "/", path.lower()).rstrip("/")


def checkout_of(folder: str, instructions: list[str]) -> str:
    """The project a session started in: the nearest folder at or above the start folder
    that holds one of the instruction files, not past the repository's root, so that a
    session started in a subfolder still counts the project's files. Looked up on the
    machine running this script; the start folder itself where it is not an absolute
    path that exists here, or where no such folder is found."""
    here = Path(folder)
    try:
        if not here.is_absolute() or not here.is_dir():
            return folder
        for candidate in (here, *here.parents):
            if any((candidate / name).is_file() for name in instructions):
                return str(candidate)
            if (candidate / ".git").exists():
                break
    except OSError:
        pass
    return folder


def absolute(path: str) -> bool:
    return re.match(r"[/\\~]|[A-Za-z]:[/\\]", path) is not None


def inside(path: str, roots: list[str]) -> bool:
    """False for an absolute path outside the session's checkout and the other roots
    given, such as another repository."""
    return not roots or not absolute(path) or relative(path, roots) is not None


def relative(path: str, roots: list[str]) -> str | None:
    """An absolute path relative to the root that holds it, or None outside every root."""
    full = normalized(path)
    for root in sorted(roots, key=len, reverse=True):
        if (full + "/").startswith(root + "/"):
            return full[len(root) + 1:]
    return None


def named(token: str, instructions: list[str], roots: list[str]) -> list[str]:
    """Instruction files a path names. An absolute path must be the file itself in a root,
    so another repository's AGENTS.md and a look-alike deeper in the checkout do not count."""
    if roots and absolute(token):
        rel = relative(token, roots)
        return [f for f in instructions if rel is not None and f.lower() == rel]
    return matches(token, instructions)


def shell_reads(command: str, instructions: list[str], roots: list[str]) -> Iterator[tuple[str, bool]]:
    # After brace expansion a comma separates a list, as in PowerShell's `Get-Content a.md, b.md`.
    words_of = [[part for t in TOKEN.findall(s) for w in expand_braces(t) for part in w.split(",") if part]
                for s in SEPARATORS.split(command)]
    verbs = [words[0].lower().rsplit("/", 1)[-1].removesuffix(".exe") if words else "" for words in words_of]
    reads = [v for v in verbs if v in READERS]
    if not reads:
        return
    partial = all(v in PARTIAL for v in reads)
    elsewhere = False
    for words, verb in zip(words_of, verbs):
        if verb in ("cd", "set-location", "pushd") and len(words) > 1:
            elsewhere = not inside(words[1], roots)
        if not words or elsewhere:
            continue
        if verb in READERS:
            names = words[1:]
        elif verb in LOOPS or matches(words[0], instructions):
            # A list feeding a loop whose body reads: `for f in a.md b.md`, `'a.md' | ForEach-Object`.
            names = words
        else:
            continue
        for word in names:
            for name in named(word, instructions, roots):
                yield name, partial


def claude_code_events(lines: Iterable[str]) -> Iterator[tuple]:
    """Claude Code, in order: ("use", tool, input, folder, id) for each tool call and
    ("result", id, text) for each tool result."""
    for line in lines:
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            continue
        message = record.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else ():
            if not isinstance(block, dict):
                continue
            if record.get("type") == "assistant" and block.get("type") == "tool_use":
                yield "use", block.get("name", ""), block.get("input") or {}, record.get("cwd"), block.get("id")
            elif record.get("type") == "user" and block.get("type") == "tool_result":
                text = block.get("content")
                if isinstance(text, list):
                    text = "\n".join(part.get("text", "") for part in text if isinstance(part, dict))
                if isinstance(text, str):
                    yield "result", block.get("tool_use_id"), text


ADAPTERS: dict[str, Callable[[Iterable[str]], Iterator[tuple]]] = {
    "claude-code": claude_code_events,
}


def tool_events(lines: Iterable[str], harness: str = "claude-code") -> Iterator[tuple]:
    if harness not in ADAPTERS:
        raise ValueError(f"Unknown harness adapter: {harness}")
    return ADAPTERS[harness](lines)


def eligible(line: str) -> bool:
    return len(line) >= MIN_LINE and not set(line) <= set("|-: ")


def git_history_versions(instructions: list[str], repo: Path) -> dict[str, list[str]]:
    """Committed versions of each instruction path, so reads of lines changed since a session still match."""
    top_run = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "--show-toplevel"],
        capture_output=True, text=True,
    )
    if top_run.returncode != 0:
        return {}
    top = Path(top_run.stdout.strip()).resolve()
    try:
        prefix = repo.resolve().relative_to(top)
    except ValueError:
        return {}
    versions: dict[str, list[str]] = {}
    for name in instructions:
        rel_path = (prefix / name).as_posix() if prefix != Path(".") else name
        log_run = subprocess.run(
            ["git", "-C", str(top), "log", "-n", "200", "--format=%H", "--", rel_path],
            capture_output=True, text=True,
        )
        if log_run.returncode != 0:
            continue
        seen_blobs: set[str] = set()
        for sha in log_run.stdout.splitlines():
            sha = sha.strip()
            if not sha:
                continue
            show_run = subprocess.run(
                ["git", "-C", str(top), "show", f"{sha}:{rel_path}"],
                capture_output=True,
            )
            if show_run.returncode == 0:
                text = show_run.stdout.decode("utf-8", errors="replace")
                if text not in seen_blobs:
                    seen_blobs.add(text)
                    versions.setdefault(name, []).append(text)
    return versions


def distinctive_lines(
    texts: dict[str, str],
    history: dict[str, list[str]] | None = None,
) -> tuple[dict[str, str], dict[str, int]]:
    """Each line long enough to recognize that only one instruction file holds (across working tree
    and optional Git history), and how many distinctive lines each current file holds."""
    owners: dict[str, set[str]] = {}

    def record(name: str, text: str) -> None:
        for line in text.splitlines():
            line = " ".join(line.split())
            if eligible(line):
                owners.setdefault(line, set()).add(name)

    for name, text in texts.items():
        record(name, text)
    for name, old_texts in (history or {}).items():
        for text in old_texts:
            record(name, text)

    unique = {line: names.pop() for line, names in owners.items() if len(names) == 1}
    counts: dict[str, int] = {}
    for name, text in texts.items():
        seen_in_file: set[str] = set()
        for raw in text.splitlines():
            line = " ".join(raw.split())
            if unique.get(line) == name and line not in seen_in_file:
                seen_in_file.add(line)
        counts[name] = len(seen_in_file)
    return unique, counts


def shown(text: str, unique: dict[str, str], counts: dict[str, int]) -> Iterator[tuple[str, bool]]:
    """Instruction files the tool result shows a run of lines from, and whether only part."""
    best: dict[str, set[str]] = {}
    run_name, run = None, set()
    for raw in text.splitlines():
        line = " ".join(NUMBERED.sub("", raw, count=1).split())
        if not eligible(line):
            continue  # Blank, short and separator lines say nothing about which file this is.
        name = unique.get(line)
        if name != run_name:
            if run_name and len(run) > len(best.get(run_name, ())):
                best[run_name] = run
            run_name, run = name, set()
        if name:
            run.add(line)
    if run_name and len(run) > len(best.get(run_name, ())):
        best[run_name] = run
    for name, lines in best.items():
        if len(lines) >= MIN_RUN:
            total = counts.get(name, 0)
            yield name, (len(lines) < total * WHOLE) if total else True


def reads(
    lines: Iterable[str],
    instructions: list[str],
    texts: dict[str, str] | None = None,
    other_roots: Iterable[str] = (),
    harness: str = "claude-code",
    history: dict[str, list[str]] | None = None,
) -> Iterator[tuple[int, str, str, bool, str]]:
    """Reads as (call number, tool, file, partial, how): how is "command" when the tool
    call names the file, and "shown" when only its result shows the file's text. Paths
    count when they are inside the folder the session started in, the project above it
    that holds the instruction files, or other_roots,
    such as worktrees its agents made in the temporary folder."""
    unique, counts = distinctive_lines(texts or {}, history=history)
    roots = [normalized(root) for root in other_roots]
    started = False
    calls: dict[object, tuple[int, str, set[str]]] = {}
    number = 0
    for event in tool_events(lines, harness=harness):
        if event[0] == "result":
            _, call_id, text = event
            if call_id not in calls or not unique:
                continue
            at, tool, seen = calls[call_id]
            if tool in NOT_SHOWN or DIFF.search(text):
                continue
            for name, partial in shown(text, unique, counts):
                if name not in seen:
                    seen.add(name)
                    yield at, tool, name, partial, "shown"
            continue
        _, tool, given, cwd, call_id = event
        number += 1
        if not started and isinstance(cwd, str):
            # The start folder, and the project above it where the session started in a subfolder.
            roots.extend({normalized(cwd), normalized(checkout_of(cwd, instructions))})
            started = True
        seen: set[str] = set()
        calls[call_id] = (number, tool, seen)
        path = given.get(READ_TOOLS.get(tool, ""))
        if isinstance(path, str):
            if not inside(path, roots):
                seen.update(instructions)  # Another checkout's files can look the same.
                continue
            partial = "offset" in given or "limit" in given
            for name in named(path, instructions, roots):
                seen.add(name)
                yield number, tool, name, partial, "command"
        elif tool in SHELL_TOOLS and isinstance(given.get("command"), str):
            folders = re.findall(r"(?<!\S)(?:cd|pushd|set-location)\s+(\S+)", given["command"], re.IGNORECASE)
            if not all(inside(folder.strip("'\""), roots) for folder in folders):
                seen.update(instructions)
            for name, partial in shell_reads(given["command"], instructions, roots):
                if name not in seen:
                    seen.add(name)
                    yield number, tool, name, partial, "command"


def instruction_files(given: list[str]) -> list[str]:
    files = []
    for entry in given:
        path = Path(entry)
        found = sorted(path.rglob("*.md")) if path.is_dir() else [path]
        files += [p.as_posix() for p in found]
    return files


def self_test() -> int:
    instructions = ["AGENTS.md", "docs/engineering/testing.md", "docs/engineering/closing-work.md",
                    "docs/engineering/version-control.md", "docs/engineering/reference/tracker.md",
                    "docs/engineering/reference/delegating.md", "docs/engineering/planning.md"]

    planning = ["# Planning", "", "Secondary · Compass. Open this when planning work or checking what can start.", "",
                "| When you | Do this |", "| --- | --- |",
                "| take on work | State the outcome, the scope and how it will be accepted. [COMPASS-UNITS] |",
                "| plan several pieces | Keep one active roadmap at most, with stable IDs. [COMPASS-ROADMAP] |",
                "| check whether work can start | Read its condition literally. [COMPASS-GATES] |"]
    tracker = ["# Tracker", "", "Tertiary · Compass. Open this for any work with an item in a tracker.", "",
               "- Move an item only to the column the owner named for that state of the work.",
               "- Comment with what was done and what was checked, never with secrets.",
               "- Create items only where the owner section of the main file allows it."]
    texts = {"docs/engineering/planning.md": "\n".join(planning),
             "docs/engineering/reference/tracker.md": "\n".join(tracker)}
    ids = iter(range(1, 100))

    def call(tool: str, **given: object) -> str:
        return json.dumps({"type": "assistant", "cwd": "C:\\work\\game", "message": {"content": [
            {"type": "tool_use", "id": f"call{next(ids)}", "name": tool, "input": given}]}})

    def result(number: int, text: str) -> str:
        return json.dumps({"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": f"call{number}", "content": text}]}})

    lines = [
        call("Read", file_path="C:\\work\\game\\AGENTS.md"),                                   # 1
        call("Read", file_path="/work/game/docs/engineering/testing.md", offset=1, limit=40),  # 2
        call("Bash", command="sed -n '1,30p' docs/engineering/closing-work.md"),                # 3
        call("Bash", command="cat docs/engineering/reference/tracker.md | head -5"),            # 4
        call("PowerShell", command="Get-Content docs\\engineering\\planning.md"),               # 5
        call("Bash", command="for f in testing.md version-control.md; do cat docs/engineering/$f; done"),  # 6
        call("Bash", command="cat docs/engineering/{closing-work,planning}.md"),                # 7
        call("PowerShell", command="'delegating.md' | ForEach-Object { Get-Content \"docs/engineering/reference/$_\" }"),  # 8
        call("Bash", command="cd /c/work/game/docs/engineering && head -20 version-control.md"),  # 9
        call("Grep", pattern="merge", path="docs/engineering/version-control.md"),             # 10
        call("Bash", command="grep -n merge docs/engineering/testing.md; echo AGENTS.md; ls docs/engineering"),  # 11
        call("Bash", command="cat docs/engineering/my-testing.md notes/planning.md.bak"),      # 12
        json.dumps({"type": "user", "message": {"content": [
            {"type": "tool_result", "content": "see docs/engineering/testing.md"}]}}),
        call("Edit", file_path="docs/engineering/testing.md", old_string="a", new_string="b"),  # 13
        "not json",
        call("Read", file_path="C:\\elsewhere\\AGENTS.md"),                                # 14
        call("Bash", command="cd /c/elsewhere && cat AGENTS.md docs/engineering/testing.md"),  # 15
        # Reads that no command names: a path in a variable, and git show. The text shown counts.
        call("Bash", command='f=docs/engineering/$name.md; cat "$f"'),                      # 16
        result(16, "\n".join(planning)),
        call("Bash", command="git show HEAD~3:docs/engineering/reference/tracker.md"),        # 17
        result(17, "\n".join(tracker[4:])),
        # One matching line from a search is not a read.
        call("Bash", command="grep -rn 'roadmap' docs"),                                       # 18
        result(18, "docs/engineering/planning.md:8:" + planning[7]),
        # A read that the command already shows is listed once.
        result(5, "\n".join(f"{n:>6}\t{line}" for n, line in enumerate(planning, 1))),
        # Edits, diffs and search tools show lines too, but are not reads.
        call("Edit", file_path="docs/engineering/planning.md", old_string="x", new_string="y"),  # 19
        result(19, "Here's the result of running `cat -n` on a snippet of the edited file:\n"
               + "\n".join(f"{n:>6}\t{line}" for n, line in enumerate(planning, 1))),
        call("Bash", command="git diff"),                                                      # 20
        result(20, "@@ -6,4 +6,4 @@\n" + "\n".join(" " + line for line in planning[6:9])),
        call("Grep", pattern="COMPASS", path="docs", output_mode="content"),                    # 21
        result(21, "\n".join(f"docs/engineering/planning.md:{n}:{planning[n - 1]}" for n in (7, 8, 9))),
        # A loop over names without their extension: the files' text shows which were read.
        call("Bash", command="for f in planning reference/tracker; do cat docs/engineering/$f.md; done"),  # 22
        result(22, "\n".join(planning + tracker)),
    ]
    expected = [
        (1, "Read", "AGENTS.md", False),
        (2, "Read", "docs/engineering/testing.md", True),
        (3, "Bash", "docs/engineering/closing-work.md", True),
        (4, "Bash", "docs/engineering/reference/tracker.md", False),
        (5, "PowerShell", "docs/engineering/planning.md", False),
        (6, "Bash", "docs/engineering/testing.md", False),
        (6, "Bash", "docs/engineering/version-control.md", False),
        (7, "Bash", "docs/engineering/closing-work.md", False),
        (7, "Bash", "docs/engineering/planning.md", False),
        (8, "PowerShell", "docs/engineering/reference/delegating.md", False),
        (9, "Bash", "docs/engineering/version-control.md", True),
        (16, "Bash", "docs/engineering/planning.md", False, "shown"),
        (17, "Bash", "docs/engineering/reference/tracker.md", True, "shown"),
        (22, "Bash", "docs/engineering/planning.md", False, "shown"),
        (22, "Bash", "docs/engineering/reference/tracker.md", False, "shown"),
    ]
    expected = [r if len(r) == 5 else (*r, "command") for r in expected]
    got = list(reads(lines, instructions, texts))
    # A delegate's worktree in the temporary folder, given as another root of the session.
    global TEMP
    TEMP = "C:\\Temp"  # Git Bash's /tmp on Windows.
    worktree = [
        call("Read", file_path="C:\\Temp\\wt-review\\docs\\engineering\\testing.md"),
        call("Bash", command="cd /c/temp/wt-review && cat AGENTS.md"),
        call("Bash", command="cd /tmp/wt-review && cat docs/engineering/planning.md"),
        call("Read", file_path="C:\\elsewhere\\AGENTS.md"),
        # Another repository's file named by its full path, and a look-alike deeper in the checkout.
        call("Bash", command="cat C:/Users/someone/other-repo/AGENTS.md"),
        call("Read", file_path="C:\\work\\game\\modules\\anvil\\AGENTS.md"),
        call("Read", file_path="C:\\work\\game\\docs\\engineering\\planning.md"),
    ]
    in_worktree = [(1, "Read", "docs/engineering/testing.md", False, "command"),
                   (2, "Bash", "AGENTS.md", False, "command"),
                   (3, "Bash", "docs/engineering/planning.md", False, "command"),
                   (7, "Read", "docs/engineering/planning.md", False, "command")]
    got_worktree = list(reads(worktree, instructions, texts, ["C:\\Temp\\wt-review"]))
    TEMP = None
    if got_worktree != in_worktree:
        print(f"self-test failed: reads in a worktree given as a root: {got_worktree}", file=sys.stderr)
        return 1
    if got != expected:
        print("self-test failed", file=sys.stderr)
        for line in sorted(set(got) ^ set(expected)):
            print(("unexpected " if line in got else "missing    ") + repr(line), file=sys.stderr)
        return 1

    # Past instruction versions committed in Git history still match "shown" reads unless moved across files.
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        eng = repo / "docs" / "engineering"
        eng.mkdir(parents=True)
        hist_instructions = ["docs/engineering/planning.md", "docs/engineering/closing-work.md"]
        v1_only = [
            "| plan v1 item one | Old v1 instruction line for planning unit verification. |",
            "| plan v1 item two | Legacy planning rule changed in a later repository revision. |",
            "| plan v1 item three | Historical planning table row no longer in working tree. |",
        ]
        moved = [
            "| moved rule alpha | Rule initially placed in planning before moving to closing. |",
            "| moved rule beta | Second shared historical rule moved between instruction files. |",
            "| moved rule gamma | Third rule relocated across commits so owner is ambiguous. |",
        ]
        v2_plan = [
            "| plan v2 item one | Current working tree planning instruction replacing old v1. |",
            "| plan v2 item two | Updated planning guidance present only in the latest revision. |",
            "| plan v2 item three | Final current planning row unique to working-tree planning. |",
        ]
        v1_close = ["# Closing work", "", "Placeholder initial closing guidance line for first revision."]
        (eng / "planning.md").write_text("\n".join(v1_only + moved) + "\n", encoding="utf-8")
        (eng / "closing-work.md").write_text("\n".join(v1_close) + "\n", encoding="utf-8")
        for cmd in (
            ["git", "-C", tmp, "init", "-q"],
            ["git", "-C", tmp, "config", "user.name", "Test"],
            ["git", "-C", tmp, "config", "user.email", "test@example.invalid"],
            ["git", "-C", tmp, "add", "."],
            ["git", "-C", tmp, "commit", "-q", "-m", "v1"],
        ):
            subprocess.run(cmd, check=True)
        (eng / "planning.md").write_text("\n".join(v2_plan) + "\n", encoding="utf-8")
        (eng / "closing-work.md").write_text("\n".join(v1_close + moved) + "\n", encoding="utf-8")
        for cmd in (
            ["git", "-C", tmp, "add", "."],
            ["git", "-C", tmp, "commit", "-q", "-m", "v2"],
        ):
            subprocess.run(cmd, check=True)

        hist_texts = {p: (repo / p).read_text(encoding="utf-8") for p in hist_instructions}
        history = git_history_versions(hist_instructions, repo)
        hist_ids = iter(range(1, 20))

        def hist_call(tool: str, **given: object) -> str:
            return json.dumps({"type": "assistant", "cwd": str(repo), "message": {"content": [
                {"type": "tool_use", "id": f"hcall{next(hist_ids)}", "name": tool, "input": given}]}})

        def hist_result(number: int, text: str) -> str:
            return json.dumps({"type": "user", "message": {"content": [
                {"type": "tool_result", "tool_use_id": f"hcall{number}", "content": text}]}})

        hist_transcript = [
            hist_call("Bash", command="f=docs/engineering/planning.md; cat \"$f\""),
            hist_result(1, "\n".join(v1_only)),
            hist_call("Bash", command="f=docs/engineering/unknown.md; cat \"$f\""),
            hist_result(2, "\n".join(moved)),
        ]
        without_hist = list(reads(hist_transcript, hist_instructions, hist_texts))
        if without_hist != [(2, "Bash", "docs/engineering/closing-work.md", True, "shown")]:
            print(f"self-test failed: without Git history mismatch: {without_hist}", file=sys.stderr)
            return 1
        with_hist = list(reads(hist_transcript, hist_instructions, hist_texts, history=history))
        expected_hist = [(1, "Bash", "docs/engineering/planning.md", False, "shown")]
        if with_hist != expected_hist:
            print(f"self-test failed: Git history reads mismatch: got {with_hist}, want {expected_hist}", file=sys.stderr)
            return 1

    # A PowerShell comma list names every file in it, with or without a space after the comma.
    comma_files = ["AGENTS.md", "docs/engineering/testing.md", "docs/engineering/planning.md",
                   "docs/engineering/closing-work.md", "docs/engineering/version-control.md"]
    comma_ids = iter(range(1, 20))

    def comma_call(tool: str, cwd: str, **given: object) -> str:
        return json.dumps({"type": "assistant", "cwd": cwd, "message": {"content": [
            {"type": "tool_use", "id": f"ccall{next(comma_ids)}", "name": tool, "input": given}]}})

    comma_transcript = [
        comma_call("PowerShell", "C:\\work\\game",
                   command="Get-Content docs/engineering/testing.md, docs/engineering/planning.md -Raw"),
        comma_call("PowerShell", "C:\\work\\game",
                   command="Get-Content docs/engineering/closing-work.md,docs/engineering/version-control.md"),
    ]
    got_comma = [(n, f) for n, _, f, _, _ in reads(comma_transcript, comma_files)]
    want_comma = [(1, "docs/engineering/testing.md"), (1, "docs/engineering/planning.md"),
                  (2, "docs/engineering/closing-work.md"), (2, "docs/engineering/version-control.md")]
    if got_comma != want_comma:
        print(f"self-test failed: comma lists: got {got_comma}, want {want_comma}", file=sys.stderr)
        return 1

    # A session started in a subfolder of the checkout still reads the checkout's files.
    with tempfile.TemporaryDirectory() as checkout:
        base = Path(checkout)
        (base / ".git").mkdir()
        (base / "spike").mkdir()
        (base / "AGENTS.md").write_text("# Main\n", encoding="utf-8")
        sub = [comma_call("Read", str(base / "spike"), file_path=str(base / "AGENTS.md")),
               comma_call("Read", str(base / "spike"), file_path=str(base / "docs" / "engineering" / "testing.md"))]
        got_sub = [f for _, _, f, _, _ in reads(sub, comma_files)]
        if got_sub != ["AGENTS.md", "docs/engineering/testing.md"]:
            print(f"self-test failed: start in a subfolder: got {got_sub}", file=sys.stderr)
            return 1
        # A project in a subfolder of a larger repository keeps its own files: the
        # repository's AGENTS.md above it is another file.
        (base / "service").mkdir()
        (base / "service" / "AGENTS.md").write_text("# Service\n", encoding="utf-8")
        nested = [comma_call("Read", str(base / "service"), file_path=str(base / "service" / "AGENTS.md")),
                  comma_call("Read", str(base / "service"), file_path=str(base / "AGENTS.md"))]
        got_nested = [(n, f) for n, _, f, _, _ in reads(nested, comma_files)]
        if got_nested != [(1, "AGENTS.md")]:
            print(f"self-test failed: project in a subfolder: got {got_nested}", file=sys.stderr)
            return 1

    try:
        list(tool_events([], harness="nonexistent-harness"))
        print("self-test failed: unknown harness did not raise ValueError", file=sys.stderr)
        return 1
    except ValueError:
        pass

    print(f"self-test passed: {len(expected)} reads from {len(lines)} records")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--instructions", nargs="+", default=[], help="instruction files or folders")
    parser.add_argument("--root", action="append", default=[],
                        help="another folder whose files count as the project's, such as a worktree a delegate "
                             "made in the temporary folder; may be repeated")
    parser.add_argument("--harness", choices=sorted(ADAPTERS), default="claude-code",
                        help="transcript format adapter (default: claude-code)")
    parser.add_argument("--no-git-history", action="store_true",
                        help="do not scan committed Git history for past versions of instruction files")
    parser.add_argument("transcripts", nargs="*", type=Path)
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not args.instructions or not args.transcripts:
        parser.error("give --instructions and at least one transcript")
    instructions = instruction_files(args.instructions)
    texts = {name: Path(name).read_text(encoding="utf-8") for name in instructions if Path(name).is_file()}
    history = None if args.no_git_history else git_history_versions(instructions, Path.cwd())
    roots = args.root
    for transcript in args.transcripts:
        if len(args.transcripts) > 1:
            print(f"# {transcript}")
        with transcript.open(encoding="utf-8") as lines:
            for number, tool, name, partial, how in reads(lines, instructions, texts, roots, harness=args.harness, history=history):
                print(f"{number}\t{tool}\t{name}" + ("\tpart" if partial else "") + ("\tshown" if how == "shown" else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
