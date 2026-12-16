"""Boundary controls plus seeded small instances. No answers in participant packets."""

import json
from itertools import product
from random import Random

from .oracles import EVENTS, HIGH, LOW, WORKERS


def instances(name, change, seed, samples):
    r = Random(f"theory-builder/1/{name}/{change}/{seed}")

    def emit(**kw):
        return kw

    def project(p):
        extra = {
            "delivery": ["other"],
            "arithmetic": ["plan", "rows", "budget"],
            "preparation": ["sizes"],
            "verdict": ["requestedRun", "messageRun", "authorized"],
            "fairness": ["accepted", "violated", "closed"],
            "spill": ["buckets"],
        }
        if change:
            return p
        return {k: v for k, v in p.items() if k not in extra.get(name, ())}

    def raw():
        match name:
            case "release":
                for n in range(3):
                    for ws in product(WORKERS, repeat=n):
                        yield emit(workers=list(ws))
                for _ in range(samples):
                    yield emit(workers=r.choices(WORKERS, k=r.randint(3, 10)))
                for k in (3, 7, 67):
                    yield emit(workers=["cancelled"] * (k - 1) + ["proof"])
                    yield emit(workers=["proof"] + ["cancelled"] * (k - 1))
                    yield emit(
                        workers=["proof"] + ["cancelled"] * (k - 2) + ["crashed"]
                    )
                    yield emit(
                        workers=["crashed"] + ["cancelled"] * (k - 2) + ["running"]
                    )
                    yield emit(workers=["proof"] * k)
            case "updates":
                for n in range(4):
                    for k in range(n + 1 + int(change)):
                        for acks in product(range(n), repeat=k):
                            if change or len(set(acks)) == k:
                                yield emit(n=n, acks=list(acks))
                for _ in range(samples):
                    n = r.randrange(1, 21)
                    ids = range(n)
                    acks = (
                        r.choices(ids, k=r.randrange(n * 3 + 1))
                        if change
                        else r.sample(ids, r.randrange(n + 1))
                    )
                    yield emit(n=n, acks=acks)
            case "delivery":
                reps = [
                    [],
                    ["validated"],
                    ["refuted"],
                    ["crashed"],
                    ["returned"],
                    ["ack"],
                    ["returned", "validated"],
                    ["proposed"],
                    ["ack", "refuted"],
                    ["ack", "validated"],
                    ["validated", "crashed"],
                    ["ack", "crashed"],
                    ["refuted", "returned"],
                ]
                for a, b in product(reps, repeat=2):
                    yield emit(events=a, other=b)
                for _ in range(samples):
                    a = r.choices(EVENTS, k=r.randrange(9))
                    b = (
                        r.choices(EVENTS, k=r.randrange(9))
                        if r.randrange(2)
                        else a[::-1] + a[:1]
                    )
                    yield emit(events=a, other=b)
            case "arithmetic":
                domain = [LOW, -7, -1, 0, 1, 2, HIGH]
                base = [
                    (1, "div", -2, True),
                    (LOW, "div", -1, True),
                    (LOW, "mul", -1, True),
                    (-7, "mod", 3, True),
                    (3, "mod", 0, True),
                    (3, "mod", -1, False),
                    (6, "mul", 3, True),
                    (1, "div", 0, False),
                    (1, "div", 0, True),
                    (LOW, "mul", 1, True),
                    (HIGH, "mul", 1, True),
                    (LOW, "mul", 2, True),
                    (-7, "mod", -2, True),
                    (3, "div", -2, True),
                    (LOW, "mod", 1, True),
                ]
                plans = [
                    ("direct", 7000, 2),
                    ("table", 4096, 4097),
                    ("table", 4097, 5000),
                    ("table", 8, 8),
                    ("direct", 1, 1),
                ]
                for (a, op, b, take), (p, k, m) in product(base, plans):
                    yield emit(
                        a=a,
                        b=b,
                        op=op,
                        take=take,
                        fallback=41,
                        plan=p,
                        rows=k,
                        budget=m,
                    )
                for _ in range(samples):
                    yield emit(
                        a=r.choice(domain),
                        b=r.choice(domain),
                        op=r.choice(["mul", "mod", "div"]),
                        take=r.random() < 0.8,
                        fallback=r.randint(-2, 5),
                        plan=r.choice(["table", "direct"]),
                        rows=r.choice([1, 6, 4096, 4097]),
                        budget=r.choice([0, 1, 2, 7, 4097]),
                    )
            case "coverage":
                a, b, c = [1, 2], [1, 3], [2, 3]
                for rows, need in [
                    ([], []),
                    ([], [a]),
                    ([a], [b]),
                    ([a], [[2, 1]]),
                    ([b, b, a], [a, b, b]),
                    ([b, a], [a, b]),
                    ([a, b], [a, b]),
                    ([a, a], [a, b]),
                    ([a], [a, a]),
                    ([a, b, c], [c, a]),
                    ([b], []),
                ]:
                    yield emit(records=rows, need=need)
                for _ in range(samples):
                    pool = [
                        [r.randrange(3), r.randrange(4), r.randrange(2)]
                        for _ in range(5)
                    ]
                    yield emit(
                        records=r.choices(pool, k=r.randrange(10)),
                        need=r.choices(pool, k=r.randrange(6)),
                    )
            case "preparation":
                for ops, slots, sizes in [
                    ([], 2, []),
                    ([[5, 3, 1, 2]], 1, [1]),
                    ([[0, 3, 0, 1], [0, 2, 0, 1], [0, 2, 0, 1]], 2, [2, 1, 1]),
                    ([[0, 5, 0, 2]], 0, [0]),
                    ([[0, 1, 4, 9]], 1, [1]),
                    ([[0, 3, 0, 1], [0, 4, 0, 1]], 1, [1, 5]),
                    ([[0, 3, 0, 1], [0, 4, 0, 1]], 2, [1, 2]),
                ]:
                    yield emit(ops=ops, slots=slots, sizes=sizes)
                for _ in range(samples):
                    n = r.randrange(1, 9)
                    yield emit(
                        ops=[[r.randrange(12) for _ in range(4)] for _ in range(n)],
                        slots=r.randrange(6),
                        sizes=[r.randrange(4) for _ in range(n)],
                    )
            case "verdict":
                default = emit(
                    exit=0,
                    request=["A", "B"],
                    scope=["A", "B"],
                    report="safe",
                    checked=True,
                    property=None,
                    requestedRun=2,
                    messageRun=2,
                    authorized=True,
                )
                for diff in [
                    {},
                    dict(exit=-6),
                    dict(exit=None),
                    dict(checked=False),
                    dict(scope=["A"]),
                    dict(report="exhausted"),
                    dict(report="unsupported"),
                    dict(report="none"),
                    dict(report="violation", property="A"),
                    dict(report="violation", property="C"),
                    dict(report="violation", property="A", scope=["A"]),
                    dict(report="violation", property="A", scope=["A"], checked=False),
                    dict(report="violation", property="B", scope=["A"]),
                    dict(authorized=False),
                    dict(report="violation", property="C", scope=["A", "B", "C"]),
                    dict(report="unsupported", authorized=False),
                    dict(messageRun=1),
                    dict(scope=["A", "B", "C"]),
                    dict(exit=1, authorized=False),
                ]:
                    yield default | diff
                for _ in range(samples):
                    yield default | emit(
                        exit=r.choice([0, 0, 0, None, 1]),
                        checked=r.random() < 0.8,
                        property=r.choice(["A", "C", None]),
                        messageRun=r.choice([1, 2]),
                        scope=r.sample(["A", "B", "C"], r.randrange(4)),
                        authorized=r.random() < 0.8,
                        report=r.choice(
                            ["violation", "safe", "unsupported", "exhausted", "none"]
                        ),
                    )
            case "fairness":
                off, on, hit = [False, False], [True, False], [True, True]
                for kind, loop in product(
                    ["weak", "strong"], [[off], [on], [hit], [on, off], [on, hit]]
                ):
                    for a, v, c in [
                        (True, True, True),
                        (False, True, True),
                        (True, False, True),
                        (True, True, False),
                    ]:
                        yield emit(
                            kind=kind,
                            loop=loop,
                            stem=[hit],
                            accepted=a,
                            violated=v,
                            closed=c,
                        )
                for _ in range(samples):
                    yield emit(
                        kind=r.choice(["weak", "strong"]),
                        stem=r.choices([off, on, hit], k=r.randrange(4)),
                        loop=r.choices([off, on, hit], k=r.randrange(1, 7)),
                        accepted=r.random() < 0.8,
                        violated=r.random() < 0.8,
                        closed=r.random() < 0.8,
                    )
            case "quotient" | "spill" | "certificate":
                graphs = [
                    ([[]], [0]),
                    ([[]], []),
                    ([[1], [2], []], [2]),
                    ([[0], [1]], [1]),
                    ([[2, 1], [3], [3], [0]], [3]),
                    ([[1, 2], [], [3], []], [3]),
                ]
                for _ in range(samples):
                    n = r.randrange(2, 9)
                    graphs.append(
                        (
                            [
                                r.sample(range(n), r.randrange(min(n, 3) + 1))
                                for _ in range(n)
                            ],
                            r.sample(range(n), r.randrange(min(n, 2) + 1)),
                        )
                    )
                if name == "spill":
                    for depth in (0, 1, 2, 5):
                        yield emit(
                            edges=[[2, 1], [4], [3], [], []],
                            bad=[3, 4],
                            handoff=depth,
                            buckets=[0] * 5,
                        )
                        yield emit(
                            edges=[[1], [2], [3], [4], []],
                            bad=[4],
                            handoff=depth,
                            buckets=[0] * 5,
                        )
                if name == "certificate":
                    for initial, region, bad in [
                        ([0, 1], [0], []),
                        ([1], [1], [0]),
                        ([0, 1], [0], [1]),
                        ([1], [], []),
                    ]:
                        yield emit(
                            edges=[[], []],
                            bad=bad,
                            initial=initial,
                            region=region,
                            request="M",
                            binding="M",
                        )
                for i, (edges, bad) in enumerate(graphs):
                    n = len(edges)
                    g = emit(edges=edges, bad=bad)
                    labels = [0] * n if i < 5 else [r.randrange(3) for _ in edges]
                    if name == "quotient":
                        if i == 5:
                            labels = [0, 1, 1, 2]
                        yield g | emit(view=labels)
                    if name == "spill":
                        for depth in [0, 1, 2, n] if i < 6 else [r.randrange(n + 1)]:
                            yield g | emit(handoff=depth, buckets=labels)
                    if name == "certificate":
                        for region in [
                            [],
                            [0],
                            list(range(n)),
                            r.sample(range(n), r.randrange(n + 1)),
                        ]:
                            yield g | emit(
                                initial=[0], region=region, request="M", binding="M"
                            )
                        yield g | emit(
                            initial=[0], region=[0], request="M", binding="N"
                        )
                        if i >= 6:
                            yield g | emit(
                                initial=[0, 1],
                                region=list(range(n)),
                                request="M",
                                binding="M",
                            )
            case "intervals":
                for jobs in [
                    [],
                    [[0, 1, 0]],
                    [[0, 2, 2], [0, 2, 2]],
                    [[0, 2, 2], [0, 1, 1], [1, 2, 1]],
                    [[0, 2, 2], [1, 3, 8]],
                    [[1, 2, 0], [0, 1, 0], [3, 4, 0]],
                ]:
                    yield emit(jobs=jobs)
                for _ in range(samples):
                    yield emit(
                        jobs=[
                            [a, a + r.randrange(1, 5), r.randrange(7)]
                            for a in r.choices(range(7), k=r.randrange(1, 10))
                        ]
                    )
            case _:
                raise ValueError(name)

    seen = set()
    for example in raw():
        item = project(example)
        key = json.dumps(item, sort_keys=True, separators=(",", ":"))
        if key not in seen:
            seen.add(key)
            yield item
