"""Exercise the local publication as a reader, with HTTP disabled, in a real browser."""

from contextlib import contextmanager
import argparse
import hashlib
import json
import os
from pathlib import Path
from time import monotonic

from playwright.sync_api import sync_playwright
from facts import LAB, OUT, check, facts

TRACE = OUT / "frames"
ASSETS = LAB / "dist"
EXPANDED = OUT / "site"
AXE = OUT / "tools/node_modules/axe-core/axe.min.js"
CLOCK = json.loads((OUT / "timeline.json").read_text())
BROWSER = os.environ.get("CHROME", "/usr/bin/google-chrome")


def ready(p, js, arg=None):
    until = monotonic() + 9
    while monotonic() < until:
        if p.evaluate(js, arg):
            return
        p.wait_for_timeout(40)
    raise RuntimeError(f"Browser condition timed out {js}")


def report(message):
    print(message, flush=True)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


@contextmanager
def local_page(browser, path, width=1376, height=912):
    events = []
    # Playwright's WebKit offline switch also disables file navigation. Reject
    # HTTP at the context boundary there, and run in offline mode everywhere else.
    ctx = browser.new_context(
        viewport=dict(width=width, height=height),
        reduced_motion="reduce",
        offline=browser.browser_type.name != "webkit",
        accept_downloads=True,
    )
    ctx.route("http://**/*", lambda route: route.abort())
    ctx.route("https://**/*", lambda route: route.abort())
    page = ctx.new_page()
    page.set_default_timeout(8500)
    page.on("pageerror", lambda e: events.append(str(e)))
    page.on("console", lambda msg: events.append(msg.text[:240]) if msg.type == "error" else None)
    page.on(
        "request",
        lambda req: (
            events.append(req.url[:250]) if req.url.startswith(("http:", "https:")) else None
        ),
    )
    try:
        page.goto(Path(path).resolve().as_uri(), wait_until="domcontentloaded")
        ready(page, 'document.documentElement.classList.contains("ready")')
        page.evaluate("document.fonts.ready")
        yield page
    finally:
        ctx.close()
        if events:
            raise AssertionError(f"Errors or remote requests on {path.name} {events[:6]}")


def click(p, selector):
    p.locator(selector).first.click()


def results(p):
    data = facts()
    for worker, table in data["observers"].items():
        p.select_option("#worker", worker)
        for peer, case in table.items():
            p.select_option("#peer", peer)
            seen = p.evaluate(
                '["decision","view","allow","wait"].map(t=>document.getElementById(t).textContent)'
            )
            expected = [case["code"], case["view"]] + [
                "Yes" if case[k] else "No" for k in ("allow", "wait")
            ]
            check(seen == expected, f"worker {worker} / {peer}")
    p.select_option("#worker", "running")
    p.select_option("#peer", "proof")
    click(p, "#flip-worker")
    check(p.input_value("#worker") == "crashed" and p.inner_text("#wait") == "No", "worker switch")
    check(
        p.text_content("#progress-proof").strip() == "\n".join(data["proof"]), "verbatim proof text"
    )
    click(p, "#tab-retries")
    for n in range(1, 13):
        found = p.evaluate(
            """n=>{
          const el=document.getElementById('workers-n');el.value=n;el.dispatchEvent(new Event('input'));
          return ['linear','exponential'].map(i=>Number(document.getElementById(i).textContent.replaceAll(',','')))
        }""",
            n,
        )
        check(found == [n + 1, 2**n], "exact and retry state counts")
    click(p, "#retries summary")
    for expected in [("2 left", "1 left"), ("1 left", "Publish"), ("2 left", "2 left")]:
        click(p, "#retry-next")
        check(
            tuple(p.inner_text(f"#retry-out-{i}") for i in [1, 2]) == expected,
            "common suffix replay",
        )
    click(p, "#tab-schedules")
    for price, answers in enumerate([("1", "1"), ("1", "2"), ("2", "1")]):
        click(p, f'[name="price"][value="{price}"] + span')
        check(
            (p.inner_text("#booking-opt"), p.inner_text("#booking-count")) == answers, "count ties"
        )
    click(p, "#tab-method")
    click(p, "#pad-choice")
    check(p.inner_text("#second-number") == "04", "one byte")
    p.locator("#tab-method").press("Home")
    check(p.is_visible("#workers"), "keyboard first tab")
    report(
        "Verified all 30 Lean readings, 12 roster sizes, retry histories and both choice demonstrations."
    )


