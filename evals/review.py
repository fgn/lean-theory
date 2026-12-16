"""Validate the evidence links in a human review, never assign mathematical merit."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from .cards import CARDS
from .harness import VERSION, digest, freeze, grade, packet, strict_load

AXES = (
    "original",
    "distinction",
    "law",
    "smaller",
    "cost",
    "question",
    "extension",
    "evidence_boundary",
    "decision",
)
RESULTS = {"supported", "refuted", "open", "outside"}
ACCESS = {"independent", "hinted", "author", "unknown"}
USES = {"as_published", "derived", "extended", "bypass", "obstructed", "unknown"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def review(path):
    """Check a study stored as in evals/README.md. Never imports the candidate."""
    root = path.parent.resolve()
    data = strict_load(path.read_text())
    require(
        data["case"] in CARDS and data["version"] == VERSION,
        "wrong case or protocol version",
    )
    require(
        set(data["findings"]) == set(AXES), "one finding per review dimension required"
    )
    evidence = {}
    for axis, finding in data["findings"].items():
        require(
            finding["result"] in RESULTS
            and isinstance(finding["reason"], str)
            and finding["reason"].strip(),
            f"missing decision on {axis}",
        )
        refs = finding["artifacts"]
        require(isinstance(refs, list) and refs, f"evidence required for {axis}")
        for rel in refs:
            f = root / rel
            require(
                not Path(rel).is_absolute()
                and f.resolve().is_relative_to(root)
                and not f.is_symlink()
                and f.is_file()
                and f.stat().st_size > 0
                and f.resolve() != path.resolve(),
                f"bad evidence link: {rel}",
            )
            evidence[rel] = digest(f.read_bytes())
    require(set(data["clients"]) == {"use", "extension"}, "review both phases")
    output = {
        "case": data["case"],
        "review_sha256": digest(path.read_bytes()),
        "evidence": evidence,
        "judgments": {k: v["result"] for k, v in data["findings"].items()},
        "phases": {},
    }
    with TemporaryDirectory() as temp:
        frozen = Path(temp) / "archive"
        stamp = freeze(
            data["case"], root / "author/public", root / "author/Notes.md", frozen
        )
        require(
            (frozen / "freeze.json").read_bytes()
            == (root / "freeze.json").read_bytes(),
            "different frozen interface",
        )
        for phase in ("use", "extension"):
            human = data["clients"][phase]
            require(
                human["access"] in ACCESS and human["use"] in USES,
                "record access and API use",
            )
            require(
                isinstance(human["exposure"], str) and human["exposure"].strip(),
                "record exposure",
            )
            client = root / phase
            rec = strict_load((client / "receipt.json").read_text())
            assignment = Path(temp) / phase
            packet(frozen, phase, rec["seed"], rec["samples"], assignment)
            require(
                (assignment / "receipt.json").read_bytes()
                == (client / "receipt.json").read_bytes(),
                "receipt differs",
            )
            result = grade(frozen, assignment, client / "answers.jsonl")
            require(
                result == strict_load((client / "grade.json").read_text()),
                "grade differs",
            )
            output["phases"][phase] = dict(
                passed=result["passed"],
                total=result["total"],
                interface=human["use"],
                access=human["access"],
                exposure=human["exposure"],
                receipt=result["receipt"],
                submission=result["submission"],
            )
    output["freeze"] = stamp
    return output


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("review", type=Path)
    try:
        print(json.dumps(review(p.parse_args().review), indent=2))
    except (ValueError, TypeError, KeyError, OSError) as exc:
        p.error(str(exc))
