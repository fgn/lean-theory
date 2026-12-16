"""Private, reproducible author checks. Run with python3.12 -B checks.py."""
from itertools import combinations, product
from random import Random
from time import perf_counter
import sys
import tracemalloc

from public.solution import Frontier, profile, schedule, solve


def oracle(jobs):
    """Enumerate subsets. Check occupied unit times directly on small inputs."""
    rows = [(0, 0, ())]
    for n in range(1, len(jobs) + 1):
        for indices in combinations(range(len(jobs)), n):
            occupied = set()
            amount = 0
            for i in indices:
                start, end, value = jobs[i]
                if not occupied.isdisjoint(range(start, end)):
                    break
                occupied.update(range(start, end))
                amount += value
            else:
                rows.append((max(occupied) + 1, amount, indices))
    return rows


def check(jobs, limit):
    rows = oracle(jobs)
    maximum = max(v for _, v, _ in rows)
    answer = solve({"jobs": jobs})
    assert type(answer) is int and answer == maximum, (jobs, answer, maximum)
    score, indices = schedule(jobs)
    assert score == maximum
    assert any(v == score and tuple(sorted(indices)) == ids for _,v,ids in rows)
    assert all(jobs[i][1] <= jobs[j][0] for i,j in zip(indices, indices[1:]))
    f = profile(iter(jobs))
    assert f.best == maximum
    deadlines = tuple(max(v for e,v,_ in rows if e <= t) for t in range(limit+1))
    assert tuple(f.value_at(t) for t in range(limit+1)) == deadlines
    return deadlines


def examples():
    # The public example and a value query after extension.
    jobs = [[1,3,2],[0,2,2],[0,1,1]]
    assert solve({"jobs": jobs}) == 3 and schedule(jobs) == (3, [2,0])
    f = profile(jobs)
    assert f.value_at(1) == 1 and f.best == 3
    assert f.append(2,4,5) == (4,2) and f.best == 7
    assert jobs == [[1,3,2],[0,2,2],[0,1,1]]

    # Incorrect controls, including keeping only the winner.
    a,b = [(0,1,1),(0,2,2)],[(0,2,2)]
    def earliest(xs):
        last = amount = 0
        for s,e,v in sorted(xs, key=lambda x:x[1]):
            if s >= last:
                last,amount = e,amount+v
        return amount
    assert earliest(a) == 1 and check(a,2)[-1] == 2
    assert check(a+[(1,3,2)],3)[-1] == 3 and check(b+[(1,3,2)],3)[-1] == 2
    assert check([(0,1,1),(1,2,2)],2)[-1] == 3
    assert check([(0,2,1),(1,2,2)],2)[-1] == 2

    # An out-of-order offer need not be composable.
    x,y = [(0,2,1)],[(1,2,1)]
    assert check(x,3) == check(y,3)
    assert [check(z+[(0,1,1)],3)[-1] for z in (x,y)] == [1,2]
    g = Frontier()
    assert g.append(0,5,0) is None
    try:
        g.append(0,4,9)
    except ValueError:
        pass
    else:
        raise AssertionError("decreasing finish after a dominated offer accepted")
    assert g.best == 0

    # Different unique witnesses, identical values at every deadline.
    x,y = [(0,2,1),(0,2,0)],[(0,2,0),(1,2,1)]
    assert check(x,3) == check(y,3)
    assert [schedule(z)[1] for z in (x,y)] == [[0],[1]]

    big = 10**120
    assert schedule([[big,2*big,big],[0,big,big]]) == (2*big,[1,0])


def separating_experiment(kinds):
    groups = {}
    count = 0
    for length in range(3):
        for jobs in product(kinds,repeat=length):
            curve = check(jobs,3)
            answers = tuple(max(v for _, v, _ in oracle(jobs+((s,4,7),)))
                            for s in range(4))
            assert answers == tuple(7 + v for v in curve)
            assert groups.setdefault(curve,answers) == answers
            count += 1
    assert len(set(groups.values())) == len(groups)
    print(f"continuations: {count} histories, {len(groups)} profiles, {count*4} probes")


def differential(kinds):
    count = 0
    for length in range(5):
        for jobs in product(kinds,repeat=length):
            check(jobs,4)
            count += 1
    rng = Random(8631)
    for _ in range(250):
        jobs = []
        for _ in range(rng.randrange(5,11)):
            s = rng.randrange(12)
            jobs.append((s, rng.randrange(s+1, 14),rng.randrange(11)))
        check(jobs,14)
    print(f"all {count} ordered inputs and 250 seeded cases passed")


def cost():
    for name, jobs in [
        ("touching", [(i,i+1,1) for i in reversed(range(50000))]),
        ("same end", [(0,50000,i) for i in range(50000)]),
    ]:
        for runner in (profile, schedule):
            t0 = perf_counter()
            result = runner(jobs)
            dt = perf_counter() - t0
            score = result.best if runner is profile else result[0]
            assert score == (50000 if name == "touching" else 49999)
            tracemalloc.start()
            runner(jobs)
            _,peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            print(name,runner.__name__,f"{dt:.5f}s",f"peak {peak}B")


if __name__ == "__main__":
    print(sys.version)
    t0 = perf_counter()
    kinds = tuple((s,e,v) for s in range(3) for e in range(s+1,4) for v in range(3))
    examples()
    separating_experiment(kinds)
    differential(kinds)
    print(f"functional tests took {perf_counter()-t0:.3f}s")
    cost()
