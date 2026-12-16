"""One checked set of measurements feeds the article, the interactive plates and the film."""

import hashlib
import json
import re
import sys
from pathlib import Path

PUB = Path(__file__).resolve().parent
LAB = PUB.parent
OUT = LAB / ".work/publish"
sys.path.insert(0, str(LAB))
from evals.oracles import WORKERS, release, updates


def check(ok, name):
    if not ok:
        raise ValueError(f"Check the publication against {name}")


def read(path):
    return (LAB / path).read_text()


def obj(path):
    return json.loads(read(path))


def observations():
    result = {}
    for line in read("publication/probe.txt").splitlines():
        worker, peer, third, fourth, allowed, waiting = line.split()
        record = [worker] + ([] if peer == "none" else [peer])
        answers = [allowed == "true", waiting == "true"]
        check(release({"workers": record}, True) == answers, "Probe.lean / release oracle")
        check(allowed in ("true", "false") and waiting in ("true", "false"), line)
        result.setdefault(worker, {})[peer] = dict(
            code=third, view=fourth, allow=answers[0], wait=answers[1]
        )
    check(
        list(result) == list(WORKERS)
        and all(set(record) == set(WORKERS) | {"none"} for record in result.values()),
        "the 30 Lean cases",
    )
    check(
        result["running"]["none"]["code"] == result["crashed"]["none"]["code"] == "blocked",
        "old code",
    )
    check(
        result["running"]["none"]["wait"] and not result["crashed"]["none"]["wait"],
        "separating pair",
    )
    return result


def facts():
    reports = {}
    for sheet in ("axioms", "portfolio-axioms", "research-axioms"):
        data = read(f"evidence/{sheet}.txt")
        claims = re.findall(
            r"^'([^']+)' (?:does not depend on any axioms|depends on axioms: .*)$", data, re.M
        )
        reports[sheet] = len(claims)
    check(list(reports.values()) == [69, 214, 5], "audits")
    axioms = read("evidence/axioms.txt")
    for name in (
        "Publication.three",
        "Publication.four",
        "Publication.progress_lost",
        "Publication.erase_view",
        "Updates.reliable_lower",
        "Updates.retry_lower",
        "Updates.counter_suffices",
        "Certificate.sound",
        "Publication.diagnosis_lost",
    ):
        check(f"'TheoryLab.{name}' " in axioms, name)
    check(
        "'TheoryLab.Publication.progress_lost' depends on axioms: [propext]" in axioms,
        "proof dependencies",
    )
    check("exit code 0" in read("evidence/kernel.log"), "kernel log")
    for name in (
        "Pine.gainIff",
        "Lime.gain_iff",
        "Ash.strict_gain",
        "Cedar.gain_iff",
        "Birch.merge_correct",
    ):
        check("'" + name + "' " in read("evidence/portfolio-axioms.txt"), name)
    check(
        "Online.exact_prefix_budget" in read("experiments/questions/online/results.txt"),
        "online lower bound",
    )
    proof = re.search(
        r"theorem progress_lost.*?\n  contradiction",
        read("formal/TheoryLab/Publication.lean"),
        re.S,
    )[0]
    check(len(proof.splitlines()) == 4, "proof layout")
    cal = obj("evidence/calibration.json")
    check(cal["total"] == 1831 and len(cal["results"]) == 24 and cal["passed"], "calibration")
    check(obj("evidence/calibration-extra.json")["total"] == 16395, "stress tests")
    check(
        all(
            r["total"] == r["passed"] == 86
            for r in obj("evidence/intervals.json")["phases"].values()
        ),
        "trial results",
    )
    check(obj("experiments/portfolio/status.json")["builders"] == 4, "four builders")
    cases = []
    for acks in ([0, 0, 2], [1, 0, 2], [0, 1, 2]):
        cases.append(updates(dict(n=3, acks=acks), True))
    check(cases == [[False] * 4, [False] * 3 + [True], [False] * 3 + [True]], "retry animation")
    zips = {}
    for line in read("dist/SHA256SUMS").splitlines():
        sha, name = line.split()
        check(hashlib.sha256((LAB / "dist" / name).read_bytes()).hexdigest() == sha, name)
        zips[name] = sha
    return dict(
        observers=observations(),
        proof=proof.splitlines(),
        counts=reports,
        calibration=cal["results"],
        controls=cases,
        digests=zips,
    )


if __name__ == "__main__":
    data = facts()
    OUT.mkdir(exist_ok=True, parents=True)
    (OUT / "facts.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(data["counts"], len(data["proof"]), "lines in progress_lost")
