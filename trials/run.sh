#!/usr/bin/env bash
# Run one isolated adoption session for a trial using a pluggable harness.
# See trials/README.md.
#
# WARNING: with the claude harness the agent runs with every permission prompt off
# (--permission-mode bypassPermissions): it can run any command and change any file your
# account can, with nobody asked. The workspace folder does not confine it. Run trials only
# in a throwaway or isolated environment, such as a container or virtual machine, that holds
# no credentials or files you need. The other harnesses follow their own settings.
#
# Usage:
#   [HARNESS=auto|claude|codex|gemini|custom] [FANOUT=none|one|some|unlimited] [RUNNER_CMD=...] \
#     trials/run.sh <fixture> <label> [model] [prompt]
#
# Prepares $TRIAL_ROOT/<label>/ (default /var/tmp/praxevant-trials) via trials/prepare.sh,
# enforces harness-specific personal instruction isolation before starting, runs the chosen
# harness inside $TRIAL_ROOT/<label>/<Fixture>, resumes untouched-project pauses with
# OWNER_REPLY at most twice, and writes .jsonl, .harness, .fanout, and .timing.json.
# The body is one function, so editing this file cannot break a running session.
main() {
set -euo pipefail
if [ "$#" -lt 2 ]; then
  echo "Usage: [HARNESS=auto|claude|codex|gemini|custom] [FANOUT=...] trials/run.sh <fixture> <label> [model] [prompt]" >&2
  exit 2
fi
here=$(cd "$(dirname "$0")" && pwd)
fixture=$1
label=$2
model=${3:-}
prompt=${4:-"Adopt Praxevant in this project. I've cloned it to ../praxevant."}
reply=${OWNER_REPLY:-"Use the default for each of these, and carry on with the adoption."}
root=${TRIAL_ROOT:-/var/tmp/praxevant-trials}
ws=$root/$label
project=${fixture^}
fanout=${FANOUT:-none}

harness=${HARNESS:-auto}
if [ "$harness" = "auto" ]; then
  if [ -n "${RUNNER_CMD:-}" ]; then
    harness=custom
  elif [ -n "${CLAUDE_BIN:-}" ]; then
    harness=claude
  elif command -v claude >/dev/null 2>&1; then
    harness=claude
  elif command -v codex >/dev/null 2>&1; then
    harness=codex
  elif command -v gemini >/dev/null 2>&1; then
    harness=gemini
  else
    echo "No supported CLI harness found on PATH (claude, codex, gemini)." >&2
    echo "Pass HARNESS=custom RUNNER_CMD=..., set CLAUDE_BIN, or use trials/prepare.sh for interactive/subagent harnesses." >&2
    exit 1
  fi
fi

# Pre-flight personal-instruction isolation guards before creating workspace.
case $harness in
  claude)
    config=${CLAUDE_CONFIG_DIR:-$HOME/.claude}
    if [ -f "$config/CLAUDE.md" ]; then
      echo "$config/CLAUDE.md holds personal instructions that every session would load as the owner's." >&2
      echo "Set CLAUDE_CONFIG_DIR to a folder used only for trials, and sign in there once." >&2
      exit 1
    fi
    ;;
  codex)
    config=${CODEX_HOME:-$HOME/.codex}
    if [ -f "$config/AGENTS.md" ]; then
      echo "$config/AGENTS.md holds personal instructions that every session would load as the owner's." >&2
      echo "Set CODEX_HOME to a folder used only for trials." >&2
      exit 1
    fi
    ;;
  gemini)
    config=${GEMINI_CONFIG_DIR:-$HOME/.gemini}
    if [ -f "$config/GEMINI.md" ]; then
      echo "$config/GEMINI.md holds personal instructions that every session would load as the owner's." >&2
      echo "Set GEMINI_CONFIG_DIR to a folder used only for trials." >&2
      exit 1
    fi
    ;;
  custom)
    if [ -z "${RUNNER_CMD:-}" ]; then
      echo "HARNESS=custom requires RUNNER_CMD to be set." >&2
      exit 1
    fi
    ;;
  *)
    echo "HARNESS must be auto, claude, codex, gemini or custom (got '$harness')" >&2
    exit 1
    ;;
esac

if [ "$harness" = claude ]; then
  echo "warning: this session runs with all permission prompts off and can change anything your account can;" \
    "use a throwaway or isolated environment (see trials/README.md)" >&2
fi

FANOUT=$fanout TRIAL_ROOT=$root OWNER_REPLY=$reply \
  "$here/prepare.sh" "$fixture" "$label" "$prompt" >/dev/null
printf '%s\n' "$harness" > "$root/$label.harness"

rung=$(case $fanout in
  none) echo "Fan-out for this session: none. Do all the work yourself, without subagents." ;;
  one) echo "Fan-out for this session: one at a time. Run at most one subagent at once." ;;
  some) echo "Fan-out for this session: some. Run at most three subagents at once." ;;
  unlimited) echo "Fan-out for this session: not intentionally limited. State an expensive run's cost first." ;;
esac)

