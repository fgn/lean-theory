"""Build the offline document reader from the coordinator's immutable study ZIP."""

from base64 import b64encode
from collections import Counter
import io
import json
import os
from pathlib import PurePosixPath
import posixpath
import re
import subprocess as sp
from urllib.parse import urlsplit, unquote
from zipfile import ZipFile

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from mdit_py_plugins.dollarmath import dollarmath_plugin
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name

from facts import LAB, OUT, PUB, check

DIST = LAB / "dist"
SITE = PUB / "site"
PLATE = "publication/site/assets/bird-and-frog.png"
STUDY = DIST / "theory-builder-evals.zip"
SKILLS = DIST / "theory-builder-skills.zip"
MODULES = OUT / "tools/node_modules"
ROOTS = {
    "research": "Research",
    "experiments": "Experiments",
    "skills": "Skills",
    "formal": "Lean",
    "evidence": "Evidence",
    "evals": "Evaluations",
    "testbed": "Testbed",
    "tests": "Tests",
    "scripts": "Tools",
    "publication": "Film & credits",
}
SPECIAL = {
    "README.md": "Theory Builder · starting guide",
    "REPORT.md": "The research report",
    "docs/research-brief.md": "The original research brief",
    "experiments/portfolio/README.md": "Worker reports and the publication rule",
    "evals/README.md": "Evaluation protocol",
    "evidence/README.md": "Verification scopes",
    "skills/README.md": "Installing the four skills",
}
FORMATTER = HtmlFormatter(nowrap=True, classprefix="tok-")
FONTS = [
    ("Inter", "@fontsource-variable/inter", "Inter Variable", "wght", ["normal"]),
    (
        "Newsreader",
        "@fontsource-variable/newsreader",
        "Newsreader Variable",
        "standard",
        ["normal", "italic"],
    ),
    (
        "JetBrains Mono",
        "@fontsource-variable/jetbrains-mono",
        "JetBrains Mono Variable",
        "wght",
        ["normal"],
    ),
    ("STIX Two Math", "@fontsource/stix-two-math", "STIX Two Math", "400", ["normal"]),
]


def slugify(text):
    return re.sub(r"\s", "-", re.sub(r"[^\w\s\-]", "", text.strip().lower()))


def kind(path):
    name = PurePosixPath(path)
    ext = name.suffix
    return {
        ".md": "Article",
        ".lean": "Lean",
        ".zip": "Archive",
        ".py": "Python",
        ".rs": "Rust",
        ".log": "Log",
        ".json": "JSON",
        ".jsonl": "JSONL",
        ".sh": "Shell",
        ".tsv": "TSV",
        ".toml": "TOML",
        ".yaml": "YAML",
        ".txt": "Text",
    }.get(ext, "Source")


def mathml(equations):
    if not equations:
        return []
    p = sp.run(
        ["node", str(SITE / "math.cjs")],
        input=json.dumps(equations),
        env={**os.environ, "NODE_PATH": str(MODULES)},
        capture_output=True,
        text=True,
        check=True,
    )
    obj = json.loads(p.stdout)
    if obj["failures"]:
        raise ValueError(
            f"{len(obj['failures'])} unsupported math expressions. {obj['failures'][:4]}"
        )
    return obj["output"]


def original():
    with ZipFile(STUDY) as z:
        files = {k: z.read(k) for k in z.namelist() if not k.endswith("/")}
    for k, b in files.items():
        check((LAB / k).read_bytes() == b, f"archived version of {k}")
    files.pop(PLATE)
    check({"README.md", "CONTRIBUTING.md", "LICENSE"} <= files.keys(), "study guides and license")
    return files


def credits():
    files = {}
    for name, pkg, _, _, _ in FONTS:
        files["publication/licenses/" + name.replace(" ", "-") + ".txt"] = (
            MODULES / pkg / "LICENSE"
        ).read_bytes()
    for path in ("Probe.lean", "probe.txt", "site/assets/illustration.md"):
        files["publication/" + path] = (PUB / path).read_bytes()
    files["publication/transcript.md"] = (DIST / "theory-builder-transcript.md").read_bytes()
    files["publication/SHA256SUMS"] = (DIST / "SHA256SUMS").read_bytes()
    return files


def highlighted(s, lexer):
    return highlight(s, get_lexer_by_name(lexer), FORMATTER)


