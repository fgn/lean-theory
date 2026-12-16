"""One-room trial. Run python3.12 -B client.py from this directory."""
from itertools import combinations, product
import json
from pathlib import Path

from interface.solution import Frontier, profile, schedule, solve


def oracle(jobs):
    """Enumerate position subsets and test pairwise disjointness on raw rows."""
    by_finish = {0: 0}
    for size in range(1, len(jobs) + 1):
        for chosen in combinations(jobs, size):
            if all(a[1] <= b[0] or b[1] <= a[0] for a, b in combinations(chosen, 2)):
                end = max(row[1] for row in chosen)
                score = sum(row[2] for row in chosen)
                by_finish[end] = max(score, by_finish.get(end, 0))
    return by_finish


def check(jobs, answer):
    actual = oracle(jobs)
    assert type(answer) is int and answer == max(actual.values()), (jobs, answer, actual)
    state = profile(jobs)
    for t in {0, *(x for row in jobs for x in (row[0], row[1] - 1, row[1], row[1] + 1))}:
        assert state.value_at(t) == max(v for e, v in actual.items() if e <= t)
    score, chosen = schedule(jobs)
    assert score == answer and len(set(chosen)) == len(chosen)
    assert all(0 <= i < len(jobs) for i in chosen)
    assert sum(jobs[i][2] for i in chosen) == score
    assert all(jobs[i][1] <= jobs[j][0] for i, j in zip(chosen, chosen[1:]))


def winner_only(jobs):
    end = score = 0
    for s, e, v in sorted(jobs, key=lambda row: row[1]):
        take = v + (score if s >= end else 0)
        if take > score:
            end, score = e, take
    return end, score


def stress():
    first = [[0, 1, 1], [1, 2, 2]]
    second = [[0, 2, 1], [1, 2, 2]]
    assert [profile(rows).best for rows in (first, second)] == [3, 2]
    a, b = [[0, 1, 1], [0, 2, 2]], [[0, 1, 0], [0, 2, 2]]
    c = [[1, 2, 2]]
    assert winner_only(a) == winner_only(b) == (2, 2)
    assert winner_only(a + c) == winner_only(b + c) == (2, 2)
    assert [profile(h + c).best for h in (a, b)] == [3, 2]
    assert [profile(h + [[2, 3, 2]]).best for h in (a, b)] == [4, 4]
    x, y = [[0, 1, 1], [0, 1, 0]], [[0, 1, 0], [0, 1, 1]]
    assert [schedule(rows) for rows in (x, y)] == [(1, [0]), (1, [1])]
    state = Frontier()
    assert state.append(0, 1, 1) == (1, 0)
    assert state.append(0, 2, 2) == (2, 0)
    assert state.append(1, 2, 2) == (2, 1)
    assert schedule(a + c) == (3, [0, 2])
    assert state.append(2, 4, 0) is None
    try:
        state.append(2, 3, 1)
    except ValueError:
        pass
    else:
        raise AssertionError("decreasing finish after an ignored job")
    assert [profile([job, [0, 1, 1]]).best for job in ([0, 2, 1], [1, 2, 1])] == [1, 2]
    types = [(s, e, v) for e in range(1, 4) for s in range(e) for v in range(3)]
    total = 0
    for n in range(4):
        for jobs in product(types, repeat=n):
            check(jobs, solve({"jobs": jobs}))
            total += 1
    print(f"Small ordered lists checked: {total}. Counterexamples and boundary checks passed.")


def main():
    cases = [json.loads(line) for line in Path("inputs.jsonl").read_text().splitlines()]
    results = [{"id": row["id"], "answer": solve(row["input"])} for row in cases]
    for row, result in zip(cases, results, strict=True):
        check(row["input"]["jobs"], result["answer"])
    print(f"Packet: {len(results)} matched oracle, deadlines and witnesses checked.")
    stress()
    path = Path("answers.jsonl")
    path.write_text("".join(json.dumps(row, separators=(",", ":")) + "\n" for row in results))
    assert [json.loads(line) for line in path.read_text().splitlines()] == results


if __name__ == "__main__":
    main()
