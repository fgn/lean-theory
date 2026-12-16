import json
import shutil
import tempfile
import unittest
from itertools import product
from pathlib import Path

from evals import calibrate, demo, harness, oracles, review
from evals.cards import CARDS
from evals.fixtures import instances

ROOT = Path(__file__).resolve().parents[1]


class Harness(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.public = self.root / "api"
        self.public.mkdir()
        (self.public / "A.md").write_text("public")
        self.notes = self.root / "notes.md"
        self.notes.write_text("hidden rationale")
        self.frozen = self.root / "frozen"
        self.out = self.root / "user"
        self.answers = self.root / "answers.jsonl"

    def prepare(self):
        stamp = harness.freeze("release", self.public, self.notes, self.frozen)
        self.assertEqual(stamp, harness.packet(self.frozen, "use", 20, 5, self.out))
        self.rows = [
            json.loads(line)
            for line in (self.out / "inputs.jsonl").read_text().splitlines()
        ]
        self.expected = [
            dict(id=r["id"], answer=oracles.release(r["input"], False))
            for r in self.rows
        ]
        self.answers.write_text("".join(json.dumps(r) + "\n" for r in self.expected))
        return stamp

    def grade(self):
        return harness.grade(self.frozen, self.out, self.answers)

    def test_packets_separate_questions(self):
        for name, card in CARDS.items():
            author = self.root / name
            harness.author(name, author)
            self.assertEqual(
                {p.name for p in author.iterdir()}, {"Problem.md", "Return.md"}
            )
            self.assertNotIn(card.change, (author / "Problem.md").read_text())
            dst = self.root / (name + "-api")
            harness.freeze(name, self.public, self.notes, dst)
            for phase in ("use", "extension"):
                packet = self.root / (name + "-" + phase)
                harness.packet(dst, phase, 41, 12, packet)
                task = (packet / "Task.md").read_text()
                self.assertEqual(card.change in task, phase == "extension")
                self.assertNotIn(card.wrong_turn, task)
                self.assertNotIn("hidden rationale", str(harness.read_tree(packet)))
                self.assertNotIn(
                    "answer",
                    json.loads((packet / "inputs.jsonl").read_text().splitlines()[0]),
                )

    def test_matching_order_independent(self):
        stamp = self.prepare()
        self.answers.write_text(
            "".join(json.dumps(r) + "\n" for r in reversed(self.expected))
        )
        result = self.grade()
        self.assertEqual(stamp, result["freeze"])
        self.assertTrue(result["all_passed"])
        self.assertEqual(len(self.rows), result["total"])

    def test_partial_and_typed_answers(self):
        self.prepare()
        self.answers.write_text("")
        result = self.grade()
        self.assertFalse(result["all_passed"])
        self.assertEqual(len(self.rows), len(result["missing"]))
        self.answers.write_text(json.dumps(self.expected[0] | {"answer": 0}))
        self.assertEqual([self.rows[0]["id"]], self.grade()["wrong"])

    def test_corrupt_rows(self):
        self.prepare()
        for data in [
            "null",
            '{"id":null,"answer":1}',
            '{"id":"a","answer":false}',
            '{"id":"a","answer":1,"answer":2}',
            "[]",
            "not-json",
            '{"id":4}',
            json.dumps(self.expected[0]) + "\n" + json.dumps(self.expected[0]),
            json.dumps(self.expected[0] | {"note": "extra"}),
        ]:
            self.answers.write_text(data)
            with self.assertRaises(ValueError):
                self.grade()
        for data in ["NaN", '{"x":0,"x":1}', "1e1000", "Infinity"]:
            with self.assertRaises(ValueError):
                harness.strict_load(data)

    def test_binding_and_tamper(self):
        self.prepare()
        for dest in [
            self.out / "Task.md",
            self.out / "receipt.json",
            self.out / "inputs.jsonl",
            self.out / "interface/A.md",
            self.frozen / "public/A.md",
            self.frozen / "notes.md",
        ]:
            old = dest.read_bytes()
            dest.write_bytes(old + b" ")
            with self.assertRaises(ValueError):
                self.grade()
            dest.write_bytes(old)
        other = self.root / "extension"
        harness.packet(self.frozen, "extension", 20, 5, other)
        with self.assertRaises(ValueError):
            harness.grade(self.frozen, other, self.answers)
        (self.out / "interface/inserted").write_text("extra")
        with self.assertRaises(ValueError):
            self.grade()

    def test_archive_boundaries(self):
        with self.assertRaises(ValueError):
            harness.freeze("release", self.public, self.public / "A.md", self.frozen)
        with self.assertRaises(ValueError):
            harness.freeze("release", self.public, self.notes, self.public / "archive")
        (self.public / "link").symlink_to(self.notes)
        with self.assertRaises(ValueError):
            harness.freeze("release", self.public, self.notes, self.frozen)
        (self.public / "link").unlink()
        self.prepare()
        with self.assertRaises(FileExistsError):
            harness.packet(self.frozen, "extension", 30, 10, self.out)
        with self.assertRaises(ValueError):
            harness.packet(self.frozen, "extension", 30, 10, self.frozen / "export")

    def test_demo_and_review(self):
        reports = demo.run(self.root / "demo")
        self.assertTrue(reports["use"]["all_passed"])
        self.assertFalse(reports["extension"]["all_passed"])
        original = ROOT / "experiments/intervals"
        expected = json.loads((ROOT / "evidence/intervals.json").read_text())
        self.assertEqual(review.review(original / "review.json"), expected)
        shutil.copytree(original, self.root / "study")
        p = self.root / "study/review.json"
        bad = json.loads(p.read_text())
        bad["findings"]["law"]["artifacts"] = ["../notes.md"]
        p.write_text(json.dumps(bad))
        with self.assertRaises(ValueError):
            review.review(p)


class Controls(unittest.TestCase):
    def test_calibration_without_random(self):
        report = calibrate.run(123, 0)
        self.assertTrue(report["passed"])
        self.assertEqual(len(report["results"]), 2 * len(CARDS))

    def test_calibration_record(self):
        for name in ("calibration", "calibration-extra"):
            data = json.loads((ROOT / "evidence" / (name + ".json")).read_text())
            self.assertEqual(data, calibrate.run(data["seed"], data["samples"]))

    def test_seed_and_id_stability(self):
        for case in CARDS:
            for changed in (False, True):
                inputs = list(instances(case, changed, 4, 50))
                ids = list(harness.rows(case, changed, 4, 50))
                self.assertEqual([r["input"] for r in ids], inputs)
                self.assertEqual(list(harness.rows(case, changed, 4, 50)), ids)
                self.assertNotEqual(list(instances(case, changed, 5, 50)), inputs)
                self.assertEqual(len(ids), len({r["id"] for r in ids}))
                self.assertEqual(len(ids), len({harness.canonical(x) for x in inputs}))

    def test_all_future_profiles(self):
        histories = list(oracles.subsets(oracles.EVENTS))
        self.assertEqual(len(set(map(calibrate.profile, histories))), 7)
        for x, y in product(histories, repeat=2):
            self.assertEqual(
                oracles.delivery(dict(events=x, other=y), True),
                calibrate.profile(x) == calibrate.profile(y),
            )

    def test_known_answers(self):
        examples = [
            ("delivery", False, dict(events=["refuted"]), "waiting"),
            ("delivery", True, dict(events=["validated"], other=[]), False),
            ("updates", True, dict(n=2, acks=[1, 1, 0]), [False, False, False, True]),
            ("arithmetic", False, dict(take=True, op="div", a=-7, b=3), -3),
            ("arithmetic", False, dict(take=True, op="mod", a=1, b=-1), "undefined"),
            (
                "arithmetic",
                False,
                dict(take=False, op="mod", a=0, b=0, fallback=42),
                42,
            ),
            (
                "coverage",
                True,
                dict(need=[[2], [1], [2], [3]], records=[[1], [1], [2]]),
                [3, 1, 3, None],
            ),
            (
                "preparation",
                True,
                dict(
                    ops=[[0, 3, 0, 1], [0, 2, 0, 1], [0, 2, 0, 1]],
                    sizes=[2, 1, 1],
                    slots=2,
                ),
                3,
            ),
            (
                "fairness",
                False,
                dict(kind="weak", stem=[], loop=[[False, False], [True, False]]),
                True,
            ),
            (
                "fairness",
                False,
                dict(
                    kind="strong",
                    stem=[[True, True]],
                    loop=[[False, False], [True, False]],
                ),
                False,
            ),
            (
                "quotient",
                True,
                dict(edges=[[1, 2], [], [3], []], bad=[3], view=[0, 1, 1, 2]),
                [4, 3, 2],
            ),
            (
                "spill",
                True,
                dict(edges=[[2, 1], [3], [3], []], bad=[3], handoff=2, buckets=[0] * 4),
                [0, 1, 3],
            ),
            (
                "certificate",
                True,
                dict(
                    request="A",
                    binding="A",
                    edges=[[], []],
                    initial=[0],
                    bad=[1],
                    region=[0, 1],
                ),
                [False, True],
            ),
            ("intervals", True, dict(jobs=[[1, 2, 0], [1, 2, 0], [2, 3, 0]]), [0, 6]),
        ]
        for name, change, x, y in examples:
            self.assertEqual(oracles.ORACLES[name](x, change), y)
            self.assertEqual(calibrate.control(name, x, change), y)
