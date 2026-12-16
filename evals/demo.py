"""Replay a trusted, deliberately imperfect client with the actual CLI."""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

from .harness import DEFAULT_SAMPLES, DEFAULT_SEED

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "experiments" / "demo"


def command(*args, expected=0):
    p = subprocess.run(
        [sys.executable, "-m", "evals", *args],
        cwd=ROOT,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
    )
    if p.returncode != expected:
        raise RuntimeError(f"unexpected CLI status {p.returncode} for {args}")
    return p.stdout


def run(root):
    root = root.resolve()
    root.mkdir(parents=True, exist_ok=False)
    command("author", "release", "--out", root / "author")
    archive = root / "frozen"
    command(
        "freeze",
        "release",
        "--public",
        DEMO / "public",
        "--notes",
        DEMO / "notes.md",
        "--out",
        archive,
    )
    results = {}
    for phase in ("use", "extension"):
        client = root / phase
        command(
            "packet",
            "--frozen",
            archive,
            "--phase",
            phase,
            "--seed",
            str(DEFAULT_SEED),
            "--samples",
            str(DEFAULT_SAMPLES),
            "--out",
            client,
        )
        shutil.copyfile(DEMO / "client.py", client / "client.py")
        subprocess.run([sys.executable, "-B", "client.py"], cwd=client, check=True)
        report = command(
            "grade",
            "--frozen",
            archive,
            "--packet",
            client,
            "--answers",
            client / "answers.jsonl",
            expected=int(phase == "extension"),
        )
        (root / f"{phase}.json").write_text(report)
        results[phase] = json.loads(report)
    return results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True)
    results = run(p.parse_args().out)
    for name, r in results.items():
        print(f"{name}: {r['passed']}/{r['total']} correct")
    print(
        "Expected failure confirmed. A crash and a running worker have identical codes."
    )


if __name__ == "__main__":
    main()
