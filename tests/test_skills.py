import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from skills import install

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
HELPERS = SKILLS / "theory-builder/scripts"
STUDY = HELPERS / "study.py"
spec = importlib.util.spec_from_file_location("audit", HELPERS / "audit.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class Skills(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "book"
        self.text = self.root / "input.md"
        self.text.write_text("test body")
        self.api = self.root / "public"
        self.api.mkdir()
        (self.api / "signature.md").write_text("law")

    def cmd(self, command, *args, ok=True):
        p = subprocess.run(
            [sys.executable, STUDY, command, self.out, *args],
            check=False,
            text=True,
            capture_output=True,
        )
        self.assertEqual(p.returncode, 0 if ok else 2, p.stdout + p.stderr)
        if ok:
            return json.loads(p.stdout)

    def test_empty_codex_home(self):
        subprocess.run(
            [sys.executable, SKILLS / "install.py"],
            cwd=self.root,
            env={**os.environ, "HOME": str(self.root), "CODEX_HOME": ""},
            capture_output=True,
            check=True,
        )
        self.assertTrue((self.root / ".codex/skills/theory-builder/SKILL.md").is_file())
        self.assertFalse((self.root / "skills").exists())

    def test_isolated_copy(self):
        copy = self.root / "skills"
        install.install(copy)
        self.assertEqual({p.name for p in copy.iterdir()}, set(install.NAMES))
        for name in install.NAMES:
            d = copy / name
            self.assertTrue(
                (d / "SKILL.md").read_text().startswith(f"---\nname: {name}\n")
            )
            self.assertIn("short_description:", (d / "agents/openai.yaml").read_text())
            for p in d.rglob("*.md"):
                for link in re.findall(r"\]\(([^ )]+)\)", p.read_text()):
                    if not link.startswith(("https://", "http://", "#")):
                        self.assertTrue(
                            (p.parent / link.split("#")[0]).is_file(), (p, link)
                        )
        with self.assertRaises(ValueError):
            install.install(copy)
        linked = self.root / "linked"
        install.install(linked, True)
        install.install(linked, True)
        with self.assertRaises(ValueError):
            install.install(linked)
        self.assertTrue((linked / "theory-builder").is_symlink())

    def test_rejects_bad_audits(self):
        clean = "'M.out' does not depend on any axioms"
        kernel = "'M.out' depends on axioms: [propext, Quot.sound]"
        audit.inspect(clean, ["M.out"], set())
        audit.inspect(kernel, ["M.out"], audit.STANDARD)
        for report in [
            "",
            clean + "\n" + clean,
            "'M.out' depends on axioms: [sorryAx]",
            "'M.out' depends on axioms: [M.assumption]",
            clean.replace("M.out", "M.other"),
        ]:
            with self.assertRaises(ValueError):
                audit.inspect(report, ["M.out"], audit.STANDARD)
        with self.assertRaises(ValueError):
            audit.inspect(kernel, ["M.out"], set())

    def test_transfer_is_separate(self):
        self.cmd("init", "--contract", self.text)
        for stage in ("use", "transfer", "change", "final"):
            self.text.write_text(stage)
            self.cmd("reserve", "--stage", stage, "--file", self.text)
        self.cmd("seal", "--entry", "1", "--public", self.api)
        before = self.cmd("status")
        for stage in ("use", "transfer", "change", "final"):
            dest = self.root / stage
            args = ("packet", "--entry", "1", "--stage", stage, "--out", dest)
            record = self.cmd(*args)
            self.assertEqual((dest / "Task.md").read_text(), stage)
            self.assertEqual(record["task"], f"g00/reserved/{stage}.md")
            self.cmd(*args, ok=False)
        self.assertEqual(before, self.cmd("status"))

    def test_full_round(self):
        self.cmd(
            "init",
            "--contract",
            self.text,
            "--builders",
            "1",
            "--evolutions",
            "-1",
            ok=False,
        )
        self.assertFalse(self.out.exists())
        self.cmd(
            "init", "--contract", self.text, "--builders", "1", "--evolutions", "1"
        )
        self.cmd("reserve", "--stage", "use", "--file", self.text)
        self.cmd("note", "--kind", "baseline", "--file", self.text)
        self.cmd(
            "packet",
            "--entry",
            "1",
            "--stage",
            "use",
            "--out",
            self.root / "first",
            ok=False,
        )
        self.cmd("seal", "--entry", "2", "--public", self.api, ok=False)
        self.cmd("seal", "--entry", "1", "--public", self.api)
        self.cmd("seal", "--entry", "1", "--public", self.api, ok=False)
        self.cmd("reserve", "--stage", "change", "--file", self.text, ok=False)
        self.cmd(
            "packet",
            "--entry",
            "1",
            "--stage",
            "use",
            "--out",
            self.out / "inner",
            ok=False,
        )
        self.cmd(
            "packet", "--entry", "1", "--stage", "use", "--out", self.root / "first"
        )
        self.assertEqual(
            {p.name for p in (self.root / "first").iterdir()},
            {"interface", "Task.md", "Contract.md"},
        )
        self.cmd("seal", "--entry", "fusion", "--public", self.api)
        report = self.cmd(
            "close", "--keep", "1", "--keep", "fusion", "--decision", self.text
        )
        self.assertEqual((report["completed"], report["requested_generations"]), (1, 2))
        self.assertIsNone(report["incumbent"])
        self.assertEqual(len(report["incumbents"]), 2)
        self.cmd("reserve", "--stage", "use", "--file", self.text)
        self.cmd(
            "packet",
            "--entry",
            "incumbent",
            "--stage",
            "use",
            "--out",
            self.root / "bad",
            ok=False,
        )
        self.cmd(
            "packet",
            "--entry",
            "incumbent:2",
            "--stage",
            "use",
            "--out",
            self.root / "second",
        )
        self.cmd("close", "--keep", "incumbent:2", "--decision", self.text)
        self.cmd("close", "--keep", "previous", "--decision", self.text, ok=False)
        extended = self.cmd("extend", "1")
        self.assertEqual(extended["requested_generations"], 3)
        self.assertEqual(extended["incumbent"], "g00/public/fusion")
        self.cmd("close", "--keep", "previous", "--decision", self.text, ok=False)
        self.assertEqual(self.cmd("status"), extended)
        self.cmd("note", "--kind", "failure", "--file", self.text)
        done = self.cmd("close", "--keep", "previous", "--decision", self.text)
        self.assertEqual(done["completed"], 3)
        self.assertEqual(done["incumbent"], extended["incumbent"])

    def test_drift(self):
        self.cmd("init", "--contract", self.text)
        self.cmd("seal", "--entry", "1", "--public", self.api)
        sig = self.out / "g00/public/1/signature.md"
        sig.write_text("altered")
        self.cmd("status", ok=False)
        sig.write_text("law")
        self.cmd("status")
        (sig.parent / "b.md").write_text("extra")
        self.cmd("status", ok=False)

    def test_empty_and_linked_submissions(self):
        self.cmd("init", "--contract", self.text)
        self.cmd("close", "--keep", "missing", "--decision", self.text, ok=False)
        sig = self.api / "signature.md"
        sig.write_text("")
        self.cmd("seal", "--entry", "1", "--public", self.api, ok=False)
        sig.unlink()
        sig.symlink_to(self.text)
        self.cmd("seal", "--entry", "1", "--public", self.api, ok=False)
