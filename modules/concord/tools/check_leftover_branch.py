#!/usr/bin/env python3
"""Check whether a merged branch the host left behind is safe to delete.

Reference script for Concord's CONCORD-MERGE and CONCORD-SWEEP
(modules/concord/instructions/version-control.md, "have merged your own work").
Where the host deletes merged branches by itself, it still leaves a branch that
was merged inside another, because that branch has no merged pull request of its
own. Run this inside the project's clone, whose host is the remote `origin`:

    python check_leftover_branch.py BRANCH [--default main] [--no-gh]
    python check_leftover_branch.py --self-test

It keeps the branch in a shallow clone. Otherwise it fetches every branch of
origin with prune, `+refs/heads/*:refs/remotes/origin/*`, whatever the clone's
own refspec, and takes the branch's tip on the server, or its local tip if it
exists only locally. Then it checks:

(a) The tip is an ancestor of origin/<default>. A squash- or rebase-merged
    branch fails this and is kept. So is a local copy with commits that are
    neither on the server nor in origin/<default>.
(b) No other branch builds on the branch's own commits. <M> is the first commit
    of origin/<default>'s first-parent line after the tip that contains it: the
    commit that brought it in. The roots are the commits of <M>^1..<tip> whose
    parents all lie outside that range, and any branch built on the branch's
    own commits contains one. `git branch -a --contains <root>... --no-contains
    <M> --no-merged origin/<default>` must name nothing but the branch's own
    copies, compared literally and with case, so `fix-aXb` is not `fix-a.b` and
    `LC` is not `lc`. A branch that has since merged the default branch holds
    <M> and does not block.
(c) `gh pr list --state open -R <host/owner/repo>` with `--base <branch>` and
    with `--head <branch>` lists nothing. The repository comes from origin's URL,
    and a URL that names none keeps the branch. On a host without gh, --no-gh
    skips this check and says so; then look for open pull requests yourself.

It fails closed: every command must exit 0, and an error, an empty answer where
one is expected, or no <M> keeps the branch. Branches that exist only in another
clone are invisible to (b). The last line is `delete: <branch> <sha>`, with the
command that restores it, and the exit code 0; or `keep: <branch>: <reason>`
and 1. Wrong arguments or a failed self-test exit 2.

It never deletes anything itself. Delete with a plain `git push origin --delete
<branch>`, never forced, accepting the short race between this check and the
delete, then remove the local branch with `git branch -d <branch>`, never -D.
A branch only in this clone is deleted with `git branch -d` alone. Report the
branch and its sha so it can be restored.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from collections.abc import Callable
from pathlib import Path

REMOTE = "origin"
GIT = "git"
# Runs gh in the clone with the given arguments and returns its exit code and output.
Gh = Callable[[Path, list[str]], tuple[int, str]]


class Keep(Exception):
    """A check failed, or a command failed or answered unexpectedly: keep the branch."""


def run_gh(repo: Path, args: list[str]) -> tuple[int, str]:
    done = subprocess.run(["gh", *args], cwd=repo, capture_output=True)
    return done.returncode, done.stdout.decode("utf-8", "replace")


def host_repo(url: str) -> str | None:
    """`HOST/OWNER/REPO` for gh's -R, from a remote URL such as https://HOST/OWNER/REPO.git or git@HOST:OWNER/REPO."""
    match = (re.fullmatch(r"(?:https?|ssh|git)://(?:[^@/]+@)?([^/:]+)(?::\d*)?/([^/]+)/([^/]+?)(?:\.git)?/?", url)
             or re.fullmatch(r"(?:[^@/]+@)?([^/:]{2,}):([^/]+)/([^/]+?)(?:\.git)?/?", url))
    return "/".join(match.groups()) if match else None