def fetch(p, selector, source, filename=None):
    with p.expect_download() as job:
        click(p, selector)
    dl = job.value
    if isinstance(source, bytes):
        sha = hashlib.sha256(source).hexdigest()
    else:
        sha = digest(source)
        filename = filename or source.name
    check(dl.suggested_filename == filename, filename + " download name")
    check(digest(dl.path()) == sha, filename + " download bytes")
    dl.delete()


def files(p):
    was_open = p.is_visible("#script-body")
    for file in (
        "theory-builder-skills.zip",
        "theory-builder-evals.zip",
        "theory-builder.en.vtt",
        "theory-builder.en.srt",
        "theory-builder-transcript.md",
    ):
        if (file.endswith(".srt") or file.endswith(".md")) and not p.is_visible("#script-body"):
            click(p, "#script-toggle")
        fetch(p, f'button[data-download="{file}"]', ASSETS / file)
    if p.locator('[data-download="theory-builder.mp4"]').count():
        fetch(p, '[data-download="theory-builder.mp4"]', EXPANDED / "theory-builder.mp4")
    else:
        # A local folder already includes a copy. Follow the link in a new tab.
        with p.expect_popup() as new_tab:
            click(p, '.film-links a[href^="file:"]')
        tab = new_tab.value
        ready(tab, "document.querySelector('video')?.readyState>=1")
        check(tab.url == p.evaluate("movie.src"), "Open the adjacent film")
        tab.close()
    if not was_open:
        click(p, "#script-toggle")
    report(
        "Checked film access and the bytes of all downloads, including both archives and caption formats."
    )


def video(p):
    ready(p, "n=>movie.readyState>=1 && movie.textTracks[0]?.cues?.length===n", arg=len(CLOCK["captions"]))
    state = p.evaluate(
        "({length:movie.duration,w:movie.videoWidth,h:movie.videoHeight,captions:movie.textTracks[0].cues.length})"
    )
    check(
        abs(state["length"] - CLOCK["frames"] / 30) < 0.04 and state["w"] == 1920 and state["h"] == 1080,
        f"local playback {state}",
    )
    click(p, "[data-watch]")
    ready(p, "!movie.paused && movie.currentTime>0.15")
    click(p, "#toggle-cc")
    check(
        p.is_visible("#caption-band") and p.evaluate("movie.textTracks[0].mode") == "hidden",
        "captions below the film",
    )
    if p.context.browser.browser_type.name == "chromium":
        p.evaluate("movie.requestFullscreen()")
        ready(p, 'movie.textTracks[0].mode==="showing"')
        p.evaluate("document.exitFullscreen()")
        ready(p, 'movie.textTracks[0].mode==="hidden"')
    for i, chapter in enumerate(p.locator(".chapter").all()):
        chapter.click()
        start = float(chapter.get_attribute("data-seek"))
        ready(
            p, "s=>!movie.seeking && Math.abs(movie.currentTime-s)<1.9 && !movie.paused", arg=start
        )
        check(chapter.get_attribute("aria-current") == "true", f"chapter jump {i + 1}")
    p.evaluate("movie.pause()")
    if not p.is_visible("#script-body"):
        click(p, "#script-toggle")
    check(p.locator(".spoken").count() == sum(len(c["beats"]) for c in CLOCK["chapters"]), "timed takes")
    speak = p.locator(".spoken button").nth(20)
    speak.click()
    t = float(speak.get_attribute("data-seek"))
    ready(p, "s=> !movie.seeking && !movie.paused && Math.abs(movie.currentTime-s)<1.85", arg=t)
    ready(p, "movie.textTracks[0].activeCues.length>0")
    ready(p, "document.querySelector('#caption-band').textContent.length>0")
    p.evaluate("movie.pause()")
    click(p, "#toggle-cc")
    click(p, "#script-toggle")
    report(
        f"Played {state['length']:.3f} s local H.264. Sought to 8 chapter starts and a spoken passage. Verified {len(CLOCK['captions'])} captions."
    )


def close(p):
    p.keyboard.press("Escape")
    ready(p, '!document.querySelector("#reader").open')


