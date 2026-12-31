#!/usr/bin/env python3
"""List, in order, the instruction files that a session's tool calls read.

Reference script for Invariant's in-use evaluation (modules/invariant/feedback.md).
It reads Claude Code and Codex CLI transcripts, one JSON object per line, and
counts a file as read when a Read tool call opens it or a shell command reads it with cat, head,
tail, sed, awk, less, more, nl, type or Get-Content. Searches, listings, echoes,
edits and file names that appear only in tool results are not reads. File names
are matched on whole path segments, so a file read after `cd` into its folder
counts and a look-alike name does not. A file outside the folder the session
started in, or the project above it that holds the instruction files (found on
the machine running this script, not past the repository's root), such as
another repository's AGENTS.md, is not counted, unless it is
under a folder given with --root, such as a worktree a delegate made in the
temporary folder; a last line starting with # says which calls were left out for it, which
folders counted and which others those calls worked in. A full path must name the instruction file itself in one of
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
"part" when only part of it was read, "cut" when that is because the harness cut
the result short, as it does with long output, and "shown" when only the result
showed it. Opening the file the harness saved such a result to counts as reading
what it shows. A read is part when it takes a range or a line limit, or when its own output
is piped into a filter such as a search, a count or a line limit, unless the
call's result shows every line of the file that no other instruction file holds;
a file read whole anywhere in a command was read whole. Where the results of
several part reads together show every such line, the read that completes the
file is whole and the earlier ones stay part. A context compaction between them
drops what was read before it. A loop over file names
reads them only when its body runs a reader. Commands are split outside quoted
strings on one line, after joining continued lines (a backslash in Bash, a
backtick in PowerShell). A change of folder counts up to the next shell
separator, with a quoted folder whole; a change to a folder outside the session's
folders, or to the home folder, leaves the reads after it uncounted, and the
call's result then counts for nothing. Text handed to a program in a heredoc or
a PowerShell here-string is data, unless a shell runs the heredoc. A command
that writes to a file, by a redirection or an edit in place, shows nothing.

The harness is told from each transcript's records, or named with --harness. A
transcript no adapter knows is an error, exit code 2, because an empty list would
read as if no file had been opened. For another harness, register an event
adapter in ADAPTERS and teach detect() its records, keeping the self-test cases.
"""
import argparse
import itertools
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
NOT_SHOWN = {"Edit", "MultiEdit", "Write", "NotebookEdit", "Grep", "Glob", "apply_patch"}
# A diff shows lines around a change, not the file.
DIFF = re.compile(r"^(?:@@ |diff --git )", re.MULTILINE)
READERS = {"cat", "head", "tail", "sed", "awk", "less", "more", "nl", "type", "gc", "get-content"}
PARTIAL = {"head", "tail", "sed", "awk"}
LOOPS = {"for", "foreach", "foreach-object", "%"}
# Braces separate only when they stand alone, so `{a,b}.md` stays one word to expand.
SEPARATORS = re.compile(r";|&&|\|\||\||\n|[()]|(?<!\S)(?:[{}]|do|then)(?!\S)")
# A quoted string on one line is one piece, so a `|` or `;` inside it separates nothing; an
# escaped character, such as `\'` or `\;`, neither opens a quoted string nor separates.
PIECES = re.compile(r"""\\.|'[^'\n]*'|"(?:\\.|[^"\\\n])*"|""" + SEPARATORS.pattern)
# The notice a harness leaves where it cut a long result short: the whole result saved to a file and only its
# start shown, or text left out of the middle.
CUT = re.compile(r"\A\s*<persisted-output>|^Warning: truncated output|\u2026\d+ \w+ truncated\u2026"
                 r"|^\.\.\. \[\d+ \w+ truncated\] \.\.\.$", re.MULTILINE)
SAVED = re.compile(r"\A\s*<persisted-output>.*?saved to: ([^\r\n]+)", re.DOTALL)
# Commands that print only part of what is piped into them.
FILTERS = {"head", "tail", "grep", "egrep", "rg", "sed", "awk", "wc", "cut", "findstr",
           "select-string", "sls", "select-object", "select", "measure-object", "measure"}
# A change of folder, its folder quoted or bare, or none for the home folder.
CHANGE_FOLDER = re.compile(r"""(?<!\S)(?:cd|pushd|set-location)(?![^\s;&|()])"""
                           r"""(?:\s+-(?:literal)?path)?(?:\s+("[^"]*"|'[^']*'|[^\s;&|()]+))?""", re.IGNORECASE)
# A line continuation joins two lines into one command: a backslash in Bash, a backtick in PowerShell.
CONTINUATION = {"Bash": re.compile(r"\\\r?\n"), "PowerShell": re.compile(r"`\r?\n")}
# Text a command hands to a program: a heredoc in Bash, up to its end marker alone on a line, or a here-string
# in PowerShell. It is data, unless a shell runs the heredoc.
HEREDOC = re.compile(r"""(?<!<)<<-?[ \t]*\\?(['"]?)([A-Za-z_]\w*)\1(?!\w)""")
HERE_STRING = re.compile(r"""@(['"])[ \t]*\r?\n.*?^\1@""", re.MULTILINE | re.DOTALL)
SHELLS = {"bash", "sh", "zsh", "dash", "ksh", "ssh"}
# PowerShell's limits on how many lines a reader prints.
LINE_LIMIT = re.compile(r"(?<!\S)-(?:totalcount|head|first|tail|last)(?![^\s:])", re.IGNORECASE)
# Output sent to a file, with the file; quoted strings are matched first, so a `>` inside one is text.
REDIRECT = re.compile(r"""'[^'\n]*'|"(?:\\.|[^"\\\n])*"|(?P<to>[\d&*]?)>{1,2}(?P<stream>&\d)?[|]?"""
                      r"""(?(stream)|[ \t]*(?:"[^"\n]*"|'[^'\n]*'|[^\s;&|()<>]+))""")
# An edit in place prints nothing.
IN_PLACE = re.compile(r"-[nErsuz]*i.*|--in-place.*")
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


def without_data(command: str, tool: str) -> str:
    """The command without the text it hands to a program in a heredoc or here-string."""
    if tool == "PowerShell":
        return HERE_STRING.sub("''", command)
    lines, kept, at = command.split("\n"), [], 0
    while at < len(lines):
        line = lines[at]
        kept.append(line)
        at += 1
        for opener in HEREDOC.finditer(line):
            end = next((j for j in range(at, len(lines)) if lines[j].strip() == opener.group(2)), None)
            if end is None:
                break  # Not a heredoc after all, such as a shift inside a quoted string.
            words = [w.rsplit("/", 1)[-1] for w in SEPARATORS.split(line[:opener.start()])[-1].split()]
            if SHELLS & set(words):
                kept.extend(lines[at:end])
            at = end + 1
    return "\n".join(kept)