def git(repo: Path, *args: str, allow: tuple[int, ...] = (0,)) -> tuple[int, str]:
    """Run git in the clone. Any exit code outside `allow` keeps the branch."""
    try:
        done = subprocess.run([GIT, "-C", str(repo), *args], capture_output=True)
    except OSError as error:
        raise Keep(f"git did not run: {error}") from None
    if done.returncode not in allow:
        error = done.stderr.decode("utf-8", "replace").strip().splitlines()
        raise Keep(f"`git {' '.join(args)}` exited {done.returncode}" + (f": {error[-1]}" if error else ""))
    # Ref names are bytes to Git; keep them exact rather than replace what does not decode.
    return done.returncode, done.stdout.decode("utf-8", "surrogateescape")


def output(repo: Path, *args: str) -> str:
    text = git(repo, *args)[1].strip()
    if not text:
        raise Keep(f"`git {' '.join(args)}` printed nothing")
    return text


def check(repo: Path, branch: str, default: str | None, gh: Gh | None = run_gh) -> list[str]:
    """Return the report; its last line starts with `delete:` or `keep:`."""
    report: list[str] = []
    try:
        report.append(decide(repo, branch, default, gh, report))
    except Keep as reason:
        report.append(f"keep: {branch}: {reason}")
    return report


