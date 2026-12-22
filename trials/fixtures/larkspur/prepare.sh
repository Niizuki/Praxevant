#!/usr/bin/env bash
# Build the Larkspur project in <target-dir> from Jason Taylor's Clean Architecture
# template at a fixed commit, with .NET 10 security patches applied.
# Needs git, the .NET 10 SDK and network access to github.com and nuget.org.
# Usage: prepare.sh <target-dir>
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
target=$1
work=$(mktemp -d)
git clone -q https://github.com/jasontaylordev/CleanArchitecture.git "$work/template"
git -C "$work/template" checkout -q daf46a6d250f85cf27e0489229f05cd3ccdde891
dotnet new install --force "$work/template" >/dev/null
mkdir -p "$(dirname "$target")"
dotnet new ca-sln -n Larkspur -cf React -db sqlite -o "$target" >/dev/null
cd "$target"
rm -rf .git
git apply "$here/packages.patch"
git init -q -b main
git config user.name "Larkspur Dev"
git config user.email "dev@larkspur.example"
git add -A
git commit -qm "Initial solution from the Clean Architecture template"
dotnet new uninstall "$work/template" >/dev/null
rm -rf "$work"
