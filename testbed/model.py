"""Finite coverage kernels preserved from the retired implementation study."""

from itertools import product


def direct(trace, demands):
    """Conjunction on one witness row, counting each row considered."""
    probes = 0
    for key in demands:
        for row in trace:
            probes += 1
            if row == key:
                break
        else:
            return False, probes
    return True, probes


def subtract(trace, demands):
    missing = set(demands)
    scanned = 0
    for row in trace:
        missing.discard(row)
        scanned += 1
        if not missing:
            break
    return not missing, scanned


def check_small_kernels():
    count = 0
    keys = [(0, 0), (0, 1), (1, 0)]
    records = keys + [(1, 1)]
    for n in range(1, 6):
        for trace in product(records, repeat=n):
            for m in range(1, 4):
                for demands in product(keys, repeat=m):
                    raw = direct(trace, demands)[0]
                    batch = subtract(trace, demands)[0]
                    assert raw == batch == (set(demands) <= set(trace))
                    count += 1
    print(count, "small kernel checks")


if __name__ == "__main__":
    check_small_kernels()