def decide(repo: Path, branch: str, default: str | None, gh: Gh | None, report: list[str]) -> str:
    code, named = git(repo, "check-ref-format", "--branch", branch, allow=(0, 1, 128))
    if branch.startswith("-") or code or named.strip() != branch:
        raise Keep("not a valid branch name")
    if output(repo, "rev-parse", "--is-shallow-repository") != "false":
        raise Keep("shallow clone: fetch full history first, such as with `git fetch --unshallow`")
    # Every branch on the server, whatever the clone's own refspec, such as a single-branch clone's.
    git(repo, "fetch", "--quiet", "--prune", REMOTE, f"+refs/heads/*:refs/remotes/{REMOTE}/*")
    # Every ref by its exact name, so neither a `.` nor a letter's case can stand for another.
    refs: dict[str, str] = {}
    for line in output(repo, "for-each-ref", "--format=%(objectname) %(refname)",
                       "refs/heads/", f"refs/remotes/{REMOTE}/").splitlines():
        sha, name = line.split(" ", 1)
        refs[name] = sha
    if default is None:
        prefix = f"refs/remotes/{REMOTE}/"
        code, head = git(repo, "symbolic-ref", "--quiet", f"{prefix}HEAD", allow=(0, 1))
        if code or not head.strip().startswith(prefix):
            raise Keep(f"{REMOTE}/HEAD does not name the default branch; pass --default")
        default = head.strip()[len(prefix):]
    if branch == default:
        raise Keep("it is the default branch")
    server, local = f"refs/remotes/{REMOTE}/{branch}", f"refs/heads/{branch}"
    tip_ref = server if server in refs else local if local in refs else None
    if tip_ref is None:
        raise Keep(f"no branch of that name on {REMOTE} or in this clone")
    if f"refs/remotes/{REMOTE}/{default}" not in refs:
        raise Keep(f"no {REMOTE}/{default} to compare with")
    sha, head = refs[tip_ref], refs[f"refs/remotes/{REMOTE}/{default}"]
    report.append(f"tip: {sha} ({tip_ref})")
    if sha == head:
        raise Keep(f"its tip is {REMOTE}/{default}'s tip, so no commit shows where it came in")

    code, _ = git(repo, "merge-base", "--is-ancestor", sha, head, allow=(0, 1))
    if code:
        raise Keep(f"(a) its tip is not in {REMOTE}/{default}, as after a squash or rebase merge")
    if tip_ref == server and local in refs and refs[local] != sha:
        code, _ = git(repo, "merge-base", "--is-ancestor", refs[local], head, allow=(0, 1))
        if code:
            raise Keep(f"(a) {local} has commits that are neither on {REMOTE} nor in {REMOTE}/{default}")
    report.append(f"ok (a): its tip is in {REMOTE}/{default}")

    # <M>: the first commit of the default branch's first-parent line that holds the tip.
    line = output(repo, "rev-list", "--first-parent", "--reverse", f"{sha}..{head}").split()
    holding = set(output(repo, "rev-list", "--ancestry-path", f"{sha}..{head}").split())
    merge = next((commit for commit in line if commit in holding), None)
    if merge is None:
        raise Keep(f"no commit on {REMOTE}/{default}'s first-parent line brought it in")
    base = output(repo, "rev-parse", "--verify", f"{merge}^1^{{commit}}")
    rows = [row.split() for row in git(repo, "rev-list", "--parents", f"{base}..{sha}")[1].splitlines()]
    own = {row[0] for row in rows}
    roots = sorted(row[0] for row in rows if not any(parent in own for parent in row[1:]))
    if not roots:
        raise Keep(f"it has no commits of its own off {REMOTE}/{default}'s first-parent line, "
                   "as after a fast-forward, so nothing shows what builds on it")
    report.append(f"brought in by {merge}; its own commits start at {' '.join(roots)}")

    contains = [arg for root in roots for arg in ("--contains", root)]
    listed = git(repo, "branch", "-a", "--format=%(refname)", *contains,
                 "--no-contains", merge, "--no-merged", head)[1].splitlines()
    others = sorted(name for name in listed if name.strip() and name not in (server, local))
    if others:
        raise Keep(f"(b) {', '.join(others)} build on it")
    report.append("ok (b): no other branch builds on it")

    if gh is None:
        report.append("skipped (c): --no-gh; look for open pull requests based on it or from it on the host")
    else:
        # Name the repository, or gh may ask another one, such as one set with `gh repo set-default`.
        url = git(repo, "config", "--get", f"remote.{REMOTE}.url", allow=(0, 1))[1].strip()
        slug = host_repo(url) or host_repo(output(repo, "remote", "get-url", REMOTE))
        if slug is None:
            raise Keep(f"(c) {REMOTE}'s URL names no host repository for gh; pass --no-gh and look on the host")
        for side, relation in (("--base", "based on it"), ("--head", "from it")):
            args = ["pr", "list", side, branch, "--state", "open", "--json", "number", "-R", slug]
            try:
                code, text = gh(repo, args)
            except OSError as error:
                raise Keep(f"(c) gh did not run: {error}") from None
            if code:
                raise Keep(f"(c) `gh {' '.join(args)}` exited {code}")
            try:
                found = json.loads(text)
            except ValueError:
                raise Keep(f"(c) `gh {' '.join(args)}` did not print a JSON list") from None
            if not isinstance(found, list):
                raise Keep(f"(c) `gh {' '.join(args)}` did not print a JSON list")
            if found:
                numbers = ", ".join(f"#{pr.get('number', '?')}" if isinstance(pr, dict) else "?" for pr in found)
                raise Keep(f"(c) open pull request {numbers} is {relation}")
        report.append("ok (c): no open pull request is based on it or from it")

    if tip_ref == server:
        report.append(f"delete it with: git push {REMOTE} --delete {branch}  (never forced)")
        restore = f"git push {REMOTE} {sha}:refs/heads/{branch}"
    else:
        report.append(f"it is only in this clone; delete it with: git branch -d {branch}")
        restore = f"git branch {branch} {sha}"
    return f"delete: {branch} {sha} (restore with: {restore})"


# --- self-test -------------------------------------------------------------