def pieces_of(command: str, tool: str) -> tuple[list[str], list[str]]:
    """The command's pieces between separators, its continued lines joined and the text it hands to
    a program left out, and the separator after each."""
    command = without_data(command, tool)
    continuation = CONTINUATION.get(tool)
    return split_command(continuation.sub(" ", command) if continuation else command)


def without_output(segment: str) -> tuple[str, bool]:
    """The command without its redirections, and whether its own output goes to a file, so that it shows nothing."""
    hidden = False

    def drop(match: re.Match) -> str:
        nonlocal hidden
        if match.group("to") is None:
            return match.group()
        hidden = hidden or (match.group("to") != "2" and not match.group("stream"))
        return " "

    return REDIRECT.sub(drop, segment), hidden


def shell_reads(command: str, instructions: list[str], roots: list[str],
                tool: str = "Bash", outside: list[str] | None = None) -> Iterator[tuple[str, bool]]:
    """Instruction files a command reads, and whether only in part. outside collects the paths it reads
    that are named like one but lie in a folder outside the roots; a relative path after a change to
    such a folder counts as outside even where it leads back in."""
    # After brace expansion a comma separates a list, as in PowerShell's `Get-Content a.md, b.md`.
    pieces, after = pieces_of(command, tool)
    segments, hidden = zip(*(without_output(piece) for piece in pieces))
    words_of = [[part for t in TOKEN.findall(s) for w in expand_braces(t) for part in w.split(",") if part]
                for s in segments]
    verbs = [words[0].lower().rsplit("/", 1)[-1].removesuffix(".exe") if words else "" for words in words_of]
    if not any(v in READERS for v in verbs):
        return
    # Output piped into a search, a count or a line limit was not shown in full.
    filtered = [sep == "|" and following in FILTERS for sep, following in zip(after, verbs[1:] + [""])]
    found: dict[str, bool] = {}
    elsewhere = False
    for index, (words, verb) in enumerate(zip(words_of, verbs)):
        change = CHANGE_FOLDER.match(segments[index].strip())
        if change:
            elsewhere = not inside_folder(change.group(1), roots)
        if not words:
            continue
        if hidden[index] or (verb == "sed" and any(IN_PLACE.fullmatch(w) for w in words[1:])):
            continue
        if verb in READERS:
            names = words[1:]
            partial = verb in PARTIAL or filtered[index] or LINE_LIMIT.search(segments[index]) is not None
        elif verb in LOOPS or matches(words[0], instructions):
            # A list feeding a loop whose body reads: `for f in a.md b.md`, `'a.md' | ForEach-Object`.
            end = next((j for j in range(index + 1, len(verbs)) if verbs[j] == "done"), len(verbs) - 1)
            body = [verbs[j] for j in range(index + 1, end + 1) if verbs[j] in READERS]
            if not body:
                continue  # The loop searches or lists its files without reading them.
            names = words
            partial = all(v in PARTIAL for v in body) or any(filtered[index:end + 1])
        else:
            continue
        for word in names:
            if outside is not None and matches(word, instructions) and (
                    not inside(word, roots) if absolute(word) else elsewhere):
                outside.append(word)
            if elsewhere:
                continue
            for name in named(word, instructions, roots):
                # A file read whole anywhere in the command was read whole.
                found[name] = found.get(name, True) and partial
    yield from found.items()


def inside_folder(folder: str | None, roots: list[str]) -> bool:
    """Whether a change of folder stays in the session's roots; no folder is the home folder."""
    return folder is not None and inside(folder.strip("'\""), roots)


def split_command(command: str) -> tuple[list[str], list[str]]:
    """The command's pieces between separators, and the separator after each ("" after the last)."""
    segments, after, start = [], [], 0
    for match in PIECES.finditer(command):
        if match.group()[:1] in "'\"\\":
            continue
        segments.append(command[start:match.start()])
        after.append(match.group())
        start = match.end()
    segments.append(command[start:])
    after.append("")
    return segments, after


def claude_code_events(lines: Iterable[str]) -> Iterator[tuple]:
    """Claude Code, in order: ("use", tool, input, folder, id) for each tool call and
    ("result", id, text) for each tool result, and ("compacted",) where the harness dropped the earlier context."""
    for line in lines:
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            continue
        if record.get("type") == "system" and record.get("subtype") == "compact_boundary":
            yield ("compacted",)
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


# In the scripts newer Codex CLI sessions run, a quoted string, or any other single character.
SCRIPT_TOKEN = re.compile(r""""(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`|.""", re.DOTALL)
SCRIPT_ESCAPES = {"n": "\n", "r": "\r", "t": "\t"}
CODEX_CALLS = {"function_call", "custom_tool_call", "local_shell_call"}


def unescaped(text: str) -> str:
    """A quoted string's text with its backslash escapes resolved, in JavaScript or in JSON cut off midway."""
    return re.sub(r"\\(?:u([0-9a-fA-F]{4})|(.))",
                  lambda m: chr(int(m[1], 16)) if m[1] else SCRIPT_ESCAPES.get(m[2], m[2]), text, flags=re.DOTALL)


def script_commands(source: str) -> Iterator[dict[str, str]]:
    """The string options, such as cmd and workdir, of each exec_command call a script writes out."""
    for call in re.finditer(r"\bexec_command\(\s*\{", source):
        depth, before, given = 1, "", {}
        for token in SCRIPT_TOKEN.finditer(source, call.end()):
            text = token.group()
            if len(text) > 1:
                value = unescaped(text[1:-1])
                key = re.search(r"(?:^|,)\s*(\w+|\0)\s*:\s*$", before) if depth == 1 else None
                if key:
                    given[quoted if key[1] == "\0" else key[1]] = value
                quoted, before = value, before + "\0"
                continue
            depth += (text in "{[(") - (text in "}])")
            if depth == 0:
                break
            before += text
        yield given


