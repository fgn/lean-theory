import unittest
from itertools import product

from planner.score import score
from testbed import coverage, model


class VerdictTests(unittest.TestCase):
    MODEL = dict(mode="safety", has_deadlock_check=True, has_postcondition=False)
    RUN = dict(cut=None, rc=0, wall_ns=10, rss_kib=1)
    SAFE = """scope: user_invariants=6 obligations=0 deadlock=true temporal=false
verdict: SAFE (native, 2020 exact states, 4040 generated)
result: status=SAFE state-count=exact
"""

    def verdict(self, text, **run):
        return score({**self.RUN, **run}, self.MODEL, text)

    def test_completion_first(self):
        self.assertTrue(self.verdict(self.SAFE)["closed"])
        for fields, category in [
            ({"rc": -6}, "SIGNAL"),
            ({"rc": 1}, "ERROR"),
            ({"rc": 124}, "WALL_BUDGET"),
            ({"cut": "memory_budget"}, "MEMORY_BUDGET"),
        ]:
            found = self.verdict(self.SAFE, **fields)
            self.assertEqual(found["category"], category)
            self.assertFalse(found["closed"])

    def test_scope_and_ambiguity(self):
        for text, category in [
            (self.SAFE + self.SAFE, "AMBIGUOUS"),
            (self.SAFE.replace("deadlock=true", "deadlock=false"), "DEADLOCK_SCOPE"),
            (self.SAFE.replace("temporal=false", "temporal=true"), "TEMPORAL_SCOPE"),
            (self.SAFE.replace("state-count=exact", "state-count=incomplete"), "ERROR"),
        ]:
            found = self.verdict(text)
            self.assertEqual(found["category"], category)
            self.assertFalse(found["closed"])

    def test_negative_needs_replay_and_property(self):
        bad = self.SAFE.replace(
            "SAFE (native, 2020 exact states, 4040 generated)",
            "VIOLATION of `Coverage` (0 steps, replay-verified, native)",
        ).replace("status=SAFE state-count=exact", "status=VIOLATION state-count=visited-or-reduced")
        self.assertTrue(self.verdict(bad)["closed"])
        for marker in ["", "not-replay-verified", "replay-verified=false"]:
            self.assertEqual(
                self.verdict(bad.replace("replay-verified", marker))["category"],
                "NO_REPLAY_OR_ID",
            )


class MappingTests(unittest.TestCase):
    DATA = (
        "ImplementationKPrimes == <<1, 3>>\nImplementationMaxESI == 4\n"
        "ImplementationTrace == <<\n[k |-> 1, kPrime |-> 1, esi |-> 0, isi |-> 0]\n>>\n====\n"
    )

    def test_data_format(self):
        primes, maximum, records = coverage.parse(self.DATA)
        self.assertEqual(primes, [1, 3])
        self.assertEqual(records, [(1, 1, 0, 0)])
        self.assertTrue(coverage.valid(records[0], primes, maximum))
        self.assertFalse(coverage.valid((1, 1, 2, 3), primes, maximum))
        self.assertFalse(coverage.valid((1, 3, 2, 4), primes, maximum))
        self.assertIn((2, 3, 2, 3), list(coverage.requests(primes, maximum)))
        for malformed in [
            self.DATA + "extra",
            self.DATA.replace("1, 3", "3, 1"),
            self.DATA.replace("esi", "es"),
            self.DATA.replace("== 4", "== 2"),
        ]:
            with self.assertRaises(ValueError):
                coverage.parse(malformed)

    def test_witness(self):
        self.assertEqual(
            coverage.forward([2, 4, 1, 2], [1, 1, 2]), ([3, None, 1, 3], 10)
        )
        self.assertEqual(
            coverage.inverted([2, 4, 1, 2], [1, 1, 2]), ([3, None, 1, 3], 2)
        )
        for size in range(5):
            for rows in product([1, 2, 3], repeat=size):
                self.assertEqual(
                    coverage.forward([2, 4, 1, 2], list(rows))[0],
                    coverage.inverted([2, 4, 1, 2], rows)[0],
                )

    def test_coverage_kernels(self):
        model.check_small_kernels()
