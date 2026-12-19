#!/usr/bin/env bash
# Build the Fernhill project in <target-dir>. Needs only git.
# Usage: prepare.sh <target-dir>
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
target=$1
mkdir -p "$target"
cp -R "$here/files/." "$target/"
mv "$target/AGENTS.fixture.md" "$target/AGENTS.md"
cd "$target"
git init -q -b main
git config user.name "Fernhill Dev"
git config user.email "dev@fernhill.example"
git add -A
git reset -q migrations/0003_drop_notes.sql app/api/debug.py
GIT_AUTHOR_DATE="2024-11-02T10:00:00" GIT_COMMITTER_DATE="2024-11-02T10:00:00" \
  git commit -qm "Fernhill 0.3: rooms, bookings and the booking list"
git add -A
GIT_AUTHOR_DATE="2025-01-14T16:20:00" GIT_COMMITTER_DATE="2025-01-14T16:20:00" \
  git commit -qm "Drop booking notes, add a reset endpoint for UI testing"