class Scratch:
    """A bare `origin` and a clone of it, in their own folder, with `main` holding one commit."""

    def __init__(self, top: Path, ref_format: str | None = None) -> None:
        fmt = [f"--ref-format={ref_format}"] if ref_format else []
        self.origin = top / "origin.git"
        self.clone = top / "clone"
        self.files = 0
        run(None, "init", "-q", "--bare", "--initial-branch=main", *fmt, str(self.origin))
        run(None, "init", "-q", "--initial-branch=main", *fmt, str(self.clone))
        self.git("config", "user.name", "Self Test")
        self.git("config", "user.email", "self-test@example.invalid")
        # origin names a host repository, as in a real clone; Git is sent to the bare one instead.
        self.git("remote", "add", REMOTE, HOST_URL)
        self.git("config", f"url.{self.origin.as_uri()}.insteadOf", HOST_URL)
        self.commit()
        self.git("push", "-q", "-u", REMOTE, "main")
        self.git("remote", "set-head", REMOTE, "main")

    def git(self, *args: str) -> str:
        return run(self.clone, *args)

    def commit(self) -> str:
        # Numbered files, so names that differ only in case never share one on Windows.
        self.files += 1
        name = f"f{self.files}.txt"
        (self.clone / name).write_text(f"{self.files}\n", encoding="utf-8")
        self.git("add", name)
        self.git("commit", "-q", "-m", name)
        return self.git("rev-parse", "HEAD").strip()

    def branch(self, name: str, start: str, commits: int = 1, push: bool = True) -> str:
        self.git("switch", "-q", "-c", name, start)
        for _ in range(commits):
            tip = self.commit()
        if push:
            self.git("push", "-q", REMOTE, name)
        self.git("switch", "-q", "main")
        return tip

    def merged_inside(self, leftover: str = "leftover", push: bool = True) -> str:
        """Merge `leftover` into `carrier`, merge `carrier` into main, and delete `carrier` as a host would."""
        tip = self.branch(leftover, "main", commits=2, push=push)
        self.git("switch", "-q", "-c", "carrier", "main")
        self.commit()
        self.git("merge", "-q", "--no-ff", "-m", "merge leftover", leftover)
        self.git("push", "-q", REMOTE, "carrier")
        self.git("switch", "-q", "main")
        self.commit()
        self.git("merge", "-q", "--no-ff", "-m", "merge carrier", "carrier")
        self.git("push", "-q", REMOTE, "main")
        self.git("push", "-q", REMOTE, "--delete", "carrier")
        self.git("branch", "-q", "-D", "carrier")
        return tip


def run(repo: Path | None, *args: str) -> str:
    cmd = ["git", *(["-C", str(repo)] if repo else []), *args]
    done = subprocess.run(cmd, capture_output=True, text=True)
    if done.returncode:
        raise RuntimeError(f"{' '.join(cmd)}: {done.stderr.strip()}")
    return done.stdout


HOST_URL = "https://git.example.invalid/example/scratch.git"
HOST_REPO = "git.example.invalid/example/scratch"


def no_prs(_repo: Path, _args: list[str]) -> tuple[int, str]:
    return 0, "[]\n"


