#!/bin/sh
set -eu
cd "$(dirname "$0")"
audit="$PWD/../../../skills/theory-builder/scripts/audit.py"
python3 replay.py
work=$(mktemp -d "$PWD/check.XXXXXX")
cp Choices.lean "$work/"
(
    cd "$work"
    export LEAN_PATH="$PWD"
    lean -o Choices.olean Choices.lean
    python3 "$audit" --module Choices Choices.common_action
    python3 "$audit" --no-axioms --module Choices Choices.menu_fixed Choices.partial_nontransitive \
        Choices.pairwise Choices.no_constant_pick Choices.first_split Choices.second_split Choices.no_coarsest
    leanchecker --fresh Choices -v
    printf '%s\n' "Fresh kernel replay passed."
)
unlink "$work/Choices.olean"
unlink "$work/Choices.lean"
rmdir "$work"
