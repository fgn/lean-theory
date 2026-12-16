"""Small, transparent specifications. Deliberately favor independent exhaustive checks."""

from collections import deque
from itertools import combinations

EVENTS = ("proposed", "validated", "refuted", "returned", "ack", "crashed")
WORKERS = ("proof", "cancelled", "running", "crashed", "refuted")
LOW, HIGH = -(2**63), 2**63 - 1


def subsets(xs):
    for n in range(len(xs) + 1):
        yield from combinations(xs, n)


def release(x, change):
    workers = x["workers"]
    ok = "proof" in workers and set(workers) <= {"proof", "cancelled"}
    return [ok, "running" in workers] if change else ok


def updates(x, change):
    return [
        all(i in x["acks"][:k] for i in range(x["n"]))
        for k in range(len(x["acks"]) + 1)
    ]


def mailbox(events):
    if not events.intersection({"returned", "ack", "crashed"}):
        return "waiting"
    if events.intersection({"refuted", "crashed"}):
        return "veto"
    if "validated" in events:
        return "proof"
    return "cancelled" if "ack" in events else "veto"


def delivery(x, change):
    left = set(x["events"])
    if not change:
        return mailbox(left)
    right = set(x["other"])
    # All finite suffixes reduce to subsets by idempotence and commutativity.
    return all(
        mailbox(left.union(extra)) == mailbox(right.union(extra))
        for extra in subsets(EVENTS)
    )


def arithmetic(x, change):
    if change:
        if x["plan"] == "table" and x["rows"] > 4096:
            return "unsupported"
        setup = x["rows"] if x["plan"] == "table" else 1
        if setup + 1 > x["budget"]:
            return "exhausted"
    if not x["take"]:
        return x["fallback"]
    a, b = x["a"], x["b"]
    match x["op"]:
        case "mul":
            n = a * b
        case "mod":
            if b <= 0:
                return "undefined"
            n = a % b
        case "div":
            if not b:
                return "undefined"
            n = a // b
        case _:
            raise ValueError("bad operation")
    return n if LOW <= n <= HIGH else "overflow"


def coverage(x, change):
    positions = [
        next((i for i, record in enumerate(x["records"], 1) if record == need), None)
        for need in x["need"]
    ]
    return positions if change else all(i is not None for i in positions)


def preparation(x, change):
    sizes = x["sizes"] if change else [1] * len(x["ops"])

    def cost(prepared):
        return sum(
            setup + fast * count if i in prepared else direct * count
            for i, (setup, direct, fast, count) in enumerate(x["ops"])
        )

    return min(
        cost(s)
        for s in subsets(range(len(sizes)))
        if sum(sizes[i] for i in s) <= x["slots"]
    )


def verdict(x, change):
    if x["exit"] != 0:
        return "failure"
    if change and (not x["authorized"] or x["requestedRun"] != x["messageRun"]):
        return "incomplete"
    req, scope = set(x["request"]), set(x["scope"])
    if x["report"] == "unsupported":
        return "unsupported"
    if x["checked"]:
        if x["report"] == "safe" and req <= scope:
            return "safe"
        if x["report"] == "violation" and x["property"] in req & scope:
            return "refuted"
    return "incomplete"


def fairness(x, change):
    triggered = (all if x["kind"] == "weak" else any)(
        enabled for enabled, _ in x["loop"]
    )
    fair = not triggered or any(taken for _, taken in x["loop"])
    return fair and (not change or (x["accepted"] and x["violated"] and x["closed"]))


def paths(x, start=(0,)):
    """Lexicographic BFS gives one shortest witness per reachable vertex."""
    todo = deque([[i] for i in sorted(start)])
    first = {}
    while todo:
        path = todo.popleft()
        v = path[-1]
        if v in first:
            continue
        first[v] = path
        todo.extend(path + [w] for w in sorted(x["edges"][v]) if w not in first)
    return first


def graph(x, change):
    reached = paths(x)
    shortest = next((p for v, p in reached.items() if v in x["bad"]), None)
    distance = None if shortest is None else len(shortest) - 1
    if "view" in x:
        if change:
            return [len(reached), len({x["view"][v] for v in reached}), distance]
        return shortest is not None
    return shortest if change else [len(reached), distance]


def certificate(x, change):
    inv = set(x["region"])
    cert = (
        x["request"] == x["binding"]
        and inv.issuperset(x["initial"])
        and inv.isdisjoint(x["bad"])
        and all(inv.issuperset(x["edges"][v]) for v in inv)
    )
    if change:
        return [cert, set(paths(x, x["initial"])).isdisjoint(x["bad"])]
    return cert


def intervals(x, change):
    best, count = -1, 0
    for chosen in subsets(x["jobs"]):
        if any(a < d and c < b for (a, b, _), (c, d, _) in combinations(chosen, 2)):
            continue
        value = sum(v for _, _, v in chosen)
        if value > best:
            best, count = value, 0
        if value == best:
            count += 1
    return [best, count] if change else best


ORACLES = dict(
    release=release,
    updates=updates,
    delivery=delivery,
    arithmetic=arithmetic,
    coverage=coverage,
    preparation=preparation,
    verdict=verdict,
    fairness=fairness,
    quotient=graph,
    spill=graph,
    certificate=certificate,
    intervals=intervals,
)
