"""Frozen combined matching interface and independent flag-array checks."""
import random


def combo(a, b, r):
    if not isinstance(a, bytes) or not isinstance(b, bytes):
        raise TypeError('inputs must be bytes')
    if len(a) > len(b) or r < 0:
        raise ValueError('require len(a) <= len(b) and r >= 0')
    ai, bj = [], []
    if len(b) <= 64:
        masks = {}
        for j, value in enumerate(b):
            masks[value] = masks.get(value, 0) | (1 << j)
        selected = 0
        window = (1 << min(r + 1, len(b))) - 1
        for base in range(0, len(a), 4):
            for i in range(base, min(base + 4, len(a))):
                available = masks.get(a[i], 0) & window & ~selected
                if available:
                    bit = available & -available
                    selected |= bit
                    ai.append(i)
                    bj.append(bit.bit_length() - 1)
                window = (window << 1) | int(i < r)
    else:
        cursors = [0] * 256
        for i, value in enumerate(a):
            j = max(cursors[value], i - r)
            end = min(len(b), i + r + 1)
            while j < end and b[j] != value:
                j += 1
            if j < end:
                ai.append(i)
                bj.append(j)
                cursors[value] = j + 1
            else:
                cursors[value] = end
    left = [a[i] for i in ai]
    right = [b[j] for j in sorted(bj)]
    return len(ai), sum(x != y for x, y in zip(left, right)) // 2


def oracle(a, b, r):
    af, bf = [False] * len(a), [False] * len(b)
    for i, value in enumerate(a):
        for j in range(max(0, i - r), min(len(b), i + r + 1)):
            if not bf[j] and value == b[j]:
                af[i] = bf[j] = True
                break
    left = [v for i, v in enumerate(a) if af[i]]
    right = [v for j, v in enumerate(b) if bf[j]]
    return sum(af), sum(x != y for x, y in zip(left, right)) // 2


def failed_search_work(advance):
    """Count scalar comparisons for the repeated-miss example."""
    cursor = checks = 0
    for i in range(64):
        j = max(cursor, i - 32)
        stop = min(128, i + 33)
        checks += stop - j  # All 128 target bytes differ from the query byte.
        if advance:
            cursor = stop
    return checks


def main():
    assert (failed_search_work(False), failed_search_work(True)) == (3632, 96)
    cases = [(b'abab', b'baba', 1),
             (bytes([7] * 4), bytes([0] * 33 + [7] * 4 + [0] * 30), 32)]
    for a, b, r in cases:
        got, want = combo(a, b, r), oracle(a, b, r)
        print('specified', len(a), len(b), r, got, want)
        assert got == want
    rng = random.Random(20261216)
    counts = [0, 0]
    for route in range(2):
        for trial in range(12000):
            n = rng.randrange(65) if route == 0 else rng.randrange(65, 160)
            m = rng.randrange(n + 1)
            alphabet = rng.choice([1, 2, 3, 7, 256])
            a = bytes(rng.randrange(alphabet) for _ in range(m))
            b = bytes(rng.randrange(alphabet) for _ in range(n))
            r = rng.choice([0, 1, 2, 31, 32, 63, 64, n, n + 5])
            got, want = combo(a, b, r), oracle(a, b, r)
            assert got == want, (a, b, r, got, want)
            counts[route] += 1
    print('random passed', counts, 'seed', 20261216)


if __name__ == '__main__':
    main()
