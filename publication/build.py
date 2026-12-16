"""Assemble the article, reader and two ways of distributing the same static page."""

import argparse
from base64 import b64encode
from hashlib import sha256
import json
from pathlib import Path
import re
import zipfile

from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from markupsafe import Markup

from content import SKILLS, PROFILES, TOPICS, FAMILIES
from facts import LAB, OUT, check, facts
from library import (
    SITE,
    DIST,
    MODULES,
    STUDY,
    SKILLS as SKILLPACK,
    FONTS,
    original,
    credits,
    render,
    highlighted,
)
from evals.cards import CARDS
from evals.oracles import intervals

WEB = OUT / "site"
MOVIE = WEB / "theory-builder.mp4"
POSTER = WEB / "cover.jpg"
ART = SITE / "assets/bird-and-frog.png"
ROOT = LAB / "index.html"


def b64(data):
    return b64encode(data).decode("ascii")


def lines(encoded):
    return "\n".join(encoded[i : i + 70] for i in range(0, len(encoded), 70))


def json_script(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return Markup(s.replace("</", "<\\/").replace("<!--", r"\u003c!--"))


def uri(path, mime):
    return Markup(f"data:{mime};base64,{b64(path.read_bytes())}")


def fonts():
    out = []
    for name, pkg, family, variant, styles in FONTS:
        root = MODULES / pkg
        for slant in styles:
            file = "standard" if variant == "standard" else "index"
            if slant == "italic":
                file += "-italic"
            css = (root / f"{file}.css").read_text()
            for chunk in re.findall(r"@font-face\s*{[^}]+}", css):
                if not re.search(r"-latin(-ext)?-" + variant + "-", chunk):
                    continue
                actual = re.search(r"url\(([^)]+\.woff2)\)", chunk)[1]
                embedded = uri(root / actual, "font/woff2")
                chunk = chunk.replace(family, name)
                if name == "STIX Two Math":
                    chunk = re.sub(r"unicode-range:.*?;", "", chunk)
                chunk = re.sub("src: .*?;", f"src: url({embedded}) format('woff2');", chunk)
                out.append(chunk)
    check(len(out) == 9, "embedded local font styles")
    return Markup("\n".join(out))


def duration(sec):
    m, s = divmod(int(sec), 60)
    return f"{m}:{s:02}"


def package(file, items):
    """Fixed metadata and file order make the wrapper reproducible."""
    with zipfile.ZipFile(file, "w") as archive:
        for name, value in sorted(items.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 14, 0, 0, 0))
            info.compress_type = (
                zipfile.ZIP_STORED
                if name.endswith((".mp4", ".flac", ".png", ".zip"))
                else zipfile.ZIP_DEFLATED
            )
            info.external_attr = (0o100755 if name.endswith(".sh") else 0o100644) << 16
            data = value.read_bytes() if isinstance(value, Path) else value
            archive.writestr(info, data, compresslevel=8)


