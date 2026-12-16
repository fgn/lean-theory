"""Build reproducible local archives without scratch, external tools or checkouts."""

import hashlib
import stat
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
FOLDERS = (
    "skills",
    "scripts",
    "evals",
    "testbed",
    "planner",
    "tests",
    "formal",
    "research",
    "experiments",
    "evidence",
    "publication/jaro/cards",
)
DOCS = (
    "README.md",
    "CONTRIBUTING.md",
    "REPORT.md",
    "Makefile",
    ".gitignore",
    "docs/research-brief.md",
    "docs/figures/prompt.svg",
    "docs/figures/study.svg",
    "publication/site/assets/bird-and-frog.png",
    "publication/jaro/share.md",
)


def files():
    for name in DOCS:
        yield ROOT / name
    for folder in FOLDERS:
        for path in sorted((ROOT / folder).rglob("*")):
            rel = path.relative_to(ROOT)
            if (
                any(p.startswith((".", "check.")) for p in rel.parts[:-1])
                or "__pycache__" in rel.parts
            ):
                continue
            if path.is_symlink():
                raise ValueError(f"unexpected link in {rel}")
            if (
                path.is_file()
                and not path.name.startswith(".")
                and path.suffix
                not in {".olean", ".ilean", ".pyc", ".pyo", ".o", ".temp", ".so"}
            ):
                yield path


def archive(name, base, sources):
    target = OUT / name
    temp = target.with_suffix(".tmp")
    with ZipFile(temp, "w") as z:
        for path in [ROOT / "LICENSE", *sorted(sources)]:
            info = ZipInfo(
                path.name if path == ROOT / "LICENSE" else path.relative_to(base).as_posix(),
                date_time=(2026, 12, 14, 0, 0, 0),
            )
            info.create_system = 3
            mode = 0o755 if path.suffix == ".sh" else 0o644
            info.external_attr = (stat.S_IFREG | mode) << 16
            z.writestr(
                info, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9
            )
    with ZipFile(temp) as checked:
        if checked.testzip() is not None:
            raise RuntimeError(f"corrupt archive {name}")
        print(f"{name} · {len(checked.namelist())} files · {temp.stat().st_size} bytes")
    temp.replace(target)
    return hashlib.sha256(target.read_bytes()).hexdigest() + "  " + name + "\n"


def main():
    OUT.mkdir(exist_ok=True)
    sources = list(files())
    skills = ROOT / "skills"
    checksums = archive(
        "theory-builder-skills.zip",
        skills,
        [f for f in sources if f.is_relative_to(skills)],
    )
    checksums += archive("theory-builder-evals.zip", ROOT, sources)
    (OUT / "SHA256SUMS").write_text(checksums)


if __name__ == "__main__":
    main()