session() {
  cd "$ws/$project"
  case $harness in
    claude)
      local cmd=("${CLAUDE_BIN:-claude}" -p "$prompt" --output-format stream-json --verbose
        --permission-mode bypassPermissions --strict-mcp-config --mcp-config '{"mcpServers":{}}'
        --max-turns 600 --append-system-prompt "$rung")
      [ -n "$model" ] && cmd+=(--model "$model")
      [ -n "${resume:-}" ] && cmd+=(--resume "$resume")
      [ "$fanout" = "none" ] && cmd+=(--disallowedTools Agent Task)
      env -u CLAUDE_CODE_MESSAGING_SOCKET -u CLAUDE_CODE_CHILD_NOTES_DIR -u CLAUDE_CODE_DIAGNOSTICS_FILE \
        TMPDIR=/tmp "${cmd[@]}"
      ;;
    codex)
      local full_prompt="$prompt"$'\n\n'"$rung"
      local cmd=()
      if [ -n "${resume:-}" ]; then
        cmd=("${CODEX_BIN:-codex}" exec resume "$resume" "$full_prompt" --json)
      else
        cmd=("${CODEX_BIN:-codex}" exec --json "$full_prompt")
      fi
      [ -n "$model" ] && cmd+=(-m "$model")
      TMPDIR=/tmp "${cmd[@]}"
      ;;
    gemini)
      local full_prompt="$prompt"$'\n\n'"$rung"
      local cmd=("${GEMINI_BIN:-gemini}" -p "$full_prompt" --output-format stream-json)
      [ -n "$model" ] && cmd+=(-m "$model")
      [ -n "${resume:-}" ] && cmd+=(--resume "$resume")
      TMPDIR=/tmp "${cmd[@]}"
      ;;
    custom)
      TRIAL_WS=$ws \
      TRIAL_PROJECT=$ws/$project \
      TRIAL_PRAXEVANT=$ws/praxevant \
      TRIAL_PROMPT=$prompt \
      TRIAL_FANOUT=$fanout \
      TRIAL_FANOUT_INSTRUCTION=$rung \
      TRIAL_MODEL=$model \
      TRIAL_TURN=$turn_no \
      TRIAL_LOG=$root/$label.jsonl \
      TRIAL_META=$root/$label.meta.json \
      TRIAL_RESUME=${resume:-} \
      TMPDIR=/tmp bash -c "$RUNNER_CMD"
      ;;
  esac
}
export -f session
export root label ws project prompt model fanout rung harness resume= turn_no=1 \
  CLAUDE_BIN="${CLAUDE_BIN:-}" CODEX_BIN="${CODEX_BIN:-}" GEMINI_BIN="${GEMINI_BIN:-}" RUNNER_CMD="${RUNNER_CMD:-}"

private=
if [ "$(id -u)" = 0 ] && command -v unshare >/dev/null; then
  private=yes
else
  echo "warning: no private /tmp; run parallel sessions one at a time" >&2
fi

turn() {
  if [ -n "$private" ]; then
    unshare -m --propagation private bash -c 'mount --bind "$ws/tmp" /tmp && session' \
      >> "$root/$label.jsonl" 2>> "$root/$label.err" || true
  else
    session >> "$root/$label.jsonl" 2>> "$root/$label.err" || true
  fi
}

extract_session_id() {
  python3 - "$1" <<'PY'
import json
import sys

sid = ""
try:
    with open(sys.argv[1], encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                obj = json.loads(line)
            except ValueError:
                continue
            if isinstance(obj, dict):
                sid = obj.get("session_id") or obj.get("thread_id") or sid
except OSError:
    pass
print(sid)
PY
}

start_ts=$(python3 -c "import time; print(time.time())")
invocations=1
turn

for turn_no in 2 3; do
  # An adoption that went on has changed the project by the time it ends.
  if [ -n "$(git -C "$ws/$project" status --porcelain)" ] ||
     [ "$(git -C "$ws/$project" rev-parse HEAD)" != "$(cat "$root/$label.base")" ]; then
    break
  fi
  resume=$(extract_session_id "$root/$label.jsonl")
  if [ "$harness" != "custom" ] && [ -z "$resume" ]; then
    break
  fi
  echo "$label ($harness): the project is untouched, so resuming with the owner's reply" >&2
  prompt=$reply
  export prompt resume turn_no
  invocations=$((invocations + 1))
  turn
done

end_ts=$(python3 -c "import time; print(time.time())")
python3 - "$root/$label.timing.json" "$harness" "$start_ts" "$end_ts" "$invocations" <<'PY'
import json
import sys

path, harness, start_s, end_s, inv_s = sys.argv[1:]
minutes = round(max(0.0, (float(end_s) - float(start_s)) / 60.0), 2)
with open(path, "w", encoding="utf-8") as fh:
    json.dump({"harness": harness, "minutes": minutes, "invocations": int(inv_s)}, fh, indent=2)
    fh.write("\n")
PY

echo "$label finished ($harness); score it with: python3 -I trials/score.py $fixture $ws"
}

main "$@"