def prepare(fast=False):
    data = facts()
    clock = json.loads((OUT / "timeline.json").read_text())
    files = {**original(), **credits()}
    cache = OUT / "catalog.json"
    if fast and cache.exists():
        records = json.loads(cache.read_text())
    else:
        records = render(files)
        cache.write_text(json.dumps(records, ensure_ascii=False))
    operations = records["skills/theory-birds/references/operations.md"]["toc"][1:]
    check(len(operations) == 16, "catalogue")
    check(len(PROFILES) == 10 and len(SKILLS) == 4, "profiles and skills")
    film = []
    for ch in clock["chapters"]:
        beats = [
            dict(
                start=(ch["frame"] + b["frame"] + b["voice_in"]) / 30,
                time=duration((ch["frame"] + b["frame"] + b["voice_in"]) / 30),
                text=" ".join(b["captions"]),
            )
            for b in ch["beats"]
        ]
        film.append(
            dict(
                name=ch["title"],
                time=duration(ch["frame"] / 30),
                start=ch["frame"] / 30,
                end=(ch["frame"] + ch["duration"]) / 30,
                beats=beats,
            )
        )
    trials = []
    for key, card in CARDS.items():
        path = "evals/briefs/" + key + ".md"
        phases = {a["phase"]: a for a in data["calibration"] if a["case"] == key}
        check(set(phases) == {"use", "extension"}, "tasks " + key)
        check(
            all(
                len(x["reference_errors"]) == 0 and x["disagreements"] > 0 for x in phases.values()
            ),
            "faulty rule controls",
        )
        family, short = FAMILIES[key]
        trials.append(
            dict(
                id=key,
                family=family,
                title=short,
                path=path,
                brief=records[path]["title"],
                use=phases["use"],
                ext=phases["extension"],
                change=card.change,
                inspect=card.inspect,
                source=card.source,
            )
        )
    check(sum(t["use"]["total"] + t["ext"]["total"] for t in trials) == 1831, "task totals")
    check(len(trials) == 12, "12 tasks")
    rooms = {}
    for value in (0, 1, 2):
        sample = {"jobs": [[0, 1, 1], [0, 1, value]]}
        rooms[value] = intervals(sample, True)
        check(rooms[value][0] == intervals(sample, False), "bookings")
    check(list(rooms.values()) == [[1, 1], [1, 2], [2, 1]], "client pair")
    javascript = dict(
        observers=data["observers"],
        rooms=rooms,
        controls=data["controls"],
        captions=(DIST / "theory-builder.en.vtt").read_text(),
        timeline=clock["captions"],
        duration=clock["frames"] / 30,
    )
    files_to_embed = {
        p.name: p.read_bytes()
        for p in (
            SKILLPACK,
            STUDY,
            DIST / "theory-builder.en.vtt",
            DIST / "theory-builder.en.srt",
            DIST / "theory-builder-transcript.md",
        )
    }
    files_to_embed.update({k: v for k, v in files.items() if k.endswith((".zip", ".png"))})
    actual_bytes = sum(len(v) for v in files_to_embed.values())
    print(
        f"{len(files_to_embed)} local downloads ({actual_bytes:,} bytes) plus text sources and film."
    )
    return dict(
        font_css=fonts(),
        stylesheet=Markup((SITE / "styles.css").read_text()),
        javascript=Markup((SITE / "app.js").read_text()),
        readers=json_script(records),
        data=json_script(javascript),
        docs=records,
        film=film,
        length=duration(round(clock["frames"] / 30)),
        skills=SKILLS,
        profiles=PROFILES,
        topics=TOPICS,
        operations=operations,
        tasks=trials,
        facts=data,
        proof=Markup(highlighted("\n".join(data["proof"]), "lean4")),
        attachments={k: lines(b64(b)) for k, b in files_to_embed.items()},
        cover=uri(POSTER, "image/jpeg"),
        hero=uri(ART, "image/png"),
        video_mb=round(MOVIE.stat().st_size / 1e6, 1),
    )


def lint(page, ctx):
    # Check every local destination. Raw downloadable text is separate from the DOM.
    html = BeautifulSoup(page, "lxml")
    ids = [x.get("id") for x in html.select("[id]")]
    check(len(ids) == len(set(ids)), "duplicate identifiers")
    records = ctx["docs"]
    for node in html.select("a[href]"):
        target = node.get("href")
        if target.startswith("#doc/"):
            address, _, anchor = target[5:].partition("::")
            check(address in records, address)
            check(not anchor or anchor in (x[2] for x in records[address]["toc"]), target)
        elif target.startswith("#files/"):
            check(any(k.startswith(target[7:]) for k in records), target)
        elif target.startswith("#"):
            check(target[1:] in ids or target == "#library", target)
        else:
            check(target.startswith("https://"), target)
    for node in html.select("[data-download]"):
        key = node["data-download"]
        check(key in ctx["attachments"] or key in ("theory-builder.mp4", "bird-and-frog.png"), key)
    for node in html.select("[aria-controls], [aria-labelledby], label[for]"):
        for name in ["aria-controls", "aria-labelledby", "for"]:
            for key in node.get(name, "").split():
                check(key in ids, key)
    check(
        not html.select("link[rel=stylesheet],iframe,script[src],img[src^=http]"),
        "embedded page resources",
    )
    print(
        f"{len(ids)} unique DOM identifiers, {len(html.select('a[href]'))} page links, all local targets resolved."
    )


def build(fast=False):
    WEB.mkdir(exist_ok=True, parents=True)
    env = Environment(
        loader=FileSystemLoader(SITE),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        autoescape=select_autoescape(["html", "html.j2", "j2"]),
    )
    template = env.get_template("index.html.j2")
    ctx = prepare(fast)
    page = template.render(**ctx, embedded=False, video="")
    lint(page, ctx)
    (WEB / "index.html").write_text(page)
    if not fast:
        inline = template.render(**ctx, embedded=True, video=lines(b64(MOVIE.read_bytes())))
        ROOT.write_text(inline)
        package(
            DIST / "theory-builder-site.zip",
            {"index.html": WEB / "index.html", "theory-builder.mp4": MOVIE},
        )
        for p in (ROOT, DIST / "theory-builder-site.zip"):
            print(p.name, f"{p.stat().st_size / 1e6:.1f} MB", sha256(p.read_bytes()).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Use cached reader and build the two-file preview only.",
    )
    build(parser.parse_args().preview)