def library(p):
    p.keyboard.press("Control+k")
    p.wait_for_selector("#query")
    count = len(json.loads(p.text_content("#documents")))
    check(p.inner_text("#results-count").startswith(f"{count} files"), "library file count")
    click(p, '#results a[href="#doc/README.md"]')
    diagrams = p.locator("#paper-text img")
    check(diagrams.count() == 2, "illustration and workflow in the README")
    check(
        diagrams.first.evaluate("img => img.src === document.getElementById('plate').src"),
        "the README opens with the original bird and frog",
    )
    for diagram in diagrams.all():
        diagram.evaluate("img => img.decode()")
        check(diagram.evaluate("img => !!img.alt"), "README image description")
    fetch(
        p,
        '#paper-text [data-download="bird-and-frog.png"]',
        LAB / "publication/site/assets/bird-and-frog.png",
    )
    click(p, '#paper-text a[href="#doc/publication/jaro/share.md"]')
    cards = sorted((LAB / "publication/jaro/cards").glob("*.png"))
    previews = p.locator("#paper-text img")
    check(previews.count() == len(cards) == 4, "four Jaro previews and downloads")
    for preview, card in zip(previews.all(), cards, strict=True):
        preview.evaluate("img => img.decode()")
        check(
            preview.evaluate("img => img.naturalWidth === 1920 && img.naturalHeight === 1080 && !!img.alt"),
            "readable Jaro figure with alt text",
        )
        fetch(p, f'#paper-text [data-download="{card.relative_to(LAB)}"]', card)
    report("Checked all four 1080p Jaro figures and downloaded the original PNGs.")
    click(p, ".reader-home")
    for needle in (
        "Gödel",
        "Godel",
        "progress_lost",
        "MappingTrace",
        "Jacobi",
        "Hairer",
        "Wigderson",
        "von Neumann",
    ):
        p.fill("#query", needle)
        check(p.locator(".hit").count() > 0, "search " + needle)
    p.fill("#query", "godel")
    click(p, '#results a[href="#doc/research/godel-process.md"]')
    check(p.locator("#paper-text math").count() > 30, "equations")
    link = p.locator("#paper-contents a").last
    link.click()
    check(
        p.evaluate("document.querySelector('#reader-scroll').scrollTop") > 100,
        "in-article cross-reference",
    )
    click(p, "#article-raw")
    check(
        p.text_content("#paper-text pre code") == (LAB / "research/godel-process.md").read_text(),
        "original Markdown",
    )
    click(p, "#reader-back")
    p.wait_for_selector("#paper-text math")
    click(p, "#reader-back")
    p.wait_for_selector("#query")
    check(p.input_value("#query") == "godel", "search state after article")
    close(p)
    click(p, 'a[href="#doc/REPORT.md"]')
    check(p.inner_text("#paper-text h1") == "Theory Builder", "full report")
    fetch(p, "#article-save", LAB / "REPORT.md")
    close(p)
    report(
        f"Searched all {count} entries, navigated MathML and sources, and restored a query."
    )


def sections(p):
    for t in p.locator(".skill-list button, .research-list button").all():
        t.click()
        panel = "#" + t.get_attribute("aria-controls")
        check(p.is_visible(panel), panel)
        for a in p.locator(panel + " a").all():
            if "SKILL.md" in a.inner_text():
                a.click()
                check(p.is_visible("#paper-text"), "skill")
                check(p.text_content("#paper-text h1").startswith("Theory "), "skill title")
                close(p)
    click(p, 'a[href="#methods"]')
    check(p.is_visible(".operations"), "catalogue revealed")
    check(p.locator(".operations a").count() == 16, "16 methods")
    click(p, ".operations a")
    check(p.inner_text("#paper-text h1") == "A catalogue of operations", "research operation")
    close(p)
    for task in p.locator(".task").all():
        task.locator("summary").first.click()
        path = task.locator("[data-save-source]").get_attribute("data-save-source")
        fetch(p, "#" + task.get_attribute("id") + " [data-save-source]", LAB / path)
        task.locator(".answer-key>summary").click()
        check(task.locator(".answer-key p").first.is_visible(), "private evaluator notes")
        task.locator("summary").first.click()
    report(
        "Exercised 4 skill tabs, 10 profiles, catalogue, 12 evaluation controls and downloaded every brief."
    )