def render(files):
    records = {}
    eq = []
    addresses = []
    external = set()
    bad = []

    def record_math(s, options):
        i = len(eq)
        eq.append((s, options["display_mode"]))
        return f"kaTeXplaceholder{i}endMark"

    parser = (
        MarkdownIt("commonmark", {"html": False, "linkify": True})
        .enable(["table", "linkify", "strikethrough"])
        .use(dollarmath_plugin, renderer=record_math, allow_labels=False, allow_space=False)
    )
    parser.linkify.set({"fuzzy_link": False, "fuzzy_email": False})
    plain = MarkdownIt("commonmark", {"html": False, "linkify": True}).enable(
        ["table", "linkify", "strikethrough"]
    )
    plain.linkify.set({"fuzzy_link": False, "fuzzy_email": False})
    for path, blob in files.items():
        base = PurePosixPath(path)
        if base.suffix == ".png":
            continue
        doc = dict(
            path=path,
            category=ROOTS.get(path.split("/")[0], "Overview"),
            size=len(blob),
            kind=kind(path),
            title=base.name,
            toc=[],
        )
        records[path] = doc
        if base.suffix == ".zip":
            with ZipFile(io.BytesIO(blob)) as archive:
                doc["contents"] = [x.filename for x in archive.infolist()]
            continue
        raw = doc["text"] = blob.decode("utf-8")
        if base.suffix == ".lean":
            doc["html"] = (
                '<pre class="source lean"><code>' + highlighted(raw, "lean4") + "</code></pre>"
            )
            continue
        if base.suffix != ".md":
            continue
        meta = re.match(r"^---\n(.+?)\n---\n+", raw, re.S)
        if meta:
            doc["front"] = meta.group(1)
            raw = raw[meta.end() :]
        # Only the historian chapters use dollar-delimited math. Commands such as
        # $theory-builder, shell variables and file paths are plain text elsewhere.
        parser_for_file = parser if path.startswith("research/") else plain
        # A few displays directly follow prose or a list item. Give the block
        # rule a paragraph boundary without changing the downloadable source.
        if path.startswith("research/"):
            raw = re.sub(r"(?ms)^ {0,3}\$\$.*?\$\$[ \t]*$", r"\n\g<0>\n", raw)
        fragment = BeautifulSoup(parser_for_file.render(raw), "html.parser")
        if path.startswith("research/"):
            residue = fragment.get_text()
            check(
                "$$" not in residue and not re.search(r"\$[^\s0-9/]", residue),
                f"unrendered equation in {path}",
            )
        ids = Counter()
        for heading in fragment.find_all(re.compile(r"^h[1-6]$")):
            text = heading.get_text(strip=False)
            k = slugify(text)
            ith = ids[k]
            ids[k] += 1
            id_ = k if not ith else f"{k}-{ith}"
            heading["id"] = id_
            doc["toc"].append([int(heading.name[1]), text, id_])
        if doc["toc"]:
            doc["title"] = SPECIAL.get(path, doc["toc"][0][1].strip())
        for a in fragment.select("a[href]"):
            href = a["href"]
            url = urlsplit(href)
            if url.scheme in ("http", "https"):
                a["rel"] = "noopener noreferrer"
                a["target"] = "_blank"
                external.add(href)
                continue
            if url.scheme in ("mailto",):
                continue
            if href in ("bird-and-frog.png", PLATE):
                a["href"] = "#download/bird-and-frog.png"
                a["data-download"] = "bird-and-frog.png"
                continue
            target = (
                posixpath.normpath(posixpath.join(str(base.parent), unquote(url.path)))
                if url.path
                else path
            )
            anchor = unquote(url.fragment)
            if target.endswith(".png") and target in files:
                a["href"] = "#download/" + target
                a["data-download"] = target
            elif target in files:
                addresses.append((path, target, anchor))
                a["href"] = "#doc/" + target + ("::" + anchor if anchor else "")
            elif any(s.startswith(target.rstrip("/") + "/") for s in files):
                a["href"] = "#files/" + target.rstrip("/") + "/"
            else:
                bad.append((path, href))
        for table in fragment.find_all("table"):
            table.wrap(
                fragment.new_tag(
                    "div",
                    attrs={
                        "class": "scrolltable",
                        "tabindex": "0",
                        "aria-label": "Scrollable table",
                    },
                )
            )
        for e in fragment.select("pre > code.language-lean, pre > code.language-lean4"):
            syntax = highlighted(e.get_text(), "lean4")
            e.clear()
            e.extend(list(BeautifulSoup(syntax, "html.parser").contents))
            e.parent["class"] = ["lean"]
        for img in fragment.select("img"):
            src = img.get("src", "")
            target = posixpath.normpath(posixpath.join(str(base.parent), unquote(src)))
            if target.endswith(".png") and target in files:
                # The reader uses one embedded copy for display and download.
                del img["src"]
                img["data-image"] = target
            elif target.endswith(".svg") and target in files:
                img["src"] = "data:image/svg+xml;base64," + b64encode(files[target]).decode("ascii")
            else:
                bad.append((path, src))
        doc["html"] = str(fragment)
    for origin, target, anchor in addresses:
        if anchor and anchor not in [h[2] for h in records[target]["toc"]]:
            bad.append((origin, target, anchor))
    if bad:
        raise ValueError(f"{len(bad)} unresolved documents or anchors {bad[:22]}")
    formulas = mathml(eq)
    for doc in records.values():
        if "html" in doc:
            doc["html"] = re.sub(
                r"kaTeXplaceholder(\d+)endMark", lambda m: formulas[int(m[1])], doc["html"]
            )
    print(
        f"{len(records)} documents, {len(eq)} equations, {len(addresses)} cross-links, {len(external)} distinct external URLs."
    )
    return records


if __name__ == "__main__":
    docs = render({**original(), **credits()})
    (OUT / "catalog.json").write_text(json.dumps(docs, ensure_ascii=False))
