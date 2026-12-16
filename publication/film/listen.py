"""Re-transcribe the delivered audio, including the score. Flag all differences for review."""

from difflib import SequenceMatcher
import json
from pathlib import Path
import re
import subprocess as sp
import sys
import numpy as np
from faster_whisper import WhisperModel

LAB = Path(__file__).resolve().parents[2]
WORK = LAB / ".work/publish"
clock = json.loads((WORK / "timeline.json").read_text())


def tokenize(t):
    return re.findall(r"[a-z0-9']+", t.lower().replace("’", "'"))


def audit(file, per_take=False):
    model = WhisperModel(str(WORK / "models/asr"), device="cpu", compute_type="int8", cpu_threads=5)
    heard = np.frombuffer(
        sp.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-i",
                file,
                "-vn",
                "-sn",
                "-ar",
                "16000",
                "-ac",
                "1",
                "-f",
                "f32le",
                "pipe:1",
            ]
        ),
        dtype=np.float32,
    )
    result = []
    chapters = clock["chapters"]
    if per_take:
        chapters = [
            dict(id=b["id"], frame=c["frame"] + b["frame"], duration=b["duration"], beats=[b])
            for c in chapters
            for b in c["beats"]
        ]
    for ch in chapters:
        draft = " ".join(s for b in ch["beats"] for s in b["captions"])
        samples = heard[
            round(ch["frame"] / 30 * 16000) : round((ch["frame"] + ch["duration"]) / 30 * 16000)
        ].copy()
        segs, _ = model.transcribe(
            np.pad(samples, (3200, 8000)),
            language="en",
            word_timestamps=True,
            beam_size=5,
            condition_on_previous_text=False,
            temperature=0,
        )
        check = " ".join(seg.text.strip() for seg in segs)
        expected, found = tokenize(draft), tokenize(check)
        ops = SequenceMatcher(None, expected, found, autojunk=False).get_opcodes()
        notes = [
            (" ".join(expected[a:b]), " ".join(found[c:d]))
            for kind, a, b, c, d in ops
            if kind != "equal"
        ]
        print(ch["id"], notes, flush=True)
        result.append(dict(chapter=ch["id"], heard=check, script=draft, notes=notes))
    (WORK / (file.parent.name + ("-takes" if per_take else "") + "-readback.json")).write_text(
        json.dumps(result, indent=2, ensure_ascii=False)
    )


if __name__ == "__main__":
    audit(
        Path(sys.argv[1]) if len(sys.argv) > 1 else LAB / "dist/theory-builder.mp4",
        per_take="--takes" in sys.argv,
    )
