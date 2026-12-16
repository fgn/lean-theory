"""Reissue the two archived packets and run the included trusted clients in scratch."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from evals import harness  # noqa: E402

STUDY = ROOT / "experiments" / "intervals"


def compare(left, right):
    if left.read_bytes() != right.read_bytes():
        raise ValueError(f"{left} does not match {right}")


def replay(work):
    author = STUDY / "author"
    harness.author("intervals", work / "assignment")
    for filename in ["Problem.md", "Return.md"]:
        compare(work / "assignment" / filename, author / filename)
    frozen = work / "frozen"
    harness.freeze("intervals", author / "public", author / "Notes.md", frozen)
    compare(frozen / "freeze.json", STUDY / "freeze.json")
    for stage in ("use", "extension"):
        original = STUDY / stage
        receipt = json.loads((original / "receipt.json").read_text())
        folder = work / stage
        harness.packet(frozen, stage, receipt["seed"], receipt["samples"], folder)
        compare(folder / "receipt.json", original / "receipt.json")
        shutil.copyfile(original / "client.py", folder / "client.py")
        subprocess.run([sys.executable, "-B", "client.py"], cwd=folder, check=True)
        compare(folder / "answers.jsonl", original / "answers.jsonl")
        grade = harness.grade(frozen, folder, folder / "answers.jsonl")
        if not grade["all_passed"] or grade != json.loads(
            (original / "grade.json").read_text()
        ):
            raise ValueError(f"grade mismatch for {stage}")
        print(
            f"{stage} reproduced {grade['passed']}/{grade['total']} with matching bytes",
            flush=True,
        )


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as work:
        replay(Path(work))
