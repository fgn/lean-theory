"""Verify retained evidence and exercise the real continuation protocol offline."""

import hashlib
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from evals.calibrate import run as calibrate  # noqa: E402
from evals.review import review  # noqa: E402

STUDY = ROOT / "experiments/portfolio"
NOTEBOOK = ROOT / "skills/theory-builder/scripts/study.py"
EVIDENCE = ROOT / "evidence"


def require(result, why):
    if not result:
        raise ValueError(why)


def command(*args):
    return subprocess.check_output([sys.executable, "-B", *args], cwd=ROOT, text=True)


def compare_cases():
    for name in ("calibration", "calibration-extra"):
        recorded = json.loads((EVIDENCE / f"{name}.json").read_text())
        result = calibrate(recorded["seed"], recorded["samples"])
        require(result == recorded and result["passed"], f"{name} mismatch")
        print(
            f"{name} matched {result['total']} rows across {len(result['results'])} phases"
        )
    result = calibrate(817, 0)
    require(result["passed"] and result["total"] == 786, "fixed cases")
    print("Fixed controls also catch every calibration mutant")
    data = review(ROOT / "experiments/intervals/review.json")
    require(
        data == json.loads((EVIDENCE / "intervals.json").read_text()),
        "interval review drift",
    )
    print("Interval review and all linked artifacts matched")


def portfolio():
    for manifest in ("precommit.sha256", "reserve.sha256"):
        for line in (STUDY / manifest).read_text().splitlines():
            expected, path = line.split(maxsplit=1)
            require(
                hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected, path
            )
    with tempfile.TemporaryDirectory() as work:
        with zipfile.ZipFile(STUDY / "study.zip") as archive:
            require(archive.testzip() is None, "corrupt notebook")
            archive.extractall(work)
        book = Path(work) / "study"
        status = json.loads(command(NOTEBOOK, "status", book))
        require(
            status == json.loads((STUDY / "status.json").read_text()), "status drift"
        )
        command(NOTEBOOK, "extend", book, "1")
        command(
            NOTEBOOK,
            "reserve",
            book,
            "--stage",
            "use",
            "--file",
            STUDY / "exercises/reserve.md",
        )
        for idx, selected in enumerate(status["incumbents"], 1):
            dest = Path(work) / f"client-{idx}"
            command(
                NOTEBOOK,
                "packet",
                book,
                "--entry",
                f"incumbent:{idx}",
                "--stage",
                "use",
                "--out",
                dest,
            )
            originals = {
                p.read_bytes() for p in (book / selected).rglob("*") if p.is_file()
            }
            issued = {p.read_bytes() for p in dest.rglob("*") if p.is_file()}
            require(bool(originals) and originals <= issued, "missing incumbent files")
        print(
            "Recovered the archived notebook and exported both incumbents in a scratch generation"
        )


def links():
    roots = ("skills", "research", "experiments", "evidence", "evals", "testbed")
    paths = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "REPORT.md"]
    for folder in roots:
        paths.extend((ROOT / folder).rglob("*.md"))
    count = 0
    for path in paths:
        for target in re.findall(r"\]\(([^ )]+)\)", path.read_text()):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            linked = (path.parent / target.split("#", 1)[0]).resolve()
            require(
                linked.is_relative_to(ROOT) and linked.exists(),
                f"broken local link from {path}: {target}",
            )
            count += 1
    print(f"Checked {count} local Markdown links for existing destinations")


def main():
    if not __debug__:
        raise RuntimeError(
            "run the included trusted checks without Python optimization"
        )
    links()
    compare_cases()
    portfolio()
    for trial, stored in [
        ("questions/check.py", "questions/counts.txt"),
        ("self/evaluation/semantic.py", "self/evaluation/Agreement.txt"),
    ]:
        out = command(ROOT / "experiments" / trial)
        require(
            out.strip() == (ROOT / "experiments" / stored).read_text().strip(), trial
        )
        print(out.strip())
    out = command(ROOT / "experiments/self/evaluation/probes.py")
    old = (ROOT / "experiments/self/evaluation/After.txt").read_text()

    # The archived report identifies the pre-format source. Compare every observation.
    def observations(report):
        return [s for s in report.splitlines() if not s.startswith("fixtures ")]

    require(observations(out) == observations(old), "mutation audit drift")
    print("Additional mutation checks matched on both generated and fixed workloads")


if __name__ == "__main__":
    main()
