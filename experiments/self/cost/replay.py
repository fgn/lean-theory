"""Finite self-test. A = proof, B = fresh client. All charges are effort-seconds."""
from itertools import product


def run(rows, first, costs=(60, 75), *, mandatory=False):
    """Operational oracle. None means skipped. Fixed, order-invariant outcomes."""
    log, paid, passed = [], 0, []
    for case, truth in enumerate(rows):
        seen = [None, None]
        for gate in (first, 1 - first):
            paid += costs[gate]
            seen[gate] = truth[gate]
            if not truth[gate] and not mandatory:
                break
        log.append(tuple(seen))
        if all(seen):
            passed.append(case)
    return paid, tuple(passed), tuple(log)


def compare(rows):
    for first in (0, 1):
        paid, passed, log = run(rows, first)
        print("AB"[first], "first", paid, "s, accepted", passed,
              "net", 240 * len(passed) - paid, "s, log", log)


def check():
    yes, no = True, False
    pair = ((yes, yes), (yes, no))
    print("Transfer failure")
    compare(pair)
    print("Proof failure")
    compare(((yes, yes), (no, yes)))
    assert [run(pair, k, mandatory=True)[0] for k in (0, 1)] == [270, 270]

    # Same correct client response. The second version follows disclosure.
    def evidence(answer, expected, exposed):
        correct = answer == expected
        transfer = None if exposed else correct
        return correct, transfer

    clean = evidence(7, 7, False)
    exposed = evidence(7, 7, True)
    failed = evidence(6, 7, False)
    assert clean == (True, True)
    assert exposed == (True, None)
    assert failed == (False, False)
    print("Correctness and transfer evidence", clean, exposed, failed)

    x, y = pair + ((no, yes),), pair + ((no, no),)
    assert run(x, 0) == run(y, 0)
    assert run(y, 1)[0] == 285 < run(x, 0)[0] == 330 < run(x, 1)[0] == 345
    print("Identical A-first records, B-first costs", run(x, 1)[0], run(y, 1)[0])

    payments = [(run(w, 0)[0], run(w, 1)[0]) for w in (x, y)]
    worst = tuple(max(p[k] for p in payments) for k in (0, 1))
    regret = tuple(max(p[k] - min(p) for p in payments) for k in (0, 1))
    assert worst == (330, 345) and regret == (45, 15)
    print("A-first and B-first worst costs", worst, "worst regrets", regret)

    # Exhaustive finite cross-check of the algebra against direct execution.
    tested = 0
    for n in range(5):
        for rows in product(tuple(product((yes, no), repeat=2)), repeat=n):
            fa = sum(not a for a, _ in rows)
            fb = sum(not b for _, b in rows)
            eligible = tuple(i for i, row in enumerate(rows) if all(row))
            for a, b in product(range(1, 5), repeat=2):
                ab, ba = (run(rows, k, (a, b)) for k in (0, 1))
                assert ab[1] == ba[1] == eligible
                assert (ab[0] <= ba[0]) == (fa * b >= fb * a)
                lower = sum(r[1] is False for r in ab[2])
                assert lower <= fb <= lower + fa
                tested += 1
    print(tested, "workload and cost combinations passed")


if __name__ == "__main__":
    check()
