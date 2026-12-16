#!/usr/bin/env python3
"""Check explicitly named Lean declarations in an already rebuilt, trusted project."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

STANDARD = {"propext", "Classical.choice", "Quot.sound"}
NAME = re.compile(r"[A-Za-z_]\w*'*(?:\.[A-Za-z_]\w*'*)*")
REPORT = re.compile(
    r"^'([^'\n]+(?:'+[^'\n]*)*)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])$",
    re.MULTILINE,
)


def inspect(report, names, allowed):
    seen = set()
    for match in REPORT.finditer(report):
        name, axioms = match.groups()
        if name in seen:
            raise ValueError(f"duplicate report for {name}")
        seen.add(name)
        used = {s.strip() for s in (axioms or "").split(",") if s.strip()}
        if used - allowed:
            raise ValueError(f"{name} uses prohibited axioms: {sorted(used - allowed)}")
    if seen != set(names):
        raise ValueError(f"mismatched reports: {sorted(set(names) ^ seen)}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--module", required=True, action="append")
    p.add_argument("--lake", action="store_true", help="use lake env lean")
    p.add_argument("--no-axioms", action="store_true")
    p.add_argument(
        "--file", type=Path, help="fully qualified declaration names, one per line"
    )
    p.add_argument("names", nargs="*")
    a = p.parse_args()
    names = list(a.names)
    if a.file:
        names += [s.strip() for s in a.file.read_text().splitlines() if s.strip()]
    if (
        not names
        or len(set(names)) != len(names)
        or not all(NAME.fullmatch(n) for n in names + a.module)
    ):
        p.error("require simple qualified names and a nonempty, unique list of claims")
    source = "".join(f"import {m}\n" for m in a.module)
    source += "".join(f"#check @{n}\n#print axioms {n}\n" for n in names)
    cmd = ["lake", "env", "lean"] if a.lake else ["lean"]
    try:
        version = subprocess.check_output(cmd + ["--version"], text=True)
        print(version, end="")
        proc = subprocess.run(
            cmd + ["--stdin"],
            check=False,
            text=True,
            input=source,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        print(proc.stdout, end="")
        if proc.returncode or re.search(r"\b(?:warning|error):", proc.stdout):
            raise ValueError(f"Lean reported diagnostics or failed ({proc.returncode})")
        inspect(proc.stdout, names, set() if a.no_axioms else STANDARD)
    except (ValueError, OSError, subprocess.SubprocessError) as e:
        print(f"audit failed: {e}", file=sys.stderr)
        return 1
    print(f"Checked axiom reports for {len(names)} declarations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
