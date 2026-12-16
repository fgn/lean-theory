"""Typeset the original study report with offline destinations and a paginated reading map."""

from html import escape
import json
import collections

import pymupdf
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from build import ART, SITE, OUT, DIST, fonts, uri
from check_page import BROWSER
from facts import LAB, check


def report():
    catalog = json.loads((OUT / "catalog.json").read_text())
    doc = catalog["REPORT.md"]
    soup = BeautifulSoup(doc["html"], "html.parser")
    # The title and dateline move to the cover.
    soup.h1.decompose()
    dateline = soup.find("p")
    check("14 December 2026" in dateline.get_text(), "report dateline")
    dateline.decompose()
    targets = {}
    for a in soup.select('a[href^="#"]'):
        path, _, section = a["href"].split("/", 1)[1].partition("::")
        check((LAB / path).exists(), "print source " + path)
        if section:
            headings = {h[2]: h[1] for h in catalog[path]["toc"]}
            check(section in headings, "print heading " + section)
            path += "\n§ " + headings[section]
        index = targets.setdefault(path, len(targets) + 1)
        a["href"] = f"#item-{index}"
        a["class"] = "local"
        num = soup.new_tag("sup")
        num.string = str(index)
        a.append(num)
    return soup, targets


def assemble(soup, targets):
    entries = [(tag.get("id"), tag.get_text()) for tag in soup.select("h2")] + [
        ("key", "Local file key")
    ]
    items = "".join(
        f'<a href="#{anchor}"><span>{escape(text)}</span><b>00</b></a>' for anchor, text in entries
    )
    key = "".join(
        f'<div class="file-row" id="item-{n}"><span>{n:02}</span><span>{escape(url)}</span></div>'
        for url, n in targets.items()
    )
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Theory Builder — Research and engineering report</title>
<style>{fonts()}\n{(SITE / "print.css").read_text()}</style></head>
<body>
<section class="cover">
<div class="top"><span>Lean Theory</span><span>14 December 2026</span></div>
<h1>Theory <em>Builder</em></h1>
<p>What must remain possible after we change the language?</p>
<img alt="A blue swallow and a frog in conversation across a mathematical diagram." src="{uri(ART, "image/png")}">
<div class="foot small"><span>Research and engineering report</span><span>Lean 4.36.0</span></div>
</section>
<nav class="toc"><h2>Contents</h2>
<p>This is the reading edition of the study report. The page numbers and titles link to the corresponding sections.</p>
{items}
<p class="guide">A superscript number points to a file in the accompanying project. Find its path in the local file key or search the offline HTML library. Underlined links go to external publications or repositories and require a connection.</p></nav>
<main>{soup}</main>
<section class="key"><h2 id="key">Local file key</h2>
<p>Paths start at the study root, next to REPORT.md. All listed files and directories are part of the transfer package.</p>{key}</section>
</body></html>"""


def print_copy():
    soup, targets = report()
    draft = OUT / "reading.html"
    target = DIST / "Theory-Builder-Report.pdf"
    draft.write_text(assemble(soup, targets))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=BROWSER, args=["--disable-background-networking"]
        )
        page = browser.new_page(offline=True)
        page.goto(draft.resolve().as_uri())
        page.evaluate("document.fonts.ready")
        page.emulate_media(media="print")
        for i in range(2):
            content = page.pdf(
                prefer_css_page_size=True, print_background=True, tagged=True, outline=True
            )
            with pymupdf.open(stream=content, filetype="pdf") as pdf:
                outline = pdf.get_toc()
                starts = [item[-1] for item in outline if item[0] == 2 and item[1] != "Contents"]
                check(len(starts) == 10, "chapter outline")
                if not i:
                    expected = starts
                    page.evaluate(
                        """starts=>document.querySelectorAll('.toc b').forEach((b,j)=>b.textContent=starts[j])""",
                        starts,
                    )
                else:
                    check(starts == expected, "stable pagination")
                    all_links = [item for page_ in pdf for item in page_.get_links()]
                    kinds = collections.Counter(o["kind"] for o in all_links)
                    names = pdf.resolve_names()
                    check(
                        all(f"item-{n}" in names for n in targets.values()), "file key destinations"
                    )
                    check(
                        all(a.get("nameddest") in names for a in all_links if "nameddest" in a),
                        "PDF links",
                    )
                    check(
                        not any("file:///" in a.get("uri", "") for a in all_links),
                        "no local system URLs",
                    )
                    check(
                        not any(p.get_text().count("\\ufffd") for p in pdf),
                        "report character coverage",
                    )
                    print(
                        len(pdf),
                        "pages",
                        len(outline),
                        "bookmarks",
                        len(targets),
                        "local references",
                        kinds,
                    )
                    print(
                        [(p.number + 1, len(p.get_text())) for p in pdf if len(p.get_text()) < 730]
                    )
                    print([x[-1] for x in outline if x[0] == 2])
                    target.write_bytes(content)
        browser.close()


if __name__ == "__main__":
    print_copy()