def codex_command(name: str, payload: dict) -> tuple[str, list[dict]]:
    """A Codex CLI call's tool and the commands it runs, each with its text and folder."""
    if payload.get("type") == "custom_tool_call":
        source = payload.get("input") or ""
        if "exec_command" in source:
            return "shell", [{"command": c.get("cmd", ""), "workdir": c.get("workdir")} for c in script_commands(source)]
        return ("apply_patch" if "apply_patch" in name + source else name), []
    given = payload.get("action") or payload.get("arguments") or {}
    if isinstance(given, str):
        try:
            given = json.loads(given)
        except json.JSONDecodeError:
            given = {}
    command = (given.get("command") or given.get("cmd")) if isinstance(given, dict) else None
    if command is None:
        return name, []
    if isinstance(command, list):  # ["bash", "-lc", "cat AGENTS.md"] runs its last word, other lists themselves.
        words = [str(word) for word in command]
        program = words[0].replace("\\", "/").rsplit("/", 1)[-1].lower().removesuffix(".exe") if words else ""
        shell = program in SHELLS | {"powershell", "pwsh"}
        command = words[-1] if shell else " ".join(words)
        return ("PowerShell" if program in {"powershell", "pwsh"} else "Bash" if shell else "shell",
                [{"command": command, "workdir": given.get("workdir")}])
    return "shell", [{"command": str(command), "workdir": given.get("workdir")}]


def codex_text(output: object) -> str:
    """The text a Codex CLI result shows, out of the JSON that may wrap it, also where that was cut off."""
    if isinstance(output, list):
        return "\n".join(codex_text(part.get("text", "")) for part in output if isinstance(part, dict))
    if isinstance(output, dict):
        inner = output.get("output", output.get("value"))
        return codex_text(inner) if inner is not None else ""
    if not isinstance(output, str):
        return ""
    start = re.search(r"^[\[{]", output, re.MULTILINE)
    if start:
        try:
            return codex_text(json.loads(output[start.start():]))
        except json.JSONDecodeError:
            if '"output":"' in output.replace('": "', '":"'):
                return unescaped(output)
    return output


def codex_events(lines: Iterable[str]) -> Iterator[tuple]:
    """Codex CLI, in order, as claude_code_events: records in an envelope, or flat in older sessions. The commands
    of one call are joined, each starting in its own folder, because one result holds the output of all."""
    start = None
    for line in lines:
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(record, dict):
            continue
        if record.get("type") == "compacted":
            yield ("compacted",)
        payload = record.get("payload") if isinstance(record.get("payload"), dict) else record
        if start is None and isinstance(payload.get("cwd"), str):
            start = payload["cwd"]
        kind = payload.get("type")
        if kind in CODEX_CALLS:
            tool, commands = codex_command(payload.get("name") or "", payload)
            folders = [start, *(c["workdir"] for c in commands)]
            if tool == "shell":
                windows = any(re.match(r"[A-Za-z]:[/\\]", folder) for folder in folders if folder)
                tool = "PowerShell" if windows else "Bash"
            given = {}
            if tool in SHELL_TOOLS:
                given["command"] = "\n".join(
                    (f'cd "{c["workdir"] or start}"\n' if c["workdir"] or start else "") + c["command"] for c in commands)
            yield "use", tool, given, start, payload.get("call_id") or payload.get("id")
        elif kind in {"function_call_output", "custom_tool_call_output", "local_shell_call_output"}:
            yield "result", payload.get("call_id"), codex_text(payload.get("output"))


ADAPTERS: dict[str, Callable[[Iterable[str]], Iterator[tuple]]] = {
    "claude-code": claude_code_events,
    "codex": codex_events,
}


def detect(lines: Iterable[str]) -> str | None:
    """The adapter for a transcript, told from its records' shape, or None where no adapter knows it."""
    for line in lines:
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(record, dict):
            continue
        if isinstance(record.get("payload"), dict) or record.get("type") in CODEX_CALLS:
            return "codex"
        if record.get("type") in {"assistant", "user"} and isinstance(record.get("message"), dict):
            return "claude-code"
    return None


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


def longest_runs(text: str, unique: dict[str, str]) -> dict[str, set[str]]:
    """The longest run of each instruction file's distinctive lines in a tool result."""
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
    return best


def shown(text: str, unique: dict[str, str], counts: dict[str, int]) -> Iterator[tuple[str, bool, bool]]:
    """Instruction files the tool result shows a run of lines from, whether only part, and
    whether every one of the file's distinctive lines."""
    for name, lines in longest_runs(text, unique).items():
        if len(lines) >= MIN_RUN:
            total = counts.get(name, 0)
            yield name, (len(lines) < total * WHOLE) if total else True, bool(total) and len(lines) >= total


def reads(
    lines: Iterable[str],
    instructions: list[str],
    texts: dict[str, str] | None = None,
    other_roots: Iterable[str] = (),
    harness: str = "claude-code",
    history: dict[str, list[str]] | None = None,
    outside: list[int] | None = None,
    counted: list[str] | None = None,
    worked: list[str] | None = None,
) -> Iterator[tuple[int, str, str, bool, str]]:
    """Reads as (call number, tool, file, partial, how): how is "command" when the tool
    call names the file, "cut" when it does but the harness cut the result short of the whole
    file, and "shown" when only its result shows the file's text. Paths
    count when they are inside the folder the session started in, the project above it
    that holds the instruction files, or other_roots,
    such as worktrees its agents made in the temporary folder. outside collects the numbers of
    the calls that read a file of such a name in a folder outside those, counted the session's own
    folders as written, and worked the other folders such calls ran in."""
    unique, counts = distinctive_lines(texts or {}, history=history)
    roots = [normalized(root) for root in other_roots]
    started = False
    calls: dict[object, tuple[int, str, set[str]]] = {}
    # Calls that changed to a folder outside the roots: their results may show another checkout's files.
    foreign: set[object] = set()
    found: list[tuple[int, str, str, bool, str]] = []
    # Reads a command names as part, by call: the result may still show the whole file.
    part: dict[object, dict[str, int]] = {}
    # Reads a command names whole, by call: a result the harness cut short did not show them whole.
    whole: dict[object, dict[str, int]] = {}
    # Files the harness saved a long result to; opening one shows what the result left out.
    saved: set[str] = set()
    # Lines that part reads have shown of each file since it was last whole or the context was compacted.
    gathered: dict[str, set[str]] = {}
    number = 0
    for event in tool_events(lines, harness=harness):
        if event[0] == "compacted":
            gathered.clear()
            continue
        if event[0] == "result":
            _, call_id, text = event
            if call_id not in calls:
                continue
            at, tool, seen = calls[call_id]
            if CUT.search(text):
                if kept := SAVED.search(text):
                    saved.add(normalized(kept.group(1).strip()))
                complete_here = {name for name, _, complete in shown(text, unique, counts) if complete}
                for name, index in whole.pop(call_id, {}).items():
                    if name not in complete_here:
                        found[index] = (at, tool, name, True, "cut")
            if not unique:
                continue
            if tool in NOT_SHOWN or call_id in foreign:
                continue
            held = part.pop(call_id, {})
            diff = DIFF.search(text)
            if held and not diff:
                runs = longest_runs(text, unique)
                for name, index in held.items():
                    gathered.setdefault(name, set()).update(runs.get(name, ()))
                    if counts.get(name) and len(gathered[name]) >= counts[name]:
                        found[index] = (at, tool, name, False, "command")
                        del gathered[name]
            for name, partial, complete in shown(text, unique, counts):
                if name in held and complete:
                    found[held[name]] = (at, tool, name, False, "command")
                elif not diff and name not in seen:
                    seen.add(name)
                    found.append((at, tool, name, partial, "shown"))
            continue
        _, tool, given, cwd, call_id = event
        number += 1
        if not started and isinstance(cwd, str):
            # The start folder, and the project above it where the session started in a subfolder.
            own = dict.fromkeys((cwd, checkout_of(cwd, instructions)))
            roots.extend({normalized(folder) for folder in own})
            if counted is not None:
                counted.extend(own)
            started = True

        def leave_out() -> None:
            if outside is not None:
                outside.append(number)
            if worked is not None and isinstance(cwd, str) and not inside(cwd, roots) and cwd not in worked:
                worked.append(cwd)

        seen: set[str] = set()
        calls[call_id] = (number, tool, seen)
        path = given.get(READ_TOOLS.get(tool, ""))
        if isinstance(path, str):
            if not inside(path, roots):
                if normalized(path) in saved:
                    continue  # The rest of a cut result: what it shows counts.
                seen.update(instructions)  # Another checkout's files can look the same.
                if matches(path, instructions):
                    leave_out()
                continue
            partial = "offset" in given or "limit" in given
            for name in named(path, instructions, roots):
                seen.add(name)
                if not partial:
                    gathered.pop(name, None)
                (part if partial else whole).setdefault(call_id, {})[name] = len(found)
                found.append((number, tool, name, partial, "command"))
        elif tool in SHELL_TOOLS and isinstance(given.get("command"), str):
            changes = [CHANGE_FOLDER.match(piece.strip()) for piece in pieces_of(given["command"], tool)[0]]
            if not all(inside_folder(change.group(1), roots) for change in changes if change):
                foreign.add(call_id)
            left_out: list[str] = []
            for name, partial in shell_reads(given["command"], instructions, roots, tool, left_out):
                if name not in seen:
                    seen.add(name)
                    if not partial:
                        gathered.pop(name, None)
                    (part if partial else whole).setdefault(call_id, {})[name] = len(found)
                    found.append((number, tool, name, partial, "command"))
            if left_out:
                leave_out()
    yield from found


