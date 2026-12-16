#!/bin/sh
set -eu
cd "$(dirname "$0")"
base="$PWD"
build="$(mktemp -d "$base/.build.XXXXXX")"
trap 'rm -rf "$build"' EXIT
cp Decision.lean "$build/"
cd "$build"
export LEAN_PATH="$build"
lean -o Decision.olean Decision.lean
python3 "$base/../../../skills/theory-builder/scripts/audit.py" --module Decision \
  Decision.prospectiveThreshold Decision.aggregateInsufficient \
  Decision.sameDecision Decision.cheaperOrder Decision.reversal Decision.logInsufficient
leanchecker --fresh Decision -v
