"""One-room optimum and multiplicity. Run python3.12 -B client.py."""
from bisect import bisect_right
from itertools import combinations, product
import json
from pathlib import Path

from interface.solution import Frontier, schedule


class Counted:
    """Keep optimum multiplicities beside the original Frontier, in finish order."""

    def __init__(self):
        self.values = Frontier()
        self.ends = [0]
        self.counts = [1]  # the empty subset

    def ways_at(self, t):
        return self.counts[bisect_right(self.ends, t) - 1]

    def append(self, s, e, v):
        change = self.values.append(s, e, v)
        if change is not None:
            ways = self.ways_at(s)
        elif self.values.value_at(s) + v == self.values.best:
            # Positive length ensures the append has not changed either statistic at s.
            ways = self.counts[-1] + self.ways_at(s)
        else:
            return

        if self.ends[-1] == e:
            self.counts[-1] = ways
        else:
            self.ends.append(e)
            self.counts.append(ways)

    def answer(self):
        return [self.values.best, self.counts[-1]]


def counted(jobs):
    state = Counted()
    for row in sorted(jobs, key=lambda row: row[1]):
        state.append(*row)
    return state


# Independent checks. No subset enumeration in the application above.
def oracle(jobs):
    feasible = [(0, 0)]
    for size in range(1, len(jobs) + 1):
        for chosen in combinations(range(len(jobs)), size):
            if all(jobs[i][1] <= jobs[j][0] or jobs[j][1] <= jobs[i][0]
                   for i, j in combinations(chosen, 2)):
                feasible.append((max(jobs[i][1] for i in chosen),
                                 sum(jobs[i][2] for i in chosen)))
    return feasible


def check(jobs, state):
    feasible = oracle(jobs)
    for t in {0, *(x for _, e, _ in jobs for x in (e - 1, e, e + 1))}:
        vals = [v for end, v in feasible if end <= t]
        best = max(vals)
        assert [state.values.value_at(t), state.ways_at(t)] == [best, vals.count(best)], (jobs, t)
    totals = [v for _, v in feasible]
    assert state.answer() == [max(totals), totals.count(max(totals))], jobs


def observe_old(rows):
    f = Frontier()
    changes = [f.append(*j) for j in rows]
    return changes, [f.value_at(t) for t in range(4)], schedule(rows)


def stress():
    a, b = [[0, 1, 1], [0, 1, 0]], [[0, 1, 1], [0, 1, 1]]
    assert observe_old(a) == observe_old(b) == ([(1, 0), None], [0, 1, 1, 1], (1, [0]))
    assert [counted(h).answer() for h in (a, b)] == [[1, 1], [1, 2]]
    a, b = a + [[0, 2, 2]], b + [[0, 2, 2]]
    assert observe_old(a) == observe_old(b)
    assert counted(a).answer() == counted(b).answer() == [2, 1]
    assert [counted(h + [[1, 2, 2]]).answer() for h in (a, b)] == [[3, 1], [3, 2]]
    assert [counted(h + [[2, 3, 2]]).answer() for h in (a, b)] == [[4, 1], [4, 1]]
    assert counted([[0, 1, 0], [1, 2, 0]]).answer() == [0, 4]
    assert counted([[0, 2, 0], [1, 2, 0]]).answer() == [0, 3]
    assert counted([[i, i + 1, 0] for i in range(1000)]).answer() == [0, 2**1000]
    assert counted([[0, 1, 0]] * 1000).answer() == [0, 1001]
    assert counted([[0, 1, 1]] * 1000).answer() == [1, 1000]
    assert counted([[0, 1, 0], [0, 1, 1]]).answer() == [1, 1]
    assert [schedule(rows) for rows in ([[0, 1, 1], [0, 1, 0]],
                                         [[0, 1, 0], [0, 1, 1]])] == [(1, [0]), (1, [1])]
    types = [(s, e, v) for e in range(1, 4) for s in range(e) for v in range(3)]
    total = 0
    for n in range(5):
        for jobs in product(types, repeat=n):
            check(jobs, counted(jobs))
            total += 1
    print(f"Small ordered lists checked: {total}. Counterexamples and boundary checks passed.")


def main():
    results = []
    for line in Path("inputs.jsonl").read_text().splitlines():
        case = json.loads(line)
        jobs = case["input"]["jobs"]
        state = counted(jobs)
        results.append({"id": case["id"], "answer": state.answer()})
        check(jobs, state)
    print(f"Packet: {len(results)} matched oracle, including deadline checks.")
    stress()
    path = Path("answers.jsonl")
    path.write_text("".join(json.dumps(row, separators=(",", ":")) + "\n" for row in results))
    assert [json.loads(line) for line in path.read_text().splitlines()] == results


if __name__ == "__main__":
    main()