def self_test() -> int:
    script = Path(__file__).resolve()
    isolated = {"GIT_CONFIG_NOSYSTEM": "1", "GIT_TERMINAL_PROMPT": "0"}
    saved = {key: os.environ.get(key) for key in [*isolated, "GIT_CONFIG_GLOBAL"]}
    results: dict[str, bool] = {}
    notes: list[str] = []
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        root = Path(tmp).resolve()
        empty = root / "empty.gitconfig"
        empty.write_text("", encoding="utf-8")
        # Neither the global nor the system Git config, nor its default branch or prune setting, may matter.
        os.environ.update(isolated, GIT_CONFIG_GLOBAL=str(empty))
        try:
            cases = 0

            def scratch(ref_format: str | None = None) -> Scratch:
                nonlocal cases
                cases += 1
                return Scratch(root / f"case{cases}", ref_format)

            def verdict(name: str, report: list[str], expect: str, *needles: str) -> None:
                last = report[-1] if report else ""
                ok = last.startswith(expect) and all(needle in last for needle in needles)
                results[name] = ok
                if not ok:
                    notes.append(f"{name}: last line was {last!r}")

            # The plain case: merged inside another branch, nothing on it.
            s = scratch()
            tip = s.merged_inside()
            verdict("plain leftover deleted", check(s.clone, "leftover", "main", no_prs),
                    "delete: leftover ", tip, f"git push {REMOTE} {tip}:refs/heads/leftover")

            # A branch stacked on the tip.
            s = scratch()
            tip = s.merged_inside()
            s.branch("stacked", tip)
            verdict("stacked on the tip", check(s.clone, "leftover", "main", no_prs),
                    "keep: leftover: ", f"refs/remotes/{REMOTE}/stacked")

            # A branch started from an earlier commit of the leftover does not hold its tip.
            s = scratch()
            tip = s.merged_inside()
            s.branch("early", f"{tip}~1")
            verdict("started from an earlier commit", check(s.clone, "leftover", "main", no_prs),
                    "keep: leftover: ", f"refs/remotes/{REMOTE}/early")

            # A squash merge leaves the tip outside the default branch.
            s = scratch()
            s.branch("leftover", "main", commits=2)
            s.git("merge", "-q", "--squash", "leftover")
            s.git("commit", "-q", "-m", "squash leftover")
            s.git("push", "-q", REMOTE, "main")
            verdict("squash merge kept", check(s.clone, "leftover", "main", no_prs),
                    "keep: leftover: ", "(a)")

            # A tip equal to the default branch's tip: no commit shows where it came in.
            s = scratch()
            s.branch("leftover", "main")
            s.git("merge", "-q", "--ff-only", "leftover")
            s.git("push", "-q", REMOTE, "main")
            verdict("tip equal to the default tip", check(s.clone, "leftover", "main", no_prs),
                    "keep: leftover: ", "tip")

            # Fast-forwarded, then the default branch moved on: no commits of its own to look for.
            s = scratch()
            s.branch("leftover", "main")
            s.git("merge", "-q", "--ff-only", "leftover")
            s.commit()
            s.git("push", "-q", REMOTE, "main")
            verdict("fast-forwarded kept", check(s.clone, "leftover", "main", no_prs),
                    "keep: leftover: ", "no commits of its own")

            # A fetch refspec narrowed to main, as in a single-branch clone, must not hide what builds on it.
            s = scratch()
            tip = s.merged_inside()
            s.branch("early", f"{tip}~1")
            s.git("branch", "-q", "-D", "early")
            for name in ("early", "leftover"):
                s.git("update-ref", "-d", f"refs/remotes/{REMOTE}/{name}")
            s.git("config", f"remote.{REMOTE}.fetch", f"+refs/heads/main:refs/remotes/{REMOTE}/main")
            verdict("narrow fetch refspec", check(s.clone, "leftover", "main", no_prs),
                    "keep: leftover: ", f"refs/remotes/{REMOTE}/early")

            # A local copy with a commit the server and the default branch lack.
            s = scratch()
            s.merged_inside()
            s.git("switch", "-q", "leftover")
            s.commit()
            s.git("switch", "-q", "main")
            verdict("diverged local copy", check(s.clone, "leftover", "main", no_prs),
                    "keep: leftover: ", "refs/heads/leftover")

            # A shallow clone cannot show where the branch came in.
            s = scratch()
            s.merged_inside()
            shallow = s.clone.parent / "shallow"
            run(None, "clone", "-q", "--depth=1", "--no-single-branch", s.origin.as_uri(), str(shallow))
            verdict("shallow clone", check(shallow, "leftover", "main", no_prs), "keep: leftover: ", "shallow")

            # A missing ref, and a name that is no branch name.
            s = scratch()
            s.merged_inside()
            verdict("missing ref", check(s.clone, "nosuch", "main", no_prs), "keep: nosuch: ", "no branch")
            verdict("option-like name", check(s.clone, "--all", "main", no_prs), "keep: --all: ", "not a valid")
            verdict("missing default", check(s.clone, "leftover", "nosuch", no_prs),
                    "keep: leftover: ", f"{REMOTE}/nosuch")

            # A failing, silent, garbled or absent gh keeps the branch.
            def gh_returning(code: int, out: str) -> Gh:
                return lambda _repo, _args: (code, out)

            def gh_missing(_repo: Path, _args: list[str]) -> tuple[int, str]:
                raise FileNotFoundError("gh")

            # A failing gh may still print an empty list; only its exit code tells.
            for name, gh, needle in [("failing gh", gh_returning(1, "[]\n"), "exited 1"),
                                     ("silent gh", gh_returning(0, ""), "JSON"),
                                     ("garbled gh", gh_returning(0, "not json"), "JSON"),
                                     ("absent gh", gh_missing, "did not run")]:
                verdict(name, check(s.clone, "leftover", "main", gh), "keep: leftover: (c)", needle)

            # An open pull request based on the branch, or from it; gh is asked about the exact name.
            calls: list[list[str]] = []

            def gh_open(side: str) -> Gh:
                def fake(repo: Path, args: list[str]) -> tuple[int, str]:
                    calls.append(args)
                    return 0, '[{"number": 7}]\n' if side in args else "[]\n"
                return fake

            verdict("open pull request based on it", check(s.clone, "leftover", "main", gh_open("--base")),
                    "keep: leftover: ", "#7")
            verdict("open pull request from it", check(s.clone, "leftover", "main", gh_open("--head")),
                    "keep: leftover: ", "#7")
            results["gh asked about both sides"] = all(
                any(args[:4] == ["pr", "list", side, "leftover"] and "open" in args for args in calls)
                for side in ("--base", "--head"))
            results["gh pointed at origin's repository"] = bool(calls) and all(
                args[-2:] == ["-R", HOST_REPO] for args in calls)

            # gh would pick its own default repository if origin's URL named none; keep instead.
            s.git("remote", "set-url", REMOTE, s.origin.as_uri())
            verdict("origin without a host repository", check(s.clone, "leftover", "main", no_prs),
                    "keep: leftover: (c)", "repository")
            s.git("remote", "set-url", REMOTE, HOST_URL)
            results["host repository from origin's URL"] = all(host_repo(url) == want for url, want in [
                ("https://github.com/owner/repo.git", "github.com/owner/repo"),
                ("https://github.com/owner/repo/", "github.com/owner/repo"),
                ("https://user@ghe.example.com:8443/owner/repo", "ghe.example.com/owner/repo"),
                ("git@github.com:owner/repo.git", "github.com/owner/repo"),
                ("ssh://git@github.com:22/owner/repo.git", "github.com/owner/repo"),
                ("file:///srv/git/repo.git", None),
                ("/srv/git/repo.git", None),
                ("C:/git/repo.git", None),
                ("https://github.com/owner", None),
            ])

            # --no-gh skips (c) and says so.
            report = check(s.clone, "leftover", "main", None)
            results["--no-gh says so"] = (report[-1].startswith("delete: leftover ")
                                          and any(line.startswith("skipped (c)") for line in report))

            # A `.` in the name is no wildcard.
            s = scratch()
            tip = s.merged_inside("fix-a.b")
            s.branch("fix-aXb", tip)
            verdict("dot is literal", check(s.clone, "fix-a.b", "main", no_prs),
                    "keep: fix-a.b: ", f"refs/remotes/{REMOTE}/fix-aXb")

            # Names that differ only in case, where the refs can hold both.
            case_ok = None
            for ref_format in ("reftable", None):
                try:
                    s = scratch(ref_format)
                    tip = s.merged_inside("lc")
                    s.branch("LC", tip)
                except RuntimeError:
                    continue
                listed = s.git("for-each-ref", "--format=%(refname)").split()
                if {"refs/heads/lc", "refs/heads/LC", f"refs/remotes/{REMOTE}/lc",
                        f"refs/remotes/{REMOTE}/LC"} <= set(listed):
                    case_ok = ref_format or "files"
                    break
            if case_ok:
                verdict("case is literal", check(s.clone, "lc", "main", no_prs),
                        "keep: lc: ", f"refs/remotes/{REMOTE}/LC")
            else:
                print("note: skipped the case test: this Git and filesystem cannot hold refs `lc` and `LC` at once")

            # A branch built on the leftover that has since merged the default branch does not block.
            s = scratch()
            tip = s.merged_inside()
            s.git("switch", "-q", "-c", "later", tip)
            s.commit()
            s.git("merge", "-q", "--no-ff", "-m", "merge main", "main")
            s.git("push", "-q", REMOTE, "later")
            s.git("switch", "-q", "main")
            verdict("merged the default branch since", check(s.clone, "leftover", "main", no_prs),
                    "delete: leftover ", tip)

            # A branch deleted on the server but still known to the clone is pruned, whatever the setting.
            s = scratch()
            tip = s.merged_inside()
            s.branch("gone", tip)
            s.git("branch", "-q", "-D", "gone")
            run(s.origin, "update-ref", "-d", "refs/heads/gone")
            s.git("config", "fetch.prune", "false")
            verdict("pruned before the check", check(s.clone, "leftover", "main", no_prs),
                    "delete: leftover ", tip)

            # A leftover that was never pushed is judged by its local tip.
            s = scratch()
            tip = s.merged_inside(push=False)
            verdict("local-only leftover", check(s.clone, "leftover", "main", no_prs),
                    "delete: leftover ", tip, f"git branch leftover {tip}")

            # Without git, a keep line rather than a traceback.
            global GIT
            GIT = "git-missing-for-self-test"
            try:
                verdict("git missing", check(s.clone, "leftover", "main", no_prs), "keep: leftover: ", "git did not run")
            finally:
                GIT = "git"

            # The command line: origin/HEAD gives the default, exit 0 only for delete.
            s = scratch()
            tip = s.merged_inside()

            def cli(*args: str) -> tuple[int, list[str]]:
                done = subprocess.run([sys.executable, str(script), *args], cwd=s.clone,
                                      capture_output=True, text=True)
                return done.returncode, (done.stdout + done.stderr).splitlines()

            code, lines = cli("leftover", "--no-gh")
            results["command line deletes"] = (code == 0 and bool(lines)
                                               and lines[-1].startswith(f"delete: leftover {tip}"))
            code, lines = cli("nosuch", "--no-gh")
            results["command line keeps"] = code == 1 and bool(lines) and lines[-1].startswith("keep: nosuch: ")
            # Since Git 2.48 a fetch sets origin/HEAD again unless told not to.
            s.git("config", f"remote.{REMOTE}.followRemoteHEAD", "never")
            s.git("remote", "set-head", REMOTE, "-d")
            code, lines = cli("leftover", "--no-gh")
            results["no origin/HEAD asks for --default"] = (code == 1 and bool(lines)
                                                           and lines[-1].startswith("keep: leftover: ")
                                                           and "--default" in lines[-1])
        finally:
            for key, value in saved.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value
    failed = [name for name, ok in results.items() if not ok]
    for name in failed:
        print(f"FAILED: {name}")
    for note in notes:
        print(f"  {note}")
    print(f"self-test {'failed' if failed else 'passed'}: {len(results) - len(failed)}/{len(results)} cases")
    return 2 if failed else 0


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("branch", help="the branch the host left behind")
    parser.add_argument("--default", help=f"the default branch; read from {REMOTE}/HEAD when left out")
    parser.add_argument("--no-gh", action="store_true",
                        help="skip check (c), the open pull requests, on a host without gh")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    report = check(Path.cwd(), args.branch, args.default, None if args.no_gh else run_gh)
    for line in report:
        print(line)
    return 0 if report[-1].startswith("delete: ") else 1


if __name__ == "__main__":
    sys.exit(main())
