#!/bin/sh
set -eu
cd "$(dirname "$0")"

# Prefer the pinned Elan toolchain if available. A matching lean on PATH works too.
toolchain="${ELAN_HOME:-$HOME/.elan}/toolchains/leanprover--lean4---v4.36.0/bin"
if [ -x "$toolchain/lean" ]; then PATH="$toolchain:$PATH"; fi
version=$(lean --version)
printf '%s\n' "$version"
case "$version" in
  'Lean (version 4.36.0,'*) ;;
  *) echo "Use Lean 4.36.0 to reproduce this check." >&2; exit 1 ;;
esac

# Check each theorem in the same translation unit, including private helpers.
audits=$(awk '/^(@\[simp\] |private )?theorem / {
  for (i=1; i<NF; ++i) if ($i == "theorem") print "#print axioms", $(i+1)
}' Online.lean)
test -n "$audits"
if ! output=$({
  cat Online.lean
  printf '\nnamespace Online\n%s\nend Online\n' "$audits"
} | lean -DwarningAsError=true --stdin); then
  printf '%s\n' "$output" >&2
  exit 1
fi
printf '%s\n' "$output"
expected=$(printf '%s\n' "$audits" | wc -l)
printf '%s\n' "$output" | awk -v expected="$expected" '
  /does not depend on any axioms$/ { next }
  /depends on axioms: \[/ {
    sub(/^.*depends on axioms: \[/, "")
    sub(/\]$/, "")
    count = split($0, deps, ", ")
    for (i=1; i<=count; ++i)
      if (deps[i] !~ /^(propext|Classical\.choice|Quot\.sound)$/) exit 1
    next
  }
  { exit 1 }
  END { if (NR != expected) exit 1 }
'
printf '%s verified theorems with only standard Lean axioms.\n' "$expected"
