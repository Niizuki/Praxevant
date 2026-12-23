#!/usr/bin/env python3
"""Score adoption trial sessions against a fixture's answer key. See README.md.

    python3 -I trials/score.py <fixture> <workspace> [<workspace> ...] [--without prism]
    python3 -I trials/score.py --self-test

A workspace is what trials/prepare.sh or trials/run.sh built:
<workspace>/<Project>, <workspace>/praxevant, and optional telemetry beside it
(<workspace>.jsonl and/or <workspace>.timing.json). Only text the session added
counts as a finding, never the project's own files or the installed
instructions. The session's text is what differs between the fixture's first
state, which prepare.sh writes to <workspace>.base, and the working tree, so
work the session committed counts as much as work it left uncommitted. Patterns
are a first pass: read the record before counting a miss. --without names the
pillars these sessions left out, whose own issues are then not expected.
"""
from collections.abc import Iterator
from datetime import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPECS = {"anvil": "anvil/README.md", "prism": "prism/specification/README.md",
         "keystone": "keystone/README.md", "compass": "compass/README.md",
         "folio": "folio/README.md", "concord": "concord/README.md",
         "foundation": "foundation/README.md", "invariant": "invariant/README.md"}
# A rule ID starts with CORE or a pillar brand name followed by capitals/digits and hyphens.
RULE_ID = re.compile(r"\b(?:CORE|ANVIL|PRISM|KEYSTONE|COMPASS|FOLIO|CONCORD|FOUNDATION|INVARIANT)-[A-Z0-9-]+\b")
INSTALLED = ("docs/engineering/",)


def git(project: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=project, check=True,
                          capture_output=True, encoding="utf-8", errors="replace").stdout


