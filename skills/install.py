"""Install the four skill directories together, without overwriting existing skills."""

import argparse
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ("theory-questions", "theory-birds", "theory-frogs", "theory-builder")


def install(dest, link=False):
    plan = []
    for name in NAMES:
        src = HERE / name
        dst = dest / name
        if not (src / "SKILL.md").is_file():
            raise ValueError(f"missing skill: {src}")
        if link and dst.is_symlink() and dst.resolve() == src.resolve():
            continue
        if dst.exists() or dst.is_symlink():
            raise ValueError(
                f"will not replace {dst}. Use another --dest or move your existing copy first."
            )
        if dst.resolve().is_relative_to(src.resolve()):
            raise ValueError("destination inside source")
        plan.append((src, dst))
    dest.mkdir(parents=True, exist_ok=True)
    for src, dst in plan:
        if link:
            dst.symlink_to(src, target_is_directory=True)
        else:
            shutil.copytree(
                src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
            )
        print(dst)
    print("All four skills available in", dest)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    home = (
        Path(os.environ["CODEX_HOME"])
        if os.environ.get("CODEX_HOME")
        else Path.home() / ".codex"
    )
    p.add_argument("--dest", type=Path, default=home / "skills")
    p.add_argument(
        "--link", action="store_true", help="link to this checkout instead of copying"
    )
    a = p.parse_args()
    try:
        install(a.dest.expanduser(), a.link)
    except (OSError, ValueError) as e:
        p.error(str(e))
