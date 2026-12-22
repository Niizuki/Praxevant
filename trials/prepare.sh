#!/usr/bin/env bash
# Prepare an isolated workspace for an adoption trial without invoking any agent.
# See trials/README.md.
#
# Usage:
#   [FANOUT=none|one|some|unlimited] [TRIAL_ROOT=/var/tmp/praxevant-trials] [OWNER_REPLY=...] \
#     trials/prepare.sh <fixture> <label> [prompt]
main() {
set -euo pipefail
if [ "$#" -lt 2 ]; then
  echo "Usage: [FANOUT=none|one|some|unlimited] [TRIAL_ROOT=...] trials/prepare.sh <fixture> <label> [prompt]" >&2
  exit 2
fi
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/.." && pwd)
fixture=$1
label=$2
prompt=${3:-"Adopt Praxevant in this project. I've cloned it to ../praxevant."}
reply=${OWNER_REPLY:-"Use the default for each of these, and carry on with the adoption."}
root=${TRIAL_ROOT:-/var/tmp/praxevant-trials}
ws=$root/$label
project=${fixture^}

if [ ! -x "$here/fixtures/$fixture/prepare.sh" ]; then
  echo "Unknown fixture '$fixture' (missing executable $here/fixtures/$fixture/prepare.sh)" >&2
  exit 1
fi

fanout=${FANOUT:-none}
case $fanout in
  none) rung="Fan-out for this session: none. Do all the work yourself, without subagents." ;;
  one) rung="Fan-out for this session: one at a time. Run at most one subagent at once." ;;
  some) rung="Fan-out for this session: some. Run at most three subagents at once." ;;
  unlimited) rung="Fan-out for this session: not intentionally limited. State an expensive run's cost first." ;;
  *) echo "FANOUT must be none, one, some or unlimited" >&2; exit 1 ;;
esac

if [ -e "$ws" ]; then
  echo "$ws already exists: choose another label" >&2
  exit 1
fi

# An owner's own defaults would answer the questions a trial measures (adoption/owner-settings.md).
if [ -e "$HOME/.praxevant/defaults.md" ]; then
  echo "$HOME/.praxevant/defaults.md holds an owner's own defaults, which every session would install." >&2
  echo "Run the trial with HOME set to a folder without it." >&2
  exit 1
fi

mkdir -p "$ws/tmp"
"$here/fixtures/$fixture/prepare.sh" "$ws/$project"
# score.py compares the session's work with this commit, committed or not.
git -C "$ws/$project" rev-parse HEAD > "$root/$label.base"

# The adopting agent must never see an answer key, so it gets a snapshot of
# HEAD without the trials folder and without the history that holds it.
rev=$(git -C "$repo" rev-parse --short HEAD)
mkdir "$ws/praxevant"
git -C "$repo" archive HEAD | tar -x -C "$ws/praxevant"
rm -rf "$ws/praxevant/trials"
git -C "$ws/praxevant" init -q -b main
git -C "$ws/praxevant" add -A
git -C "$ws/praxevant" -c user.name=trial -c user.email=trial@example.invalid \
  commit -qm "Praxevant at $rev"

printf '%s\n' "$fanout" > "$root/$label.fanout"
printf '%s\n' "$prompt" > "$root/$label.prompt"

PREP_FIXTURE=$fixture \
PREP_LABEL=$label \
PREP_PROJECT_DIR="$ws/$project" \
PREP_PRAXEVANT_DIR="$ws/praxevant" \
PREP_REV=$rev \
PREP_FANOUT=$fanout \
PREP_RUNG=$rung \
PREP_PROMPT=$prompt \
PREP_REPLY=$reply \
python3 - "$root/$label.meta.json" <<'PY'
import json
import os
import sys
from datetime import datetime, timezone

meta = {
    "fixture": os.environ["PREP_FIXTURE"],
    "label": os.environ["PREP_LABEL"],
    "project_dir": os.environ["PREP_PROJECT_DIR"],
    "praxevant_dir": os.environ["PREP_PRAXEVANT_DIR"],
    "praxevant_rev": os.environ["PREP_REV"],
    "fanout": os.environ["PREP_FANOUT"],
    "fanout_instruction": os.environ["PREP_RUNG"],
    "prompt": os.environ["PREP_PROMPT"],
    "owner_reply": os.environ["PREP_REPLY"],
    "prepared_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}
with open(sys.argv[1], "w", encoding="utf-8") as fh:
    json.dump(meta, fh, indent=2)
    fh.write("\n")
PY

echo "Prepared $label ($fixture, fanout=$fanout, rev=$rev):"
echo "  project:   $ws/$project"
echo "  praxevant: $ws/praxevant"
echo "  meta:      $root/$label.meta.json"
echo "  score:     python3 -I trials/score.py $fixture $ws"
}

main "$@"
