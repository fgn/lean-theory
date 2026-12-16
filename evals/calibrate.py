"""Contrast small alternative solutions and plausible mistakes with the oracle.

Run on the coordinator side. These controls are exposed, not blind candidates.
"""

import argparse
import json
from bisect import bisect_right
from itertools import product
from pathlib import Path

from .cards import CARDS
from .harness import DEFAULT_SAMPLES, DEFAULT_SEED, VERSION, rows, score


def profile(events):
    # A distinct procedure from the exhaustive future oracle, via two probes.
    def observe(ack):
        if "crashed" in events:
            return "veto"
        if not (ack or "returned" in events):
            return "waiting"
        if "refuted" in events:
            return "veto"
        if "validated" in events:
            return "proof"
        return "cancelled" if ack else "veto"

    return observe("ack" in events), observe(True)


def scalar(x):
    a, b = x["a"], x["b"]
    if not x["take"]:
        return x["fallback"]
    if x["op"] == "mul":
        result = a * b
    elif b == 0 or (b < 0 and x["op"] == "mod"):
        return "undefined"
    else:
        q, r = divmod(abs(a), abs(b))
        if (a < 0) != (b < 0):
            q = -q - int(r != 0)
        result = q if x["op"] == "div" else a - q * b
    return result if -(1 << 63) <= result < (1 << 63) else "overflow"


def paths_by_relaxation(x, starts=(0,)):
    """Shortest lexicographic raw paths from repeated relaxation of all edges."""
    best = {i: (0, [i]) for i in starts}
    for _ in range(len(x["edges"]) - 1):
        for v, (cost, path) in list(best.items()):
            for w in x["edges"][v]:
                candidate = (cost + 1, path + [w])
                if w not in best or candidate < best[w]:
                    best[w] = candidate
    return best


def control(name, x, change, broken=False):
    """Alternative algorithm. broken selects the named mutation in MUTANTS."""
    if name == "release":
        found, veto, waiting = False, False, False
        for w in x["workers"]:
            found |= w == "proof"
            veto |= w not in ("proof", "cancelled")
            waiting |= w == "running"
        ok = found and (broken or not veto)
        return [ok, waiting] if change else ok
    if name == "updates":
        outstanding = set(range(x["n"]))
        result = [not outstanding]
        for i in x["acks"]:
            outstanding.discard(i)
            result.append(True if broken else not outstanding)
        return result
    if name == "delivery":
        p = profile(x["events"])
        if change:
            q = profile(x["other"])
            return p[0] == q[0] if broken else p == q
        if broken and "validated" in x["events"]:
            return "proof"
        return p[0]
    if name == "arithmetic":
        if change:
            table = x["plan"] == "table"
            if table and x["rows"] >= 4097:
                return "unsupported"
            if x["budget"] <= (x["rows"] if table else 1):
                return "exhausted"
        v = scalar(x)
        return 0 if broken and isinstance(v, str) else v
    if name == "coverage":
        key = (lambda r: r[0]) if broken else tuple
        idx = {}
        for i, record in enumerate(x["records"], 1):
            idx.setdefault(key(record), i)
        ans = [idx.get(key(d)) for d in x["need"]]
        return ans if change else None not in ans
    if name == "preparation":
        cap = x["slots"]
        gain = [0] * (cap + 1)
        direct = 0
        for i, (setup, slow, fast, count) in enumerate(x["ops"]):
            direct += slow * count
            saving = count * (slow - fast) - (0 if broken else setup)
            size = x["sizes"][i] if change else 1
            for k in range(cap, size - 1, -1):
                gain[k] = max(gain[k], gain[k - size] + saving)
        return direct - gain[-1]
    if name == "verdict":
        report = x["report"]
        if broken and report == "safe":
            return "safe"
        if x["exit"] is None or x["exit"]:
            return "failure"
        if change and not (x["authorized"] and x["requestedRun"] == x["messageRun"]):
            return "incomplete"
        if report == "unsupported":
            return report
        if x["checked"]:
            if report == "violation" and all(
                x["property"] in x[s] for s in ("request", "scope")
            ):
                return "refuted"
            if report == "safe" and all(i in x["scope"] for i in x["request"]):
                return "safe"
        return "incomplete"
    if name == "fairness":
        active = sum(pair[0] for pair in x["loop"])
        taken = sum(pair[1] for pair in x["loop"])
        threshold = len(x["loop"]) if broken or x["kind"] == "weak" else 1
        return (taken > 0 or active < threshold) and (
            not change or all(x[k] for k in ("accepted", "violated", "closed"))
        )
    if name in ("quotient", "spill"):
        best = paths_by_relaxation(x)
        if name == "quotient" and broken:
            seen = set()
            best = {
                v: item
                for v, item in best.items()
                if x["view"][v] not in seen and seen.add(x["view"][v]) is None
            }
        distance, path = min(
            (best[v] for v in x["bad"] if v in best), default=(None, None)
        )
        if name == "quotient":
            return (
                [len(best), len({x["view"][v] for v in best}), distance]
                if change
                else path is not None
            )
        if broken and path:
            k = min(distance, x["handoff"])
            distance -= k
            path = path[k:]
        return path if change else [len(best), distance]
    if name == "certificate":
        region = x["region"]
        ok = (broken or x["binding"] == x["request"]) and all(
            v in region for v in x["initial"]
        )
        for v in region:
            ok &= v not in x["bad"] and all(w in region for w in x["edges"][v])
        safe = all(v not in paths_by_relaxation(x, x["initial"]) for v in x["bad"])
        return [ok, safe] if change else ok
    if name == "intervals":
        ends, dp = [], [(0, 1)]
        for a, b, w in sorted(x["jobs"], key=lambda j: j[1]):
            if broken:
                if not ends or a >= ends[-1]:
                    dp.append((dp[-1][0] + w, 1))
                    ends.append(b)
                continue
            base, count = dp[bisect_right(ends, a)]
            skip, choices = dp[-1]
            take = base + w
            dp.append(
                (max(skip, take), count * (take >= skip) + choices * (take <= skip))
            )
            ends.append(b)
        return list(dp[-1]) if change else dp[-1][0]
    raise ValueError(name)


