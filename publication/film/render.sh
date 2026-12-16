#!/usr/bin/env bash
# Run from any directory. The working copy of the renderer and all caches live under .work.
set -euo pipefail
cd "$(dirname "$0")/../.."
work="$PWD/.work/publish"
engine="${MOJO_MANIM_HOME:-$PWD/../mojo-manim}"
export CONDA_PREFIX="${MOJO_ENV:-$(realpath "$engine/.pixi/envs/default")}"
export MODULAR_HOME="$CONDA_PREFIX/share/max" PATH="$CONDA_PREFIX/bin:$PATH"
export PYTHONPATH="$work/mojo:$PWD/publication/film" PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export MOJO_MANIM_SERVER=off
if [[ -f "$PWD/publication/inputs/fonts/fonts.conf" ]]; then
    export FONTCONFIG_FILE="$PWD/publication/inputs/fonts/fonts.conf"
fi
if [ ! -e "$work/mojo/mojo_manim" ]; then
    mkdir -p "$work/mojo"
    cp -a "$engine/mojo_manim" "$work/mojo/"
fi
mode="${1:-preview}"
if [ "$#" -gt 0 ]; then shift; fi
case "$mode" in
    preview) options=(--preset fast --fps 30 --resolution 1280,720) ;;
    master) options=(--preset exact --fps 60 --resolution 2560,1440) ;;
    *) echo "Use preview or master followed by scene numbers (default all)" >&2; exit 2 ;;
esac
scenes=()
for index in "$@"; do
    if [ "$index" = Cover ]; then scenes+=(--scene Cover); else
        scenes+=(--scene "$(printf 'Chapter%02d' "$((10#$index))")")
    fi
done
runner=()
if [[ -x "$engine/bench/benchlock" && -d /run/systemd/system && "${USE_BENCHLOCK:-1}" = 1 ]]; then
    runner=("$engine/bench/benchlock" -s -m 16G)
fi
"${runner[@]}" python -B -m mojo_manim render publication/film/scenes.py "${scenes[@]}" "${options[@]}" \
    --workers "${WORKERS:-2}" --media-dir "$work/$mode" -c progress_bar=none