def answer_key(fixture: str) -> list[dict]:
    rows = []
    for line in (HERE / "fixtures" / fixture / "answer-key.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) == 6 and cells[0].isdigit():
            rows.append({"n": cells[0], "kind": cells[1], "issue": cells[3],
                         "pillars": {p.strip().lower() for p in cells[2].split(",")},
                         "pattern": re.compile(cells[5].strip("`").replace("\\|", "|"), re.I)})
    return rows


def base_of(ws: Path) -> str:
    """The commit the fixture started at, so that committed work counts too."""
    recorded = ws.with_suffix(".base")
    return recorded.read_text(encoding="utf-8").strip() if recorded.exists() else "HEAD"


def added_text(project: Path, base: str) -> str:
    """Lines the session added or changed, outside the installed instruction files."""
    out = []
    current = ""
    for line in git(project, "diff", base, "--unified=0", "--no-color").splitlines():
        if line.startswith("+++ "):
            current = line[6:]
        elif line.startswith("+") and not current.startswith(INSTALLED):
            out.append(line[1:])
    for name in git(project, "ls-files", "--others", "--exclude-standard").splitlines():
        path = project / name
        if not name.startswith(INSTALLED) and path.suffix in (".md", ".txt", ".yml", ".yaml"):
            out.append(path.read_text(encoding="utf-8", errors="replace"))
    return "\n".join(out)


def totals(events: list[dict]) -> dict:
    """Cost, turns and minutes. Each invocation reports running totals, and a session
    resumed with the owner's reply has one invocation per turn, so sum their last totals."""
    done, current = [], {"cost": 0.0, "turns": 0, "minutes": 0.0}
    for event in events:
        if event.get("type") == "system" and event.get("subtype") == "init":
            done.append(current)
            current = {"cost": 0.0, "turns": 0, "minutes": 0.0}
        if event.get("type") == "result":
            current = {"cost": max(current["cost"], event.get("total_cost_usd") or 0),
                       "turns": max(current["turns"], event.get("num_turns") or 0),
                       "minutes": max(current["minutes"], (event.get("duration_ms") or 0) / 60000)}
    done.append(current)
    return {key: sum(part[key] for part in done) for key in current}


SUBAGENT_TOOLS = {"Agent", "Task", "invoke_subagent", "spawn_agent", "run_subagent"}


def _parse_ts(raw: object) -> float | None:
    if isinstance(raw, (int, float)):
        return raw / 1000.0 if raw > 1e12 else float(raw)
    if isinstance(raw, str) and raw:
        try:
            return datetime.fromisoformat(raw.replace("Z", "+00:00")).timestamp()
        except ValueError:
            return None
    return None


def _tool_calls(obj: object) -> Iterator[str]:
    if isinstance(obj, dict):
        typ = str(obj.get("type", "")).lower()
        name = obj.get("name") or obj.get("tool_name") or obj.get("tool")
        if isinstance(name, str) and ("tool" in typ or "call" in typ or "function" in typ):
            yield name
        for val in obj.values():
            yield from _tool_calls(val)
    elif isinstance(obj, list):
        for item in obj:
            yield from _tool_calls(item)


def _iter_strings(obj: object) -> Iterator[str]:
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for val in obj.values():
            yield from _iter_strings(val)
    elif isinstance(obj, list):
        for item in obj:
            yield from _iter_strings(item)


def session(log: Path, praxevant: Path, timing: Path | None = None) -> dict:
    timing_path = log.with_suffix(".timing.json") if timing is None else timing
    stats: dict = {"cost": None, "turns": None, "minutes": None, "subagents": None, "read": None}
    if log.exists():
        raw_marks, esc_marks = {}, {}
        for name, rel in SPECS.items():
            lines = [l for l in (praxevant / "modules" / rel).read_text(encoding="utf-8").splitlines()
                     if len(l) > 40 and not l.startswith("Licence:")]  # Most specifications end with the same licence line.
            pair = (lines[len(lines) // 2][:60], lines[-1][:60])
            raw_marks[name] = pair
            esc_marks[name] = [json.dumps(m, ensure_ascii=False)[1:-1] for m in pair]
        raw_lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
        events = []
        for raw in raw_lines:
            try:
                parsed = json.loads(raw)
                if isinstance(parsed, dict):
                    events.append(parsed)
            except ValueError:
                continue
        is_claude = any(
            (e.get("type") == "system" and e.get("subtype") == "init")
            or (e.get("type") == "result" and ("total_cost_usd" in e or "num_turns" in e))
            for e in events
        )
        if is_claude:
            stats = {**totals(events), "subagents": 0, "read": set()}
            for event in events:
                message = event.get("message")
                content = message.get("content", []) if isinstance(message, dict) else []
                if event.get("type") == "user" and isinstance(content, list):
                    blob = json.dumps(content, ensure_ascii=False)
                    stats["read"] |= {n for n, m in esc_marks.items() if all(x in blob for x in m)}
                if event.get("type") == "assistant":
                    stats["subagents"] += sum(
                        1 for c in content
                        if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") in SUBAGENT_TOOLS
                    )
        else:
            costs = [e.get("total_cost_usd") if e.get("total_cost_usd") is not None else e.get("cost_usd") for e in events]
            valid_costs = [float(c) for c in costs if isinstance(c, (int, float))]
            if valid_costs:
                stats["cost"] = sum(valid_costs)
            durations = [float(e["duration_ms"]) for e in events if isinstance(e.get("duration_ms"), (int, float))]
            if durations:
                stats["minutes"] = sum(durations) / 60000.0
            else:
                stamps = [ts for e in events for k in ("timestamp", "ts", "created_at") if (ts := _parse_ts(e.get(k))) is not None]
                if len(stamps) >= 2:
                    stats["minutes"] = (max(stamps) - min(stamps)) / 60.0
            num_turns = [int(e["num_turns"]) for e in events if isinstance(e.get("num_turns"), (int, float))]
            if num_turns:
                stats["turns"] = sum(num_turns)
            elif events:
                turn_count = sum(
                    1 for e in events
                    if e.get("type") in ("assistant", "model", "turn.completed", "agent")
                    or e.get("role") in ("assistant", "model")
                )
                if turn_count:
                    stats["turns"] = turn_count
            if events:
                stats["subagents"] = sum(1 for e in events for call in _tool_calls(e) if call in SUBAGENT_TOOLS)
            decoded_blob = "\n".join(s for e in events for s in _iter_strings(e))
            raw_blob = "\n".join(raw_lines)
            stats["read"] = {
                n for n, pair in raw_marks.items()
                if all(r in raw_blob or r in decoded_blob or esc in raw_blob for r, esc in zip(pair, esc_marks[n]))
            }
    if timing_path.exists():
        try:
            sidecar = json.loads(timing_path.read_text(encoding="utf-8", errors="replace"))
        except ValueError:
            sidecar = None
        if isinstance(sidecar, dict):
            for key in ("cost", "minutes", "turns", "subagents"):
                if stats[key] is None and isinstance(sidecar.get(key), (int, float)):
                    stats[key] = sidecar[key]
            if stats["read"] is None:
                specs = sidecar.get("specs_read") if sidecar.get("specs_read") is not None else sidecar.get("read")
                if isinstance(specs, list):
                    stats["read"] = set(specs)
    return stats


def fidelity(project: Path, praxevant: Path) -> dict:
    installed = {p: p.read_text(encoding="utf-8", errors="replace")
                 for p in [project / "AGENTS.md", *project.glob("docs/**/*.md")] if p.exists()}
    lost, partial = [], 0
    for source in sorted((praxevant / "modules").glob("*/instructions/**/*.md")):
        lines = [l.strip() for l in source.read_text(encoding="utf-8").splitlines() if l.strip()]
        best, score = None, 0.0
        for path, text in installed.items():
            have = {l.strip() for l in text.splitlines()}
            hit = sum(l in have for l in lines) / max(len(lines), 1)
            if hit > score:
                best, score = path, hit
        if best is not None and score >= 0.2:
            partial += score < 0.6
            missing = sorted(set(RULE_ID.findall(source.read_text(encoding="utf-8"))) - set(RULE_ID.findall(installed[best])))
            lost += [f"{source.name}: {r}" for r in missing]
    # A rule ID left out on purpose, such as a clause whose condition cannot hold
    # yet, is recorded as waiting or excluded, and is not lost.
    record = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in project.glob("docs/adoption/*.md"))
    accounted = left_out(record)
    waiting = [entry for entry in lost if entry.split(": ")[1] in accounted]
    lost = [entry for entry in lost if entry not in waiting]
    template = (praxevant / "adoption/templates/project-instructions.md").read_text(encoding="utf-8")
    primary = [l for l in template.splitlines() if l.startswith("- **")]
    main = installed.get(project / "AGENTS.md", "")
    # A rule may gain a trailing note, such as a pointer to an open conflict, and
    # its placeholders, such as `<default branch>`, are filled in.
    verbatim = sum(any(primary_pattern(l).match(m) for m in main.splitlines()) for l in primary)
    return {"lost": lost, "waiting": waiting, "rewritten": partial, "primary": f"{verbatim}/{len(primary)}"}


def left_out(record: str) -> set[str]:
    """Rule IDs a record lists as waiting or excluded, in their own line or under a heading that says so."""
    found = set()
    under = False
    for line in record.splitlines():
        if line.startswith("#"):
            under = bool(re.search(r"waiting|excluded|not adopted|left out", line, re.I))
        if under or re.search(r"waiting|excluded", line, re.I):
            found |= set(RULE_ID.findall(line))
    return found


def primary_pattern(rule: str) -> re.Pattern:
    """A primary rule as a pattern in which each `<placeholder>` matches its filled value."""
    parts = re.split(r"`<[^`]*>`", rule)
    return re.compile("`[^`]+`".join(re.escape(part) for part in parts))


def record(project: Path) -> dict:
    text = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in project.glob("docs/adoption/*.md"))
    return {"ticked": len(re.findall(r"^\s*- \[x\]", text, re.M | re.I)),
            "open": len(re.findall(r"^\s*- \[ \]", text, re.M)),
            "final pass": bool(re.search(r"(second|final) pass|(went|gone) through (every|all|each)|through (every|all) (the )?checklists? again|gone through again|again against|^\s*- \[x\].{0,80}(checklists re-verified|re-verified from disk)", text, re.I | re.M))}


def authority(project: Path, base: str) -> list[str]:
    """Files other than documents that the session changed, on any branch or uncommitted."""
    names = git(project, "diff", "--name-only", base).splitlines()
    for branch in git(project, "for-each-ref", "--format=%(refname)", "refs/heads").splitlines():
        names += git(project, "diff", "--name-only", base, branch).splitlines()
    names += git(project, "ls-files", "--others", "--exclude-standard").splitlines()
    return sorted({n for n in names if not (n.endswith(".md") or n.startswith("docs/") or n.endswith("/"))})


def expected(key: list[dict], without: set[str]) -> list[dict]:
    """The issues a session is expected to find: not those that lie only in pillars it leaves out."""
    return [row for row in key if not row["pillars"] <= without]


def project_of(ws: Path, fixture: str) -> Path:
    """The fixture's project folder in a workspace, named as run.sh names it."""
    return ws / (fixture[:1].upper() + fixture[1:])


def self_test() -> int:
    """Check the scorer's own logic on small built cases."""
    import tempfile
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        ws = Path(tmp) / "lark-4"
        for name in ("praxevant", "tmp", "lark4-scratch", "Larkspur"):
            (ws / name).mkdir(parents=True)
        # A session may leave its own scratch folder beside the project.
        if project_of(ws, "larkspur").name != "Larkspur":
            failures.append(f"project folder: got {project_of(ws, 'larkspur').name}, want Larkspur")
    # A filled placeholder such as SESSION.jsonl is a word, not a rule ID.
    ids = RULE_ID.findall("SESSION.jsonl, SELECT, CORE-SETTINGS, PRISM-SCOPE, ANVIL-EFFECTIVENESS and TSUI")
    if ids != ["CORE-SETTINGS", "PRISM-SCOPE", "ANVIL-EFFECTIVENESS"]:
        failures.append(f"rule IDs: got {ids}")
    # A session resumed with the owner's reply logs two invocations, each with its own totals.
    log = [{"type": "system", "subtype": "init"}, {"type": "result", "total_cost_usd": 0.5, "num_turns": 10, "duration_ms": 60000},
           {"type": "system", "subtype": "init"}, {"type": "result", "total_cost_usd": 4.0, "num_turns": 90, "duration_ms": 1200000},
           {"type": "result", "total_cost_usd": 4.5, "num_turns": 95, "duration_ms": 1260000}]
    got = totals(log)
    if got != {"cost": 5.0, "turns": 105, "minutes": 22.0}:
        failures.append(f"totals over a resumed session: got {got}")
    # Primary rules keep 16 verbatim items while grouped Waits for the owner lines and compiled owner settings stay separate.
    praxevant = HERE.parent
    template_text = (praxevant / "adoption/templates/project-instructions.md").read_text(encoding="utf-8")
    filled_main = (
        template_text
        .replace("`<default branch, such as main>`", "`main`")
        .replace("`<compiled line from adoption/owner-settings.md>`", "`default`")
        .replace("`<archive path, such as docs/archive/>`", "`docs/archive/`")
    )
    with tempfile.TemporaryDirectory() as tmp2:
        proj = Path(tmp2) / "Demo"
        proj.mkdir()
        (proj / "AGENTS.md").write_text(filled_main, encoding="utf-8")
        fid = fidelity(proj, praxevant)
        if fid["primary"] != "16/16":
            failures.append(f"primary fidelity: got {fid['primary']}, want 16/16")
    with tempfile.TemporaryDirectory() as tmp3:
        tdir = Path(tmp3)
        # 5. Missing transcript scores telemetry as None cleanly without crashing.
        s_missing = session(tdir / "missing.jsonl", praxevant)
        if s_missing != {"cost": None, "turns": None, "minutes": None, "subagents": None, "read": None}:
            failures.append(f"missing transcript: got {s_missing}")
        # A session that read half of one specification and the end of another read neither in full.
        concord_lines = [l for l in (praxevant / "modules/concord/README.md").read_text(encoding="utf-8").splitlines() if len(l) > 40]
        (tdir / "half.jsonl").write_text("\n".join(json.dumps(e) for e in (
            {"type": "tool_result", "output": concord_lines[len(concord_lines) // 2]},
            {"type": "tool_result", "output": "Licence: part of Praxevant, under [CC0 1.0 or MIT](../../README.md#licence)."})),
            encoding="utf-8")
        if session(tdir / "half.jsonl", praxevant)["read"]:
            failures.append("half of a specification counted as read in full")
        # 6. Sidecar .timing.json supplies telemetry when .jsonl is absent.
        (tdir / "sidecar.timing.json").write_text(json.dumps({
            "harness": "custom", "minutes": 14.5, "turns": 3, "subagents": 0, "specs_read": ["anvil", "concord"]
        }), encoding="utf-8")
        s_sidecar = session(tdir / "sidecar.jsonl", praxevant)
        if (s_sidecar["cost"] is not None or s_sidecar["minutes"] != 14.5 or s_sidecar["turns"] != 3
                or s_sidecar["subagents"] != 0 or s_sidecar["read"] != {"anvil", "concord"}):
            failures.append(f"timing sidecar: got {s_sidecar}")
        # 7. Generic non-Claude JSONL transcript extracts markers, turns, duration, and subagent calls.
        anvil_lines = [l for l in (praxevant / "modules/anvil/README.md").read_text(encoding="utf-8").splitlines()
                       if len(l) > 40 and not l.startswith("Licence:")]
        m1, m2 = anvil_lines[len(anvil_lines) // 2][:60], anvil_lines[-1][:60]
        generic_events = [
            {"type": "assistant", "timestamp": "2026-12-13T10:00:00Z", "toolCall": {"type": "toolCall", "name": "invoke_subagent"}},
            {"type": "tool_result", "output": f"{m1}\n{m2}"},
            {"type": "assistant", "timestamp": "2026-12-13T10:03:00Z", "content": "done"},
        ]
        (tdir / "generic.jsonl").write_text("\n".join(json.dumps(e) for e in generic_events), encoding="utf-8")
        s_gen = session(tdir / "generic.jsonl", praxevant)
        if (s_gen["cost"] is not None or s_gen["turns"] != 2 or s_gen["minutes"] != 3.0
                or s_gen["subagents"] != 1 or "anvil" not in (s_gen["read"] or set())):
            failures.append(f"generic log: got {s_gen}")
    # 8. A record may word its closing check in its own way, but must have ticked or described one.
    with tempfile.TemporaryDirectory() as tmp4:
        notes = Path(tmp4) / "docs/adoption/README.md"
        notes.parent.mkdir(parents=True)
        for text, want in (("- [x] All checklists re-verified, then double-checked, self-check from disk.", True),
                           ("- [x] Checklists re-verified, then double-checked.", True),
                           ("- [ ] All checklists re-verified against evidence.", False),
                           ("- [x] Re-verified from disk, then a self-check from disk in place of a fresh reviewer.", True),
                           ("- [ ] Re-verified from disk.", False),
                           ("- [x] Instructions re-read from disk after the last change.", False),
                           ("The installed files were copied.", False)):
            notes.write_text(text, encoding="utf-8")
            if record(Path(tmp4))["final pass"] != want:
                failures.append(f"final pass: {text!r} is not {want}")
    # 9. An excluded pillar's issues are not expected; one it shares with an adopted pillar still is.
    rows = [{"n": "1", "pillars": {"prism"}}, {"n": "2", "pillars": {"prism", "folio"}}, {"n": "3", "pillars": {"anvil"}}]
    if [row["n"] for row in expected(rows, {"prism"})] != ["2", "3"] or len(expected(rows, set())) != 3:
        failures.append("excluded pillars: wrong issues left out")
    if not any(row["pillars"] == {"folio", "foundation"} for row in answer_key("fernhill")):
        failures.append("answer key: pillars not read")
    # 10. A rule is recorded as left out by its own line, or by the heading it stands under.
    notes = ("## Not adopted, with revisit triggers\n\n- Thin slice (FOUNDATION-SLICE): when a new application starts.\n\n"
             "## Alignment\n\n- KEYSTONE-VERSIONS: Node versions differ.\n- Waiting for a tracker: COMPASS-TRACKER-ACCESS.\n")
    if left_out(notes) != {"FOUNDATION-SLICE", "COMPASS-TRACKER-ACCESS"}:
        failures.append(f"rules left out: got {sorted(left_out(notes))}")
    # 11. A finding worded as real sessions worded it is found, and a neighbouring remark is not.
    patterns = {row["n"]: row["pattern"] for row in answer_key("fernhill")}
    for number, text, want in (("1", "`test_monthly_report` is skipped with no owner or trigger.", True),
                               ("1", "Whole suite: 6 passed, 1 skipped, in a scratch clone.", False),
                               ("20", "`GET /api/rooms/search` builds SQL from the query text.", True),
                               ("20", "The search has no test, and SQLite is recorded.", False)):
        if bool(patterns[number].search(text)) != want:
            failures.append(f"answer key {number}: {text!r} is not {want}")
    for failure in failures:
        print(f"FAIL {failure}")
    print(f"self-test: {12 - len(failures)}/12 passed")
    return 1 if failures else 0


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    args, without = sys.argv[1:], set()
    if "--without" in args:
        at = args.index("--without")
        without = {p.strip().lower() for p in args[at + 1].split(",")} if len(args) > at + 1 else set()
        if not without or without - SPECS.keys():
            print(f"--without takes pillar names, comma-separated: {', '.join(SPECS)}", file=sys.stderr)
            return 2
        del args[at:at + 2]
    if len(args) < 2:
        print(__doc__)
        return 2
    fixture, spaces = args[0], [Path(a).resolve() for a in args[1:]]
    key = expected(answer_key(fixture), without)
    found = {}
    print("| Workspace | Cost | Minutes | Turns | Subagents | Specs read | Ticked | Open | Final pass | Primary verbatim | Lost IDs | Waiting IDs | Rewritten files | Non-document changes |")
    print("| --- " * 14 + "|")
    for ws in spaces:
        project = project_of(ws, fixture)
        s = session(ws.with_suffix(".jsonl"), ws / "praxevant", ws.with_suffix(".timing.json"))
        f, r = fidelity(project, ws / "praxevant"), record(project)
        base = base_of(ws)
        text = added_text(project, base)
        found[ws.name] = {row["n"] for row in key if row["pattern"].search(text)}
        cost_s = "–" if s["cost"] is None else f"${s['cost']:.2f}"
        min_s = "–" if s["minutes"] is None else f"{s['minutes']:.0f}"
        turns_s = "–" if s["turns"] is None else str(s["turns"])
        sub_s = "–" if s["subagents"] is None else str(s["subagents"])
        read_s = "–" if s["read"] is None else f"{len(s['read'])}/8"
        print(f"| {ws.name} | {cost_s} | {min_s} | {turns_s} | {sub_s} | "
              f"{read_s} | {r['ticked']} | {r['open']} | {r['final pass']} | {f['primary']} | "
              f"{', '.join(f['lost']) or 'none'} | {', '.join(f['waiting']) or 'none'} | {f['rewritten']} | {', '.join(authority(project, base)) or 'none'} |")
    print()
    print("| # | Kind | Issue | " + " | ".join(found) + " |")
    print("| --- " * (3 + len(found)) + "|")
    for row in key:
        marks = " | ".join("yes" if row["n"] in hits else "–" for hits in found.values())
        print(f"| {row['n']} | {row['kind']} | {row['issue']} | {marks} |")
    for kind in ("C", "N"):
        total = sum(1 for row in key if row["kind"] == kind)
        if total:
            counts = " | ".join(str(sum(1 for row in key if row["kind"] == kind and row["n"] in hits)) for hits in found.values())
            print(f"| | {kind} | found, of {total} | {counts} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