def layout(p):
    issues = []
    dimensions = [
        (320, 680),
        (375, 812),
        (390, 844),
        (414, 880),
        (540, 800),
        (681, 900),
        (768, 1024),
        (833, 930),
        (1000, 880),
        (1024, 810),
        (1280, 900),
        (1440, 940),
        (1920, 1080),
    ]
    for width, height in dimensions:
        p.set_viewport_size(dict(width=width, height=height))
        current = p.evaluate("""()=>{
          const bad=[];
          const tests=[...document.querySelectorAll('[role=tab]')];
          const check=(name)=>{
            if(document.documentElement.scrollWidth>innerWidth+1)
              bad.push([name,innerWidth,document.documentElement.scrollWidth]);
          };
          const details=[...document.querySelectorAll('main details')];
          for (const d of details) d.open=true;
          for (const button of tests) {
            button.click();
            check(button.id);
            const panels=[...document.querySelectorAll('[role=tabpanel]:not([hidden])')];
            for (const p of panels) if(p.scrollWidth>p.clientWidth+2)
              bad.push([p.id,p.clientWidth,p.scrollWidth]);
          }
          for (const d of details) d.open=false;
          return [...new Set(bad.map(JSON.stringify))];
        }""")
        if current:
            issues.append((width, current[:5]))
    check(not issues, f"horizontal scrolling {issues[:5]}")
    report(
        f"Checked all visible tabs and expanded task details at {len(dimensions)} widths, 320 to 1920 px."
    )


def mobile(p):
    p.set_viewport_size(dict(width=375, height=812))
    click(p, "#menu-button")
    click(p, '#nav a[href="#skills"]')
    check(not p.is_visible("#nav"), "navigation closes after a selection")
    click(p, "#choose-frogs")
    click(p, '#skill-frogs a[href$="SKILL.md"]')
    check(p.locator("#paper-text h1").inner_text() == "Theory Frogs", "narrow skill guide")
    check(
        p.evaluate("document.querySelector('#reader-scroll').scrollWidth<=reader.clientWidth+2"),
        "reader overflow",
    )
    close(p)
    click(p, 'a[href="#doc/REPORT.md"]')
    p.select_option(".contents-picker", "#doc/REPORT.md::von-neumann-in-close-up")
    ready(p, "document.querySelector('#reader-scroll').scrollTop > 100")
    click(p, "#reader-dismiss")
    ready(p, "!reader.open")
    click(p, "#script-toggle")
    check(p.is_visible(".spoken"), "transcript on a phone")
    report("Exercised compact navigation, skill reader, chapter selector and transcript.")


def accessibility(p):
    if not AXE.exists():
        raise FileNotFoundError(
            "Install the fixed site dependencies before running accessibility checks"
        )
    p.add_script_tag(content=AXE.read_text())
    out = {}
    for name, action in [
        ("main", None),
        ("library", ".library-open"),
        ("report", '#results a[href="#doc/REPORT.md"]'),
    ]:
        if action:
            click(p, action)
        violations = p.evaluate("""async()=> {
          const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']},
            resultTypes:['violations']});
          return r.violations.map(v=>({rule:v.id,help:v.help,impact:v.impact,count:v.nodes.length,
            nodes:v.nodes.slice(0,6).map(n=>({target:n.target,summary:n.failureSummary}))}));
        }""")
        out[name] = violations
        report(
            f"Automated accessibility scan {name}: {[(v['rule'], v['count']) for v in violations]}"
        )
    (OUT / "a11y.json").write_text(json.dumps(out, indent=2))
    check(not any(out.values()), "accessibility issues. See .work/publish/a11y.json")


def run(browser, location, steps):
    with local_page(browser, location) as p:
        for step in steps:
            if step == "accessibility":
                p.set_viewport_size(dict(width=1380, height=900))
            globals()[step](p)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", type=Path, default=LAB / "index.html")
    parser.add_argument(
        "--steps", default="video,files,results,sections,library,layout,mobile,accessibility"
    )
    parser.add_argument("--engine", choices=("chrome", "webkit", "firefox"), default="chrome")
    args = parser.parse_args()
    steps = args.steps.split(",")
    if not set(steps).issubset(
        {"video", "files", "results", "sections", "library", "layout", "mobile", "accessibility"}
    ):
        parser.error("unknown browser test")
    with sync_playwright() as pw:
        if args.engine == "chrome":
            browser = pw.chromium.launch(
                executable_path=BROWSER, args=["--disable-background-networking"]
            )
        else:
            browser = getattr(pw, args.engine).launch()
        try:
            run(browser, args.path, steps)
        finally:
            browser.close()
    report("Local tests passed. No page errors or HTTP requests.")


if __name__ == "__main__":
    main()
