#!/usr/bin/env python3
"""Keep the "Last changed" column of the README's pillar tables true.

    python3 tools/last_changed.py              # at a release: update the column
    python3 tools/last_changed.py --check      # the same, but only report
    python3 tools/last_changed.py --self-test

Run it when cutting a release, after setting the new version in the README. A pillar
whose folder differs from the release its row names gets the README's version. The
folder's examples and samples do not count, because no project installs or follows
them. The comparison is with that release's tag, so it needs a clone that has the
tags, and it includes changes that are not committed yet.

Exit codes: 0 up to date or updated, 1 --check found a row to update, 2 it could not run.
"""
import argparse
import re
import subprocess
import sys
import tempfile
from collections.abc import Callable
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = "README.md"
VERSION = re.compile(r"This is version \*\*(\d+\.\d+\.\d+)\*\*")
ROW = re.compile(r"^(\| \[[^\]]+\]\(modules/([a-z]+)/README\.md\) \|.*\| )(\d+\.\d+\.\d+)( \|)$", re.M)
NOT_COUNTED = ("examples", "samples")


def current(readme: str) -> str | None:
    """The version the README says this is."""
    found = VERSION.search(readme)
    return found.group(1) if found else None


def labels(readme: str) -> dict[str, str]:
    """The release in which the README says each pillar last changed."""
    return {pillar: version for _, pillar, version, _ in ROW.findall(readme)}


def changed_since(pillar: str, version: str, root: Path = ROOT) -> bool:
    """Whether the pillar's folder differs from that release, files not committed included."""
    folder = f"modules/{pillar}"
    paths = [folder, *(f":(exclude){folder}/{name}" for name in NOT_COUNTED)]
    git = ["git", "-C", str(root)]
    differs = subprocess.run([*git, "diff", "--quiet", f"v{version}", "--", *paths], capture_output=True, text=True)
    if differs.returncode not in (0, 1):
        raise RuntimeError(differs.stderr.strip() or f"git diff against v{version} failed")
    new = subprocess.run([*git, "ls-files", "--others", "--exclude-standard", "--", *paths],
                         capture_output=True, text=True, check=True).stdout
    return differs.returncode == 1 or bool(new.strip())


def updated(readme: str, changed: Callable[[str, str], bool]) -> str:
    """The README with its version in the row of every pillar that changed."""
    now = current(readme)
    return ROW.sub(lambda m: m[1] + (now if m[3] != now and changed(m[2], m[3]) else m[3]) + m[4], readme)


def self_test() -> int:
    readme = ("| [One](modules/one/README.md) | First | 0.1.0 |\n| [Two](modules/two/README.md) | Second | 0.1.0 |\n"
              "| [Three](modules/three/README.md) | Third | 0.1.0 |\n| [Four](modules/four/README.md) | Fourth | 0.1.0 |\n\n"
              "This is version **0.2.0**.\n")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        root = Path(folder)

        def git(*args: str) -> None:
            subprocess.run(["git", "-C", folder, "-c", "user.name=t", "-c", "user.email=t@example.com",
                            "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false", *args],
                           check=True, capture_output=True)

        def write(name: str, text: str) -> None:
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")

        git("init", "-q")
        for pillar in ("one", "two", "three", "four"):
            write(f"modules/{pillar}/README.md", "rules\n")
            write(f"modules/{pillar}/examples/a.md", "example\n")
        git("add", "-A")
        git("commit", "-qm", "0.1.0")
        git("tag", "v0.1.0")
        write("modules/two/README.md", "new rules\n")
        git("commit", "-qam", "change two")
        write("modules/three/examples/a.md", "new example\n")
        write("modules/four/instructions/new.md", "a file not added yet\n")
        got = labels(updated(readme, lambda pillar, version: changed_since(pillar, version, root)))
        want = {"one": "0.1.0", "two": "0.2.0", "three": "0.1.0", "four": "0.2.0"}
        if got != want:
            print(f"self-test failed: got {got}, want {want}", file=sys.stderr)
            return 2
        try:
            changed_since("one", "9.9.9", root)
        except RuntimeError:
            pass
        else:
            print("self-test failed: a release without a tag was accepted", file=sys.stderr)
            return 2
    print("self-test passed: 4 pillars and a missing tag")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Update the README's Last changed column at a release.")
    parser.add_argument("--check", action="store_true", help="report the rows to update and change nothing")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    path = ROOT / README
    raw = path.read_bytes().decode("utf-8")
    readme = raw.replace("\r\n", "\n")
    if current(readme) is None or not labels(readme):
        print(f"{README}: no version, or no pillar row with a release", file=sys.stderr)
        return 2
    try:
        result = updated(readme, changed_since)
    except RuntimeError as error:
        print(f"cannot compare: {error}; fetch the release tags first", file=sys.stderr)
        return 2
    before, after = labels(readme), labels(result)
    moved = [pillar for pillar in after if after[pillar] != before[pillar]]
    for pillar in moved:
        print(f"{pillar}: {before[pillar]} -> {after[pillar]}")
    if not moved:
        print("every pillar's row is up to date")
    elif not args.check:
        path.write_bytes((result.replace("\n", "\r\n") if "\r\n" in raw else result).encode("utf-8"))
    return 1 if moved and args.check else 0


if __name__ == "__main__":
    sys.exit(main())