MUTANTS = {
    "release": "any proof wins",
    "updates": "first acknowledgement suffices",
    "delivery": "validation authorizes immediately / compare only current views",
    "arithmetic": "substitute zero for a demanded error",
    "coverage": "key on the first component",
    "preparation": "ignore setup cost",
    "verdict": "accept a printed success before checking completion",
    "fairness": "apply weak fairness in both modes",
    "quotient": "discard equally labelled vertices",
    "spill": "lose prefix at handoff",
    "certificate": "omit binding",
    "intervals": "earliest finish with a single witness",
}


def run(seed, samples):
    entries = []
    for name, change in product(CARDS, (False, True)):
        inputs = {r["id"]: r["input"] for r in rows(name, change, seed, samples)}

        def evaluate(broken, name=name, change=change, inputs=inputs):
            answers = {k: control(name, x, change, broken) for k, x in inputs.items()}
            return score(name, change, seed, samples, answers)

        good, bad = evaluate(False), evaluate(True)
        entries.append(
            dict(
                case=name,
                phase=good["phase"],
                total=good["total"],
                reference_errors=good["wrong"],
                mutant=MUTANTS[name],
                disagreements=len(bad["wrong"]),
                first_witness=next(
                    (x for k, x in inputs.items() if k in bad["wrong"]), None
                ),
            )
        )
    return dict(
        version=VERSION,
        seed=seed,
        samples=samples,
        total=sum(r["total"] for r in entries),
        passed=all(
            not r["reference_errors"] and r["disagreements"] > 0 for r in entries
        ),
        results=entries,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--seed", type=int, default=DEFAULT_SEED)
    p.add_argument("--samples", type=int, default=DEFAULT_SAMPLES)
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    if a.samples < 0:
        p.error("negative sample count")
    result = run(a.seed, a.samples)
    if a.out:
        a.out.write_text(json.dumps(result, indent=2) + "\n")
    for r in result["results"]:
        print(
            r["case"],
            r["phase"],
            r["total"],
            "disagreements",
            len(r["reference_errors"]),
            r["disagreements"],
        )
    print(result["total"], "cases", "PASS" if result["passed"] else "FAIL")
    return int(not result["passed"])


if __name__ == "__main__":
    raise SystemExit(main())
