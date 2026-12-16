"""Recompute the four-build medians and range comparisons without dependencies."""

import csv
import math
from collections import defaultdict
from pathlib import Path
from statistics import geometric_mean, median

BUILDS = ("rapidfuzz_ns", "original_ns", "incumbent_ns", "optimized_ns")


def summarize(path):
    groups = defaultdict(list)
    with path.open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            key = row["metric"], row["n"], row["case"]
            trial = len(groups[key])
            assert int(row["trial"]) == trial + 1 and int(row["first"]) == trial % 4
            assert row["cpu"] == "10" and int(row["rounds"]) > 0
            values = tuple(float(row[b]) for b in BUILDS)
            assert all(math.isfinite(x) and x > 0 for x in values)
            groups[key].append(values)
    for metric in ("jaro", "jaro_winkler"):
        ratios = []
        faster = slower = 0
        for (name, length, case), rows in groups.items():
            if name != metric:
                continue
            assert len(rows) == 12
            rf, old, previous, new = zip(*rows)
            ratios.append(median(previous) / median(new))
            faster += max(new) < min(previous)
            slower += min(new) > max(previous)
            if path.stem == "paths" or (length, case) == ("2048", "short_first_64"):
                print(metric, case, *(f"{median(x):.2f}" for x in (rf, old, previous, new)))
        print(path.stem, metric, f"{geometric_mean(ratios):.2f}×",
              faster, slower, len(ratios) - faster - slower)


if __name__ == "__main__":
    for filename in sorted(Path(__file__).parent.glob("*.tsv")):
        summarize(filename)
