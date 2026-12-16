"""One-room weighted interval scheduling. Each occurrence gets its input index."""

from bisect import bisect_right
from collections.abc import Iterable, Mapping, Sequence
from operator import itemgetter


class Frontier:
    """Best attainable values by deadline, updated in nondecreasing finish order."""

    def __init__(self) -> None:
        self._ends = [0]
        self._values = [0]
        self._last_end = 0

    @property
    def best(self) -> int:
        return self._values[-1]

    def value_at(self, deadline: int) -> int:
        """Maximum value from offers ending at or before deadline."""
        if deadline < 0:
            raise ValueError("negative deadline")
        return self._values[bisect_right(self._ends, deadline) - 1]

    def append(self, start: int, end: int, value: int) -> tuple[int, int] | None:
        """Return (updated slot, predecessor slot) for an improvement, else None."""
        if not (0 <= start < end and value >= 0):
            raise ValueError("require 0 <= start < end and value >= 0")
        if end < self._last_end:
            raise ValueError("offers must arrive in nondecreasing finish order")
        self._last_end = end

        pred = bisect_right(self._ends, start) - 1
        candidate = self._values[pred] + value
        if candidate <= self.best:
            return None
        if end == self._ends[-1]:
            self._values[-1] = candidate
        else:
            self._ends.append(end)
            self._values.append(candidate)
        return len(self._ends) - 1, pred


def profile(jobs: Iterable[Sequence[int]]) -> Frontier:
    """Process an arbitrary input order, leaving the input unchanged."""
    state = Frontier()
    for job in sorted(jobs, key=itemgetter(1)):
        state.append(*job)
    return state


def solve(case: Mapping[str, Iterable[Sequence[int]]]) -> int:
    """Return the integer optimum for a mapping with a jobs field."""
    return profile(case["jobs"]).best


def schedule(jobs: Iterable[Sequence[int]]) -> tuple[int, list[int]]:
    """Also return one optimal chronological list of zero-based input indices."""
    state = Frontier()
    links = {}
    last = 0
    for index, job in sorted(enumerate(jobs), key=lambda pair: pair[1][1]):
        change = state.append(*job)
        if change is not None:
            last, pred = change
            links[last] = index, pred

    chosen = []
    while last:
        index, last = links[last]
        chosen.append(index)
    chosen.reverse()
    return state.best, chosen


if __name__ == "__main__":
    import json
    import sys

    print(solve(json.load(sys.stdin)))