def left_out_line(outside: list[int], counted: list[str], worked: list[str]) -> str:
    """What to say about reads outside the session's folders, so that a short list is not taken for the whole."""
    advice = ("the session later worked in another folder; if it is the project's, add "
              + " ".join(f"--root {folder}" for folder in worked)
              if (worked := [folder for folder in worked if folder not in counted])
              else "if they are the project's, such as a worktree, give the folder with --root")
    return (f"# left out: {len(outside)} calls that read files of these names outside the session's folders "
            f"({', '.join(map(str, outside))}); counted: {', '.join(counted) or 'none'}; {advice}")


def instruction_files(given: list[str]) -> list[str]:
    files = []
    for entry in given:
        path = Path(entry)
        found = sorted(path.rglob("*.md")) if path.is_dir() else [path] if path.is_file() else []
        if not found:
            raise ValueError(f"{entry} holds no instruction file; run from the project's checkout and name its files")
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
        (4, "Bash", "docs/engineering/reference/tracker.md", True),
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
        # A folder ends at the shell separator after it, with or without a space.
        call("Bash", command="cd /c/temp/wt-review; cat docs/engineering/closing-work.md"),
        call("Bash", command="cd /c/temp/wt-review;cat docs/engineering/version-control.md"),
        call("Bash", command="cd /c/elsewhere; cat AGENTS.md"),
        # Output piped on to a count was not shown in full.
        call("Bash", command="cd /tmp/wt-review && cat AGENTS.md | wc -l"),
        # A quoted folder with a space, a named parameter, the home folder, and a return to the worktree.
        call("Bash", command='cd "C:/Temp/wt review" && cat docs/engineering/testing.md'),
        call("PowerShell", command="Set-Location -Path C:\\elsewhere; Get-Content AGENTS.md"),
        call("Bash", command="cd; cat AGENTS.md"),
        call("Bash", command="cd C:/elsewhere; cd /c/temp/wt-review; cat docs/engineering/planning.md"),
    ]
    in_worktree = [(1, "Read", "docs/engineering/testing.md", False, "command"),
                   (2, "Bash", "AGENTS.md", False, "command"),
                   (3, "Bash", "docs/engineering/planning.md", False, "command"),
                   (7, "Read", "docs/engineering/planning.md", False, "command"),
                   (8, "Bash", "docs/engineering/closing-work.md", False, "command"),
                   (9, "Bash", "docs/engineering/version-control.md", False, "command"),
                   (11, "Bash", "AGENTS.md", True, "command"),
                   (12, "Bash", "docs/engineering/testing.md", False, "command"),
                   (15, "Bash", "docs/engineering/planning.md", False, "command")]
    got_worktree = list(reads(worktree, instructions, texts, ["C:\\Temp\\wt-review", "C:\\Temp\\wt review"]))
    # Without the worktree's folder its reads are left out, and named so that a short list is not taken for the whole.
    left_out: list[int] = []
    got_without = [read[0] for read in reads(worktree, instructions, texts, outside=left_out)]
    given_roots: list[int] = []
    list(reads(worktree, instructions, texts, ["C:\\Temp\\wt-review", "C:\\Temp\\wt review"], outside=given_roots))
    # Judged path by path: beside a read that counts, and not for a project file read after a visit elsewhere.
    mixed: list[int] = []
    list(reads([
        call("Bash", command="cat AGENTS.md C:/elsewhere/AGENTS.md"),
        call("Bash", command="cd /c/elsewhere && ls; cat C:/work/game/modules/anvil/AGENTS.md"),
        call("Bash", command="cd /c/elsewhere && grep -n rule AGENTS.md"),
    ], instructions, texts, outside=mixed))
    if mixed != [1]:
        print(f"self-test failed: left-out reads beside others: {mixed}", file=sys.stderr)
        return 1
    TEMP = None
    # The warning names the folders that counted and those the calls worked in, or a session that moved into its
    # checkout after its first call reads as if it had opened almost nothing.
    moved = [json.dumps({**json.loads(call("Read", file_path=f"{folder}/AGENTS.md")), "cwd": folder})
             for folder in ("/tmp/scratch", "/work/app", "/work/app")]
    counted: list[str] = []
    worked: list[str] = []
    for _ in reads(moved, instructions, texts, outside=(moved_out := []), counted=counted, worked=worked):
        pass
    warning = left_out_line(moved_out, counted, worked)
    if moved_out != [2, 3] or "counted: /tmp/scratch;" not in warning or "--root /work/app" not in warning:
        print(f"self-test failed: folders in the warning on left-out reads: {moved_out}, {warning}", file=sys.stderr)
        return 1
    if "--root" not in left_out_line([4], ["/work/app"], ["/work/app"]):
        print("self-test failed: the warning on left-out reads without a later folder", file=sys.stderr)
        return 1
    if (got_without, left_out, given_roots) != ([7], [1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14, 15], [4, 5, 10, 13, 14]):
        print(f"self-test failed: reads left out as outside the roots: {got_without}, {left_out}, {given_roots}",
              file=sys.stderr)
        return 1
    if got_worktree != in_worktree:
        print(f"self-test failed: reads in a worktree given as a root: {got_worktree}", file=sys.stderr)
        return 1
    closing = ["# Closing work", ""] + [f"- Closing step {n:02} names one check that must pass before merging."
                                        for n in range(1, 13)]
    # Piped reads are part only when piped into a filter, judged read by read, unless the call's
    # result shows the whole file.
    def piped(number: int, command: str, tool: str = "Bash") -> str:
        return json.dumps({"type": "assistant", "cwd": "C:\\work\\game", "message": {"content": [
            {"type": "tool_use", "id": f"pipe{number}", "name": tool, "input": {"command": command}}]}})

    def piped_result(number: int, text: str) -> str:
        return json.dumps({"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": f"pipe{number}", "content": text}]}})

    def read_range(number: int, path: str, offset: int | None = None, limit: int | None = None) -> str:
        lines_read = {"offset": offset, "limit": limit} if offset else {}
        return json.dumps({"type": "assistant", "cwd": "C:\\work\\game", "message": {"content": [
            {"type": "tool_use", "id": f"pipe{number}", "name": "Read",
             "input": {"file_path": f"C:\\work\\game\\{path}", **lines_read}}]}})

    def codex_call(number: int, command: str) -> str:
        return json.dumps({"type": "response_item", "payload": {
            "type": "function_call", "name": "shell", "call_id": f"part{number}",
            "arguments": json.dumps({"command": ["bash", "-lc", command]})}})

    def codex_result(number: int, text: str) -> str:
        return json.dumps({"type": "response_item", "payload": {
            "type": "function_call_output", "call_id": f"part{number}", "output": text}})

    pipes = [
        piped(1, "cat docs/engineering/planning.md | head -80"),
        piped_result(1, "\n".join(planning)),
        piped(2, "head -60 docs/engineering/planning.md"),
        piped_result(2, "\n".join(planning)),
        piped(3, "cat AGENTS.md | wc -l; cat docs/engineering/testing.md"),
        piped(4, "cat AGENTS.md | tee copy.md"),
        piped(5, "Get-Content AGENTS.md | Out-String"),
        piped(6, "for f in testing.md closing-work.md; do cat docs/engineering/$f; done | head -40"),
        piped(7, "cat AGENTS.md \\\n  | head -3"),
        piped(8, "cat docs/engineering/planning.md | head -4"),
        piped_result(8, "\n".join(planning[:4])),
        piped(9, "sed -n 's/a|b/x/p' AGENTS.md"),
        # An apostrophe or an escaped quote opens no quoted string.
        piped(10, "# don't panic\ncat AGENTS.md\necho 'x'"),
        piped(11, 'echo "a\\"b"; cat AGENTS.md; echo "c"'),
        piped(12, "echo it\\'s; cat AGENTS.md; echo 'x'"),
        # Most of a file is not all of it.
        piped(13, "head -11 docs/engineering/closing-work.md"),
        piped_result(13, "\n".join(closing[:13])),
        # A trailing backslash continues a line only in Bash, a backtick only in PowerShell.
        piped(14, "Set-Location C:\\work\\game\\\nGet-Content AGENTS.md", "PowerShell"),
        piped(15, "x=`pwd`\ncat AGENTS.md"),
        # Part or full is decided for each read, and a full read of a file wins.
        piped(16, "for f in AGENTS.md; do cat $f; done; git log | head -5"),
        piped(17, "cat AGENTS.md | head -5; cat AGENTS.md"),
        piped(18, "for f in AGENTS.md; do head -5 $f; done; cat docs/engineering/testing.md"),
        piped(19, "cat AGENTS.md | sort"),
        # A whole file shown beside a diff is still a whole read.
        piped(20, "cat docs/engineering/closing-work.md | head -400; git diff"),
        piped_result(20, "\n".join(closing) + "\ndiff --git a/x b/x\n@@ -1 +1 @@"),
        # A change to another folder anywhere in the call: its result may show another checkout's file.
        piped(21, "(cd C:/elsewhere && cat docs/engineering/planning.md)"),
        piped_result(21, "\n".join(planning)),
        piped(22, "ls;cd C:/elsewhere;f=docs/engineering/planning.md; cat \"$f\""),
        piped_result(22, "\n".join(planning)),
        piped(23, 'git commit -m "use cd; then cat"; f=docs/engineering/planning.md; cat "$f"'),
        piped_result(23, "\n".join(planning)),
        # A loop that only searches its files does not read them.
        piped(24, "for f in AGENTS.md; do grep -c rule $f; done; cat docs/engineering/testing.md"),
        piped(25, "cat AGENTS.md; cat AGENTS.md | head -5"),
        piped(26, "Get-Content AGENTS.md `\n  | Select-Object -First 3", "PowerShell"),
    ]
    in_pipes = [(1, "Bash", "docs/engineering/planning.md", False, "command"),
                (2, "Bash", "docs/engineering/planning.md", False, "command"),
                (3, "Bash", "AGENTS.md", True, "command"),
                (3, "Bash", "docs/engineering/testing.md", False, "command"),
                (4, "Bash", "AGENTS.md", False, "command"),
                (5, "Bash", "AGENTS.md", False, "command"),
                (6, "Bash", "docs/engineering/testing.md", True, "command"),
                (6, "Bash", "docs/engineering/closing-work.md", True, "command"),
                (7, "Bash", "AGENTS.md", True, "command"),
                (8, "Bash", "docs/engineering/planning.md", True, "command"),
                (9, "Bash", "AGENTS.md", True, "command"),
                (10, "Bash", "AGENTS.md", False, "command"),
                (11, "Bash", "AGENTS.md", False, "command"),
                (12, "Bash", "AGENTS.md", False, "command"),
                (13, "Bash", "docs/engineering/closing-work.md", True, "command"),
                (14, "PowerShell", "AGENTS.md", False, "command"),
                (15, "Bash", "AGENTS.md", False, "command"),
                (16, "Bash", "AGENTS.md", False, "command"),
                (17, "Bash", "AGENTS.md", False, "command"),
                (18, "Bash", "AGENTS.md", True, "command"),
                (18, "Bash", "docs/engineering/testing.md", False, "command"),
                (19, "Bash", "AGENTS.md", False, "command"),
                (20, "Bash", "docs/engineering/closing-work.md", False, "command"),
                (23, "Bash", "docs/engineering/planning.md", False, "shown"),
                (24, "Bash", "docs/engineering/testing.md", False, "command"),
                (25, "Bash", "AGENTS.md", False, "command"),
                (26, "PowerShell", "AGENTS.md", True, "command")]
    closing_texts = {**texts, "docs/engineering/closing-work.md": "\n".join(closing)}
    got_pipes = list(reads(pipes, instructions, closing_texts))
    if got_pipes != in_pipes:
        print("self-test failed: piped reads", file=sys.stderr)
        for line in sorted(set(got_pipes) ^ set(in_pipes)):
            print(("unexpected " if line in got_pipes else "missing    ") + repr(line), file=sys.stderr)
        return 1
    if got != expected:
        print("self-test failed", file=sys.stderr)
        for line in sorted(set(got) ^ set(expected)):
            print(("unexpected " if line in got else "missing    ") + repr(line), file=sys.stderr)
        return 1

    # A harness that cuts a long result short shows less than the command named, so the file was not read whole
    # unless the result holds all of it, or a later call opens the file the harness saved the result to.
    saved = "C:\\Users\\me\\.claude\\projects\\game\\s1\\tool-results\\b1.txt"
    kept = f"<persisted-output>\nOutput too large (33.8KB). Full output saved to: {saved}\n\nPreview (first 2KB):\n"
    cut = [
        piped(1, "git diff a..b; cat docs/engineering/planning.md"),
        piped_result(1, kept + "diff --git a/x b/x\n@@ -1 +1 @@\n...\n</persisted-output>"),
        piped(2, "cat docs/engineering/planning.md; cat docs/engineering/closing-work.md"),
        piped_result(2, kept + "\n".join(planning + closing[:6]) + "\n...\n</persisted-output>"),
        json.dumps({"type": "assistant", "cwd": "C:\\work\\game", "message": {"content": [
            {"type": "tool_use", "id": "pipe3", "name": "Read", "input": {"file_path": saved}}]}}),
        piped_result(3, "\n".join(closing)),
        piped(4, "cat AGENTS.md"),
        piped_result(4, "Top of the file\n\n... [1057 characters truncated] ...\n\nend of the file"),
        # A result that quotes such a notice beside the whole file was not cut short of it.
        piped(5, "cat docs/engineering/planning.md; cat notes.txt"),
        piped_result(5, "\n".join(planning) + "\n\n... [12 lines truncated] ...\n"),
        piped(6, "cat docs/engineering/planning.md"),
        piped_result(6, "\n".join(planning)),
    ]
    in_cut = [(1, "Bash", "docs/engineering/planning.md", True, "cut"),
              (2, "Bash", "docs/engineering/planning.md", False, "command"),
              (2, "Bash", "docs/engineering/closing-work.md", True, "cut"),
              (3, "Read", "docs/engineering/closing-work.md", False, "shown"),
              (4, "Bash", "AGENTS.md", True, "cut"),
              (5, "Bash", "docs/engineering/planning.md", False, "command"),
              (6, "Bash", "docs/engineering/planning.md", False, "command")]
    got_cut = list(reads(cut, instructions, closing_texts))
    codex_cut = [
        json.dumps({"type": "function_call", "name": "shell", "call_id": "k1", "arguments": json.dumps(
            {"command": ["bash", "-lc", "cat AGENTS.md"], "workdir": "/work/game"})}),
        json.dumps({"type": "function_call_output", "call_id": "k1", "output": "Top of \u20266953 tokens truncated\u2026 end"})]
    got_codex_cut = list(reads(codex_cut, instructions, closing_texts, harness="codex"))
    # Without the files' texts nothing can show that a cut result held the whole file.
    got_blind = [entry[3:] for entry in reads(cut[:2], instructions)]
    if got_cut != in_cut or got_codex_cut != [(1, "Bash", "AGENTS.md", True, "cut")] or got_blind != [(True, "cut")]:
        print(f"self-test failed: results cut short: {got_cut}, {got_codex_cut}, {got_blind}", file=sys.stderr)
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
    comma_ids = itertools.count(1)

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

    # Text handed to a program in a heredoc or here-string is data, not commands, unless a shell runs it.
    # A line limit makes a PowerShell read part.
    data_transcript = [
        comma_call("Bash", "C:\\work\\game", command="python - <<'PY'\ncd /elsewhere\ncat docs/engineering/testing.md\nPY\n"
                                                        "cat docs/engineering/planning.md"),                        # 1
        comma_call("Bash", "C:\\work\\game", command="bash <<EOF\ncat docs/engineering/testing.md\nEOF"),        # 2
        comma_call("Bash", "C:\\work\\game", command="cat > notes.txt <<-EOF\n\tcat AGENTS.md\n\tEOF\ncat AGENTS.md"),  # 3
        comma_call("PowerShell", "C:\\work\\game", command="python -c @'\ncat AGENTS.md\n'@\n"
                                                              "Get-Content docs/engineering/planning.md"),          # 4
        comma_call("Bash", "C:\\work\\game", command="echo '1 << two'\ncat AGENTS.md"),                        # 5
        comma_call("PowerShell", "C:\\work\\game", command="Get-Content AGENTS.md -TotalCount 28"),              # 6
        comma_call("PowerShell", "C:\\work\\game", command="gc -Tail 5 docs/engineering/testing.md; gc AGENTS.md -Raw"),  # 7
        # Writing or editing a file, or sending its text to another file, does not show it.
        comma_call("Bash", "C:\\work\\game", command="cat > AGENTS.md <<'EOF'\nnew text\nEOF"),                    # 8
        comma_call("Bash", "C:\\work\\game", command="cat docs/engineering/planning.md >> AGENTS.md"),             # 9
        comma_call("Bash", "C:\\work\\game", command="sed -i 's/a/b/' AGENTS.md; sed -Ei.bak 's/a/b/' AGENTS.md"),  # 10
        comma_call("Bash", "C:\\work\\game", command="python - <<\\EOF\ncat AGENTS.md\nEOF"),                       # 11
        comma_call("PowerShell", "C:\\work\\game", command="Get-Content AGENTS.md -TotalCount:5"),                # 12
        comma_call("Bash", "C:\\work\\game", command="cat AGENTS.md 2>/dev/null; cat docs/engineering/planning.md >&2"),  # 13
        comma_call("Bash", "C:\\work\\game", command="sed -n 's/>x/y/p' AGENTS.md; echo hi > notes.txt"),         # 14
    ]
    got_data = [(n, f, part) for n, _, f, part, _ in reads(data_transcript, comma_files)]
    want_data = [(1, "docs/engineering/planning.md", False), (2, "docs/engineering/testing.md", False),
                 (3, "AGENTS.md", False), (4, "docs/engineering/planning.md", False), (5, "AGENTS.md", False),
                 (6, "AGENTS.md", True), (7, "docs/engineering/testing.md", True), (7, "AGENTS.md", False),
                 (12, "AGENTS.md", True), (13, "AGENTS.md", False), (13, "docs/engineering/planning.md", False),
                 (14, "AGENTS.md", True)]
    if got_data != want_data:
        print(f"self-test failed: heredocs and line limits: got {got_data}, want {want_data}", file=sys.stderr)
        return 1

    # Codex CLI: one flat record per call in older sessions, and an envelope whose scripted call runs commands in newer ones.
    def codex(**payload: object) -> str:
        return json.dumps({"timestamp": "t", "type": "response_item", "payload": payload})

    def script(call_id: str, source: str) -> str:
        return codex(type="custom_tool_call", name="exec", call_id=call_id, input=source)

    shown_plan = json.dumps({"chunk_id": "a1", "exit_code": 0, "output": "\r\n".join(planning)})
    codex_new = [
        json.dumps({"type": "session_meta", "payload": {"id": "s", "cwd": "C:\\work\\game"}}),
        script("c1", 'const r=await tools.exec_command({cmd:"Get-Content AGENTS.md; git status"});text(r.output)'),     # 1
        script("c2", "const r=await Promise.all([tools.exec_command({workdir:'C:\\\\elsewhere',cmd:'cat AGENTS.md'}),"
                     "tools.exec_command({\"cmd\":`cat docs/engineering/closing-work.md | head -5`,yield_time_ms:1000})])"),  # 2
        script("c3", "const f=['docs','engineering','planning.md'].join('/');"
                     "text(await tools.exec_command({cmd:'gc '+f}))"),                                               # 3
        codex(type="custom_tool_call_output", call_id="c3", output=[
            {"type": "input_text", "text": "Script completed\nOutput:\n"}, {"type": "input_text", "text": shown_plan}]),
        script("c4", "await tools.exec_command({cmd:'cat x.md'})"),                                                  # 4
        codex(type="custom_tool_call_output", call_id="c4", output=[
            {"type": "input_text", "text": "Warning: truncated output\n\n" + shown_plan[:-3]}]),
        # Only an exec_command's own cmd runs, not another tool's or a nested option of that name.
        script("c5", "await tools.note({cmd:'cat AGENTS.md'});"
                     "await tools.exec_command({cmd:'ls',env:{A:'1',cmd:'cat AGENTS.md'}})"),                              # 5
        codex(type="function_call", name="exec_command", call_id="c6",
              arguments=json.dumps({"cmd": "sed -n 1,20p docs/engineering/testing.md", "workdir": "C:\\work\\game"})),  # 6
        codex(type="message", role="user", content=[{"type": "input_text", "text": "\n".join(planning)}]),
    ]
    codex_old = [
        json.dumps({"id": "s", "timestamp": "t", "instructions": None}),
        json.dumps({"type": "function_call", "name": "shell", "call_id": "o1", "arguments": json.dumps(
            {"command": ["powershell", "-NoProfile", "-Command", "Get-Content docs/engineering/testing.md"]})}),      # 1
        json.dumps({"type": "function_call", "name": "shell", "call_id": "o2", "arguments": json.dumps(
            {"command": ["bash", "-lc", "cat $f"], "workdir": "/work/game"})}),                                      # 2
        json.dumps({"type": "function_call_output", "call_id": "o2",
                    "output": json.dumps({"output": "\n".join(planning), "metadata": {"exit_code": 0}})}),
    ]
    want_new = [(1, "AGENTS.md", False, "command"), (2, "docs/engineering/closing-work.md", True, "command"),
                (3, "docs/engineering/planning.md", False, "shown"), (4, "docs/engineering/planning.md", True, "shown"),
                (6, "docs/engineering/testing.md", True, "command")]
    want_old = [(1, "docs/engineering/testing.md", False, "command"),
                (2, "docs/engineering/planning.md", False, "shown")]
    for label, transcript, want in (("newer", codex_new, want_new), ("older", codex_old, want_old)):
        got_codex = [(n, f, part, how) for n, _, f, part, how in reads(transcript, comma_files, texts, harness="codex")]
        if got_codex != want:
            print(f"self-test failed: codex, {label} format: got {got_codex}, want {want}", file=sys.stderr)
            return 1
    # The harness is told from the records; a file no adapter knows is an error, never an empty list of reads.
    detected = [detect(lines), detect(codex_new), detect(codex_old), detect([json.dumps({"role": "tool"}), "x"]), detect([])]
    if detected != ["claude-code", "codex", "codex", None, None]:
        print(f"self-test failed: detecting the harness: got {detected}", file=sys.stderr)
        return 1

    # A file read whole over several calls: the call that shows its last missing line completes it. A
    # compaction drops what was read before it, and a part without a result proves nothing.
    def compaction() -> str:
        return json.dumps({"type": "system", "subtype": "compact_boundary", "content": "Conversation compacted"})

    parted = [
        piped(1, "sed -n '1,7p' docs/engineering/closing-work.md"),
        piped_result(1, "\n".join(closing[:7])),
        piped(2, "cat docs/engineering/testing.md"),
        piped(3, "sed -n '8,$p' docs/engineering/closing-work.md"),
        piped_result(3, "\n".join(closing[7:])),
        # Once complete, a later part starts anew.
        piped(4, "head -12 docs/engineering/closing-work.md"),
        piped_result(4, "\n".join(closing[:12])),
        compaction(),
        piped(5, "tail -2 docs/engineering/closing-work.md"),
        piped_result(5, "\n".join(closing[-2:])),
        # The last part may be shorter than what alone would name a file.
        piped(6, "head -12 docs/engineering/closing-work.md"),
        piped_result(6, "\n".join(closing[:12])),
        # A whole read between two parts leaves nothing for the second to complete.
        compaction(),
        piped(13, "sed -n '1,7p' docs/engineering/closing-work.md"),
        piped_result(13, "\n".join(closing[:7])),
        piped(14, "cat docs/engineering/closing-work.md"),
        piped(15, "sed -n '8,$p' docs/engineering/closing-work.md"),
        piped_result(15, "\n".join(closing[7:])),
        # A gap of one line leaves both parts; so do parts whose result is missing.
        compaction(),
        piped(7, "sed -n '1,7p' docs/engineering/closing-work.md"),
        piped_result(7, "\n".join(closing[:7])),
        piped(8, "sed -n '9,$p' docs/engineering/closing-work.md"),
        piped_result(8, "\n".join(closing[8:])),
        compaction(),
        piped(9, "sed -n '1,7p' docs/engineering/closing-work.md"),
        piped(10, "sed -n '8,$p' docs/engineering/closing-work.md"),
        piped_result(10, "\n".join(closing[7:])),
        # The Read tool with a range counts the same way, with its line numbers.
        compaction(),
        read_range(11, "docs/engineering/closing-work.md", 1, 7),
        piped_result(11, "\n".join(f"{n}\t{line}" for n, line in enumerate(closing[:7], 1))),
        read_range(12, "docs/engineering/closing-work.md", 8, 20),
        piped_result(12, "\n".join(f"{n}\t{line}" for n, line in enumerate(closing[7:], 8))),
        # Its whole read leaves nothing to complete either, and lines beside a diff may be the diff's.
        read_range(16, "docs/engineering/closing-work.md", 1, 7),
        piped_result(16, "\n".join(closing[:7])),
        read_range(17, "docs/engineering/closing-work.md"),
        read_range(18, "docs/engineering/closing-work.md", 8, 20),
        piped_result(18, "\n".join(closing[7:])),
        compaction(),
        piped(19, "head -7 docs/engineering/closing-work.md"),
        piped_result(19, "\n".join(closing[:7])),
        piped(20, "tail -1 docs/engineering/closing-work.md; git diff"),
        piped_result(20, "\n".join(closing[-1:] + ["diff --git a/x b/x", "@@ -8 +8 @@"] + closing[7:])),
    ]
    CLOSING = "docs/engineering/closing-work.md"
    in_parts = [(1, "Bash", CLOSING, True, "command"), (2, "Bash", "docs/engineering/testing.md", False, "command"),
                (3, "Bash", CLOSING, False, "command"), (4, "Bash", CLOSING, True, "command"),
                (5, "Bash", CLOSING, True, "command"), (6, "Bash", CLOSING, False, "command"),
                (7, "Bash", CLOSING, True, "command"), (8, "Bash", CLOSING, False, "command"),
                (9, "Bash", CLOSING, True, "command"), (10, "Bash", CLOSING, True, "command"),
                (11, "Bash", CLOSING, True, "command"), (12, "Bash", CLOSING, True, "command"),
                (13, "Bash", CLOSING, True, "command"),
                (14, "Read", CLOSING, True, "command"), (15, "Read", CLOSING, False, "command"),
                (16, "Read", CLOSING, True, "command"), (17, "Read", CLOSING, False, "command"),
                (18, "Read", CLOSING, True, "command"), (19, "Bash", CLOSING, True, "command"),
                (20, "Bash", CLOSING, True, "command")]
    got_parts = list(reads(parted, instructions, closing_texts))
    if got_parts != in_parts:
        print("self-test failed: a file read whole over several calls", file=sys.stderr)
        for line in sorted(set(got_parts) ^ set(in_parts)):
            print(("unexpected " if line in got_parts else "missing    ") + repr(line), file=sys.stderr)
        return 1

    codex_parts = [
        json.dumps({"type": "session_meta", "payload": {"cwd": "C:\\work\\game"}}),
        codex_call(1, "head -12 docs/engineering/closing-work.md"), codex_result(1, "\n".join(closing[:12])),
        json.dumps({"type": "compacted", "payload": {"message": "summary"}}),
        codex_call(2, "tail -2 docs/engineering/closing-work.md"), codex_result(2, "\n".join(closing[-2:])),
        codex_call(3, "head -12 docs/engineering/closing-work.md"), codex_result(3, "\n".join(closing[:12])),
    ]
    got_codex_parts = [(n, part) for n, _, _, part, _ in reads(codex_parts, instructions, closing_texts, harness="codex")]
    if got_codex_parts != [(1, True), (2, True), (3, False)]:
        print(f"self-test failed: a Codex session's file read over several calls: {got_codex_parts}", file=sys.stderr)
        return 1

    # An instruction path that holds nothing would make every session look as if it read nothing.
    for given in (["no-such-folder"], ["no-such-file.md"]):
        try:
            instruction_files(given)
        except ValueError:
            continue
        print(f"self-test failed: {given} holds no instruction file, but passed", file=sys.stderr)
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
    parser.add_argument("--harness", choices=["auto", *sorted(ADAPTERS)], default="auto",
                        help="transcript format adapter (default: auto, told from each transcript's records)")
    parser.add_argument("--no-git-history", action="store_true",
                        help="do not scan committed Git history for past versions of instruction files")
    parser.add_argument("transcripts", nargs="*", type=Path)
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not args.instructions or not args.transcripts:
        parser.error("give --instructions and at least one transcript")
    try:
        instructions = instruction_files(args.instructions)
    except ValueError as error:
        parser.error(str(error))
    texts = {name: Path(name).read_text(encoding="utf-8") for name in instructions if Path(name).is_file()}
    history = None if args.no_git_history else git_history_versions(instructions, Path.cwd())
    roots = args.root
    unknown = False
    for transcript in args.transcripts:
        if len(args.transcripts) > 1:
            print(f"# {transcript}")
        harness = args.harness
        if harness == "auto":
            with transcript.open(encoding="utf-8") as lines:
                harness = detect(lines)
            if harness is None:
                print(f"{transcript}: no adapter knows this transcript's format, so its reads are unknown, not none; "
                      f"register one in ADAPTERS", file=sys.stderr)
                unknown = True
                continue
        outside: list[int] = []
        counted: list[str] = list(roots)
        worked: list[str] = []
        with transcript.open(encoding="utf-8") as lines:
            for number, tool, name, partial, how in reads(lines, instructions, texts, roots, harness=harness,
                                                          history=history, outside=outside,
                                                          counted=counted, worked=worked):
                print(f"{number}\t{tool}\t{name}" + ("\tpart" if partial else "") + ("" if how == "command" else f"\t{how}"))
        if outside:
            print(left_out_line(outside, counted, worked))
    return 2 if unknown else 0


if __name__ == "__main__":
    sys.exit(main())
