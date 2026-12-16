"""Restore the published web movie, captions and poster from the offline page."""

import base64
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
WORK = LAB / ".work/publish"


def save(dest, payload):
    if dest.exists():
        if dest.read_bytes() != payload:
            raise SystemExit(
                f"File has local changes. Keep it or move it aside before restoring {dest}"
            )
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as file:
            file.write(payload)


def restore():
    html = (LAB / "index.html").read_text()
    for name in (
        "theory-builder.mp4",
        "theory-builder-skills.zip",
        "theory-builder-evals.zip",
        "theory-builder.en.vtt",
        "theory-builder.en.srt",
        "theory-builder-transcript.md",
    ):
        pattern = rf'<script type="application/octet-stream" id="asset:{re.escape(name)}">(.*?)</script>'
        encoded = re.search(pattern, html, re.S)
        if not encoded:
            raise SystemExit(f"Missing embedded publication asset {name}")
        dest = WORK / "site" / name if name.endswith(".mp4") else LAB / "dist" / name
        save(dest, base64.b64decode("".join(encoded[1].split()), validate=True))
    poster = re.search(r'<video\b[^>]*poster="data:image/jpeg;base64,([^"]+)"', html)
    if not poster:
        raise SystemExit("Missing embedded film poster")
    save(WORK / "site/cover.jpg", base64.b64decode(poster[1], validate=True))
    save(WORK / "timeline.json", (HERE / "film/timeline.json").read_bytes())
    print("Restored the published movie, poster, archives, captions and timeline.")


if __name__ == "__main__":
    restore()
