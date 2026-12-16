"""Recompute the finite MappingTrace data checks outside both model checkers."""

import argparse
import hashlib
import json
import re
from bisect import bisect_left
from pathlib import Path
from statistics import median
from time import perf_counter

ROW = re.compile(r"\[k \|-> (\d+), kPrime \|-> (\d+), esi \|-> (\d+), isi \|-> (\d+)\]")


def parse(text):
    """Only accept the generated data format. Never interpret arbitrary TLA+."""
    head, sep, body = text.partition("ImplementationTrace == <<")
    if (
        not sep
        or head.count("ImplementationKPrimes ==") != 1
        or head.count("ImplementationMaxESI ==") != 1
    ):
        raise ValueError("unrecognized trace declaration")
    match = re.search(r"^ImplementationKPrimes == <<([0-9, ]+)>>$", head, re.MULTILINE)
    bound = re.search(r"^ImplementationMaxESI == (\d+)$", head, re.MULTILINE)
    if not match or not bound:
        raise ValueError("malformed declarations")
    primes = list(map(int, match[1].split(",")))
    maximum = int(bound[1])
    if not primes or primes != sorted(set(primes)) or maximum < primes[-1]:
        raise ValueError("violates the assumptions on KPrimes or MaxESI")
    rows, sep, tail = body.partition(">>")
    if not sep or not re.fullmatch(r"\s*=+\s*", tail):
        raise ValueError("unexpected data at end")
    records = []
    for row in re.split(r",\s*(?=\[)", rows.strip()):
        match = ROW.fullmatch(row.strip())
        if not match:
            raise ValueError("unrecognized record")
        records.append(tuple(map(int, match.groups())))
    return primes, maximum, records


def requests(primes, maximum):
    """The finite set of quantified obligations in MappingTraceSpec."""
    start = 1
    for upper in primes:
        for k in sorted({start, upper}):
            for esi in sorted({0, k - 1, k, maximum}):
                yield k, upper, esi, esi if esi < k else esi + upper - k
        start = upper + 1


def valid(record, primes, maximum):
    k, upper, esi, isi = record
    return (
        1 <= k <= primes[-1]
        and upper == primes[bisect_left(primes, k)]
        and 0 <= esi <= maximum
        and isi == (esi if esi < k else esi + upper - k)
        and not k <= isi < upper
    )


def forward(need, records):
    result, comparisons = [], 0
    for key in need:
        try:
            pos = records.index(key) + 1
        except ValueError:
            pos = None
        result.append(pos)
        comparisons += pos or len(records)
    return result, comparisons


def inverted(need, records):
    first = {}
    for i, record in enumerate(records, 1):
        first.setdefault(record, i)
    return [first.get(key) for key in need], len(first)


def benchmark(fn, need, records, repetitions):
    timings = []
    for _ in range(repetitions):
        start = perf_counter()
        result = fn(need, records)
        timings.append(perf_counter() - start)
    return result, round(median(timings) * 1000, 4)


def inspect(path, repetitions):
    data = path.read_bytes()
    primes, maximum, records = parse(data.decode())
    need = list(requests(primes, maximum))
    (positions, comparisons), scan_ms = benchmark(forward, need, records, repetitions)
    (indexed, unique), index_ms = benchmark(inverted, need, records, repetitions)
    if positions != indexed:
        raise AssertionError("inverse index does not reproduce first witnesses")
    failures = [k for k, pos in zip(need, indexed, strict=True) if pos is None]
    invalid = [i for i, r in enumerate(records, 1) if not valid(r, primes, maximum)]
    shape_ok = len(primes) == 477 and primes[0] == 10 and primes[-1] == 56403
    return dict(
        input=path.name,
        sha256=hashlib.sha256(data).hexdigest(),
        ranges=len(primes),
        records=len(records),
        keys=unique,
        obligations=len(need),
        missing=failures,
        invalid_positions=invalid,
        coverage=shape_ok and not failures,
        forward_tuple_probes=comparisons,
        index_insert_attempts=len(records),
        index_lookups=len(need),
        scan_median_ms=scan_ms,
        build_and_lookup_median_ms=index_ms,
        witness_vectors_equal=True,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, required=True)
    p.add_argument("--repetitions", type=int, default=5)
    args = p.parse_args()
    if args.repetitions < 1:
        p.error("positive repetitions required")
    reports = [
        inspect(
            args.root / "dev/formal" / f"MappingTrace{variant}Data.tla",
            args.repetitions,
        )
        for variant in ["", "Missing", "Invalid"]
    ]
    print(json.dumps(dict(repetitions=args.repetitions, results=reports), indent=2))
    outcomes = [(r["coverage"], r["invalid_positions"]) for r in reports]
    if outcomes != [(True, []), (False, []), (False, [3812])]:
        raise SystemExit("unexpected results on pinned files")


if __name__ == "__main__":
    main()
