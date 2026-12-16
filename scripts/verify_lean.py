"""Rebuild trusted Lean artifacts in fresh directories and inspect public claims.

This script executes the included Lean sources. It is not a sandbox for submissions.
"""

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "formal"
PILOT = ROOT / "experiments" / "portfolio"
AUDIT = ROOT / "skills" / "theory-builder" / "scripts" / "audit.py"


def run(cwd, args, stdin=None, standalone=False):
    env = os.environ.copy()
    if standalone:
        env["LEAN_PATH"] = str(cwd)
    else:
        env.pop("LEAN_PATH", None)
    result = subprocess.run(
        args,
        cwd=cwd,
        check=False,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        input=stdin,
        text=True,
    )
    if result.returncode or re.search(r"\b(error|warning):", result.stdout):
        raise RuntimeError(f"{args[:6]} failed ({result.returncode})\n{result.stdout}")
    return result.stdout


def declarations(src):
    """Inventory the simple public declarations used in this tree, outside comments."""
    code = re.sub(r"/-.*?-/", "", src.read_text(), flags=re.DOTALL)
    code = re.sub(r"--[^\n]*", "", code)
    if re.search(r"\b(sorry|admit|axiom|unsafe|native_decide|partial)\b", code):
        raise ValueError(f"review required in {src}")
    stack, names = [], []
    for line in code.splitlines():
        if line.startswith("namespace "):
            stack.append(line.split()[1])
        elif line.startswith("end ") and stack and stack[-1] == line.split()[1]:
            stack.pop()
        match = re.match(r"^(?:@\[[^]]+\] )?(?:theorem|lemma)\s+(\S+)", line)
        if match:
            names.append(".".join(stack + [match[1]]))
    return names


def compile_one(folder, module):
    source = folder / f"{module}.lean"
    names = declarations(source)
    run(folder, ["lean", "-o", f"{module}.olean", source.name], standalone=True)
    return names


def audit(folder, modules, names):
    if not names:
        raise ValueError(f"no claims in {modules}")
    args = [sys.executable, AUDIT]
    for m in modules:
        args += ["--module", m]
    return run(folder, args + names, standalone=True)


def formal(folder, replay):
    work = folder / "formal"
    shutil.copytree(
        LAB,
        work,
        ignore=shutil.ignore_patterns(".lake", "*.olean", "*.ilean", "*.c", "*.o"),
    )
    sources = sorted((work / "TheoryLab").glob("*.lean"))
    names = sorted(n for s in sources for n in declarations(s))
    if names != sorted((work / "claims.txt").read_text().splitlines()):
        raise ValueError("update formal/claims.txt to match public theorem inventory")
    version = run(work, ["lean", "--version"])
    if "version 4.36.0," not in version:
        raise ValueError(f"wrong Lean version: {version}")
    run(work, ["lake", "build"])
    run(work, ["lake", "env", "lean", "ScalarClient.lean"])
    run(work, ["lake", "env", "lean", "CoverageClient.lean"])
    report = run(
        work,
        [
            sys.executable,
            AUDIT,
            "--lake",
            "--module",
            "TheoryLab",
            "--file",
            "claims.txt",
        ],
    )
    print(report.splitlines()[-1], flush=True)
    evidence = {"axioms.txt": report}
    if replay:
        print("Checking the built library in a fresh kernel environment", flush=True)
        log = run(work, ["lake", "env", "leanchecker", "-v", "--fresh", "TheoryLab"])
        evidence["kernel.log"] = log + "exit code 0\n"
    return evidence


def prose(folder):
    folder.mkdir()
    blocks = 0
    reports = []
    for path in sorted((ROOT / "research").glob("*.md")):
        for delimiter, code in re.findall(
            r"^(```|~~~)lean\n(.*?)^\1\s*$", path.read_text(), re.MULTILINE | re.DOTALL
        ):
            blocks += 1
            module = f"Example{blocks}"
            file = folder / f"{module}.lean"
            file.write_text(code)
            names = compile_one(folder, module)
            reports.append(path.name + "\n" + audit(folder, [module], names))
    if blocks < 3:
        raise ValueError("missing research examples")
    print(f"Compiled and audited {blocks} Lean examples from Markdown", flush=True)
    return {"research-axioms.txt": "\n".join(reports)}


def manifest(path):
    for line in path.read_text().splitlines():
        digest, rel = line.split(maxsplit=1)
        if hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() != digest:
            raise ValueError(f"contract drift: {rel}")


def portfolio(folder):
    manifest(PILOT / "precommit.sha256")
    manifest(PILOT / "reserve.sha256")
    reports = []
    ids = ["1", "2", "3", "4", "fusion"]
    for entry in ids:
        trial = PILOT / "submissions" / entry
        work = folder / entry
        work.mkdir()
        sources = [
            PILOT / "contract" / "Domain.lean",
            trial / "Candidate.lean",
            trial / "client" / "Client.lean",
        ]
        if entry != "fusion":
            sources.append(trial / "client" / "Change.lean")
        if entry == "4":
            sources.append(PILOT / "addendum" / "Receipt.lean")
        names, modules = [], []
        for source in sources:
            shutil.copyfile(source, work / source.name)
            names += compile_one(work, source.stem)
            modules.append(source.stem)
            if source.stem == "Candidate":
                # Clients have access to the compiled module, not its source.
                (work / source.name).unlink()
        report = audit(work, modules, names)
        reports.append(f"Entry {entry}\n" + report)
        print(f"Entry {entry} · " + report.splitlines()[-1], flush=True)
    work = folder / "translation"
    work.mkdir()
    for module, source in (
        ("Domain", PILOT / "contract" / "Domain.lean"),
        ("Candidate", PILOT / "submissions" / "fusion" / "Candidate.lean"),
    ):
        shutil.copyfile(source, work / source.name)
        compile_one(work, module)
    for entry in ids[:-1]:
        name = f"Entry{entry}"
        source = (PILOT / "submissions" / entry / "Candidate.lean").read_text()
        (work / f"{name}.lean").write_text(re.sub(r"\bCandidate\b", name, source))
        compile_one(work, name)
    shutil.copyfile(PILOT / "Regression.lean", work / "Regression.lean")
    names = compile_one(work, "Regression")
    report = audit(work, ["Regression"], names)
    print("Translations · " + report.splitlines()[-1])
    reports.append("Crosswalk and regressions\n" + report)
    return {"portfolio-axioms.txt": "\n".join(reports)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--fresh", action="store_true", help="also run leanchecker --fresh on TheoryLab"
    )
    p.add_argument("--save", type=Path, help="write reports into this directory")
    p.add_argument("--only", choices=["lab", "prose", "portfolio"])
    a = p.parse_args()
    reports = {}
    with tempfile.TemporaryDirectory(prefix="theory-builder-") as work:
        root = Path(work)
        # Keep the toolchain selection active even under elan in temporary dirs.
        shutil.copy(LAB / "lean-toolchain", root)
        if a.only in (None, "lab"):
            reports.update(formal(root, a.fresh))
        if a.only in (None, "prose"):
            reports.update(prose(root / "prose"))
        if a.only in (None, "portfolio"):
            reports.update(portfolio(root))
    if a.save:
        a.save.mkdir(exist_ok=True, parents=True)
        for k, v in reports.items():
            (a.save / k).write_text(v)


if __name__ == "__main__":
    main()
