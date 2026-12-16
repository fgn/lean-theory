#!/bin/sh
set -eu
cd "$(dirname "$0")"
audit=$(pwd)/../../../skills/theory-builder/scripts/audit.py
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
export LEAN_PATH="$build"
for module in Cursor ProbeCost Streams Rolling Interleaving Raw; do
  lean -DwarningAsError=true -o "$build/$module.olean" "proof/$module.lean"
  echo "import $module" >> "$build/Study.lean"
done
cd "$build"
lean -DwarningAsError=true -o Study.olean Study.lean
python3 "$audit" --module Study JaroCursor.reference_exact_cursor JaroCursor.cursorPick_spec \
  JaroProbeCost.symbol_load_bound JaroProbeCost.alphabet_load_bound JaroStreams.streams_exact \
  JaroBand.rolling_exact JaroBand.four_rows JaroInterleaving.raw_greedy_eq_cursors \
  JaroRaw.decisions JaroRaw.counts_exact
leanchecker --fresh Study -v
