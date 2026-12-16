#!/usr/bin/env python3
"""Single-coordinator notebook. Tracks copies of evidence, never executes them."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import tempfile
from pathlib import Path

KINDS = (
    "questions",
    "baseline",
    "failure",
    "law",
    "client",
    "review",
    "synthesis",
    "open",
)
STAGES = ("use", "transfer", "change", "final")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def checksum(path):
    require(path.is_file() and not path.is_symlink(), f"expected regular file: {path}")
    with path.open("rb") as f:
        h = hashlib.sha256()
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def inventory(folder):
    require(
        folder.is_dir() and not folder.is_symlink(), f"expected directory: {folder}"
    )
    files = {}
    for p in sorted(folder.rglob("*")):
        require(not p.is_symlink(), f"no links in submissions: {p}")
        if not p.is_dir():
            files[p.relative_to(folder).as_posix()] = checksum(p)
    require(
        files and any((folder / f).stat().st_size for f in files),
        f"empty directory: {folder}",
    )
    return files


def copy_item(src, dest):
    require(not dest.exists() and not dest.is_symlink(), f"destination exists: {dest}")
    if src.is_dir():
        require(
            not dest.resolve().is_relative_to(src.resolve()), "cannot copy into itself"
        )
        expected = inventory(src)
        shutil.copytree(src, dest)
        require(inventory(dest) == expected, "source changed during copy")
    else:
        expected = checksum(src)
        require(src.stat().st_size, f"empty record: {src}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        require(checksum(dest) == expected, "source changed during copy")
    return expected


def save(root, data):
    with tempfile.NamedTemporaryFile("w", dir=root, delete=False) as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    os.replace(f.name, root / "manifest.json")


def load(root):
    data = json.loads((root / "manifest.json").read_text())
    require(data["schema"] == 1, "unknown notebook format")
    # Accept earlier one-incumbent notebooks without changing their evidence.
    data.setdefault("incumbents", [data["incumbent"]] if data["incumbent"] else [])
    for rel, expected in data["files"].items():
        p = root / rel
        require(p.resolve().is_relative_to(root.resolve()), "path outside notebook")
        actual = inventory(p) if isinstance(expected, dict) else checksum(p)
        require(actual == expected, f"archived evidence changed: {rel}")
    return data


def store(root, data, src, rel):
    require(rel not in data["files"], f"already recorded: {rel}")
    data["files"][rel] = copy_item(src, root / rel)


def summary(d):
    return dict(
        requested_generations=d["total"],
        completed=len(d["decisions"]),
        builders=d["builders"],
        incumbent=d["incumbent"],
        incumbents=d["incumbents"],
        sealed=d["sealed"],
        evidence=list(d["files"]),
        decisions=d["decisions"],
    )


def entry_path(data, base, entry):
    if entry in data["sealed"]:
        return f"{base}/public/{entry}"
    previous = data["incumbents"]
    if entry == "incumbent":
        require(
            len(previous) == 1,
            "need a single incumbent, use incumbent:1, incumbent:2 etc. for alternatives",
        )
        return previous[0]
    if entry.startswith("incumbent:"):
        index = int(entry.split(":", 1)[1])
        require(1 <= index <= len(previous), "incumbent index out of range")
        return previous[index - 1]
    raise ValueError(f"entry is not frozen: {entry}")


def apply(a):
    root = a.root
    if a.cmd == "init":
        require(
            a.builders > 0 and a.evolutions >= 0,
            "positive builders and nonnegative evolutions required",
        )
        require(a.contract.is_file(), "contract must be one file")
        checksum(a.contract)
        require(a.contract.stat().st_size, "empty contract")
        root.mkdir(parents=True, exist_ok=False)
        d = dict(
            schema=1,
            total=a.evolutions + 1,
            builders=a.builders,
            incumbent=None,
            incumbents=[],
            files={},
            decisions=[],
            sealed=[],
        )
        store(root, d, a.contract, "contract.md")
    else:
        d = load(root)
        g = len(d["decisions"])
        base = f"g{g:02d}"
        if a.cmd == "status":
            return summary(d)
        if a.cmd == "extend":
            require(a.count > 0, "add at least one generation")
            d["total"] += a.count
        else:
            require(
                g < d["total"],
                "all requested generations closed, use extend to continue",
            )
        if a.cmd == "reserve":
            require(not d["sealed"], "reserve before seeing candidates")
            require(a.file.is_file(), "supply just the exercise, without its answer")
            store(root, d, a.file, f"{base}/reserved/{a.stage}.md")
        if a.cmd == "seal":
            require(a.public.is_dir(), "use a dedicated public directory")
            require(
                a.entry == "fusion"
                or a.entry in {str(i + 1) for i in range(d["builders"])},
                "entry must be a numbered builder or fusion",
            )
            store(root, d, a.public, f"{base}/public/{a.entry}")
            d["sealed"].append(a.entry)
        if a.cmd == "packet":
            path = entry_path(d, base, a.entry)
            task = f"{base}/reserved/{a.stage}.md"
            require(task in d["files"], "no such reserved task")
            require(
                not a.out.resolve().is_relative_to(root.resolve()),
                "export outside the notebook",
            )
            a.out.mkdir(parents=True, exist_ok=False)
            copy_item(root / "contract.md", a.out / "Contract.md")
            copy_item(root / path, a.out / "interface")
            copy_item(root / task, a.out / "Task.md")
            return dict(packet=str(a.out), interface=path, task=task)
        if a.cmd == "note":
            ext = "" if a.file.is_dir() else a.file.suffix
            rel = f"{base}/evidence/{len(d['files']):04d}-{a.kind}{ext}"
            store(root, d, a.file, rel)
        if a.cmd == "close":
            require(a.decision.is_file(), "supply a decision record")
            require(
                any(path.startswith(f"{base}/") for path in d["files"]),
                "untouched generation, record a note for any missing attempts before closing",
            )
            choices = []
            for entry in a.keep:
                if entry == "previous":
                    choices.extend(d["incumbents"])
                elif entry == "none":
                    require(len(a.keep) == 1, "none is exclusive")
                else:
                    choices.append(entry_path(d, base, entry))
            require(len(set(choices)) == len(choices), "duplicate incumbent")
            d["incumbents"] = choices
            d["incumbent"] = choices[0] if len(choices) == 1 else None
            rel = f"{base}/decision.md"
            store(root, d, a.decision, rel)
            d["decisions"].append(
                dict(
                    record=rel,
                    sealed=d["sealed"],
                    incumbent=d["incumbent"],
                    incumbents=choices,
                )
            )
            d["sealed"] = []
    save(root, d)
    return summary(d)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="cmd", required=True)
    for name in (
        "init",
        "status",
        "extend",
        "reserve",
        "note",
        "seal",
        "packet",
        "close",
    ):
        p = cmds.add_parser(name)
        p.add_argument("root", type=Path)
        if name == "init":
            p.add_argument("--contract", type=Path, required=True)
            p.add_argument("--builders", type=int, default=4)
            p.add_argument("--evolutions", type=int, default=0)
        if name == "extend":
            p.add_argument("count", type=int)
        if name in {"reserve", "packet"}:
            p.add_argument("--stage", choices=STAGES, required=True)
        if name in {"reserve", "note"}:
            p.add_argument("--file", type=Path, required=True)
        if name == "note":
            p.add_argument("--kind", choices=KINDS, required=True)
        if name in {"seal", "packet"}:
            p.add_argument("--entry", required=True)
        if name == "seal":
            p.add_argument("--public", type=Path, required=True)
        if name == "packet":
            p.add_argument("--out", type=Path, required=True)
        if name == "close":
            p.add_argument("--decision", type=Path, required=True)
            p.add_argument(
                "--keep",
                required=True,
                action="append",
                help="repeat for incomparable alternatives",
            )
    try:
        print(json.dumps(apply(parser.parse_args()), indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
