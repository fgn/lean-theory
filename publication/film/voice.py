"""Generate original speech locally, align to a second model, and set one film clock."""

import argparse
import difflib
import hashlib
import json
import re
from pathlib import Path
from time import perf_counter

import numpy as np
import soundfile as sf
from scipy.signal import butter, resample_poly, sosfilt
from script import CHAPTERS, SPOKEN, beats

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1]
WORK = LAB / ".work/publish"
CACHE = WORK / "audio"
MODEL = WORK / "models"
VOICE = {"af_heart": 0.64, "af_bella": 0.21, "af_sarah": 0.15}
SPEED = 0.985
ALT = {}
RATE = 24000
MODEL_SHA = {
    "kokoro-v1.0.onnx": "7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5",
    "voices-v1.0.bin": "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d",
    "asr/model.bin": "2a166925539a16005f14ff328359f9b9adb9dc4fb631bb3b227526862e93e2ef",
}


def key(text):
    return hashlib.sha256(text.encode()).hexdigest()


def voice_engine():
    import onnxruntime as rt
    from kokoro_onnx import Kokoro

    opts = rt.SessionOptions()
    opts.intra_op_num_threads = 6
    opts.inter_op_num_threads = 1
    opts.add_session_config_entry("session.intra_op.allow_spinning", "0")
    eng = Kokoro.from_session(
        rt.InferenceSession(
            str(MODEL / "kokoro-v1.0.onnx"), sess_options=opts, providers=["CPUExecutionProvider"]
        ),
        str(MODEL / "voices-v1.0.bin"),
    )
    v = sum(k * eng.get_voice_style(n) for n, k in VOICE.items())
    return eng, v


def generate():
    engine = None
    for slug, cap in beats():
        spoken = cap.replace("|", " ")
        for original, say in SPOKEN.items():
            spoken = spoken.replace(original, say)
        speed = ALT.get(slug, SPEED)
        h = key(repr((spoken, VOICE, speed, "v2")))
        audio = CACHE / f"{slug}.wav"
        cache = CACHE / f"{slug}.read.json"
        if audio.exists() and cache.exists() and h == json.loads(cache.read_text())["hash"]:
            continue
        if engine is None:
            engine, v = voice_engine()
        start = perf_counter()
        ph = engine.tokenizer.phonemize(spoken, "en-us")
        if len(ph) > 500:
            raise ValueError(f"Take too long {slug}")
        signal, sr = engine.create(ph, voice=v, speed=speed, is_phonemes=True)
        assert sr == RATE
        # Keep a small margin around the speech edges, including any sibilants.
        ix = np.flatnonzero(abs(signal) > 0.002)
        signal = signal[max(0, ix[0] - 1440) : ix[-1] + 2400]
        signal = sosfilt(butter(2, 70, "highpass", fs=sr, output="sos"), signal)
        signal[:240] *= np.linspace(0, 1, 240)
        signal[-360:] *= np.linspace(1, 0, 360)
        level = float(np.sqrt((signal**2).mean()))
        signal *= min(0.112 / level, 0.90 / max(abs(signal)))
        sf.write(audio, signal, sr, subtype="PCM_24")
        meta = dict(hash=h, spoken=spoken, phonemes=ph, seconds=len(signal) / sr, rms=level)
        cache.write_text(json.dumps(meta, indent=2, ensure_ascii=False))
        print(
            f"{slug}  {len(signal) / sr:6.2f}s   rendered {perf_counter() - start:.2f}s", flush=True
        )


def listen():
    from faster_whisper import WhisperModel

    engine = None
    for slug, cap in beats():
        fn = CACHE / f"{slug}.heard.json"
        audio = CACHE / f"{slug}.wav"
        h = hashlib.sha256(audio.read_bytes() + b"asr-pad-1").hexdigest()
        if fn.exists() and h == json.loads(fn.read_text())["hash"]:
            continue
        if engine is None:
            engine = WhisperModel(
                str(MODEL / "asr"), device="cpu", compute_type="int8", cpu_threads=5
            )
        signal, sr = sf.read(audio, dtype="float32")
        samples = np.pad(resample_poly(signal, 16000, sr), (0, 16000))
        segs, _ = engine.transcribe(
            samples,
            language="en",
            word_timestamps=True,
            beam_size=5,
            condition_on_previous_text=False,
            temperature=0,
        )
        words = [
            dict(
                t=w.word.strip(), s=round(w.start, 3), e=round(w.end, 3), p=round(w.probability, 3)
            )
            for seg in segs
            for w in seg.words
        ]
        text = " ".join(w["t"] for w in words)
        fn.write_text(
            json.dumps(dict(hash=h, readback=text, words=words), ensure_ascii=False, indent=2)
        )
        print(f"{slug}  {text}", flush=True)


def norm(word):
    return re.sub("[^a-z0-9]", "", word.lower())


def clock():
    clip = 0
    chapters = []
    audit = []
    captions = []
    for i, (title, lines) in enumerate(CHAPTERS, 1):
        block = dict(id=i, title=title, frame=clip, beats=[])
        for j, line in enumerate(lines):
            slug = f"{i:02}{chr(97 + j)}"
            reading = json.loads((CACHE / f"{slug}.read.json").read_text())
            heard = json.loads((CACHE / f"{slug}.heard.json").read_text())
            w = heard["words"]
            labels = line.split("|")
            words = [norm(s) for s in line.replace("|", " ").split()]
            got = [norm(x["t"]) for x in w]
            # Exact words anchor each caption. Interpolate over number contractions in the ASR.
            matcher = difflib.SequenceMatcher(None, words, got, autojunk=False)
            anchors = {0: 0, len(words): reading["seconds"]}
            notes = []
            for kind, a, b, c, d in matcher.get_opcodes():
                if kind == "equal":
                    for r in range(b - a):
                        anchors[r + a] = w[c + r]["s"]
                else:
                    notes.append(f"{' '.join(words[a:b])} -> {' '.join(got[c:d])}")
            audit.append(
                dict(id=slug, spoken=reading["spoken"], heard=heard["readback"], differences=notes)
            )
            length = reading["seconds"]
            intro = 113 if slug == "01a" else 22 if j == 0 else 6
            # Leave room to compare both rows of the withdrawal example and to
            # read the final question.
            tail = {"08c": 44, "08d": 41}.get(slug, 30 if j == len(lines) - 1 else 10)
            duration = int(np.ceil(length * 30)) + intro + tail
            pos = 0
            cue_frames = []
            starts = sorted(anchors)
            for k, sub in enumerate(labels):
                ms = 0 if k == 0 else np.interp(pos, starts, [anchors[v] for v in starts])
                cue_frames.append(int(max(0, round(ms * 30) - 2) + intro))
                pos += len(sub.split())
            for k, (sub, cue) in enumerate(zip(labels, cue_frames)):
                end = cue_frames[k + 1] - 1 if k + 1 < len(labels) else duration - tail + 4
                captions.append(dict(text=sub, start=clip + cue, end=clip + end, beat=slug))
                if end - cue < 19:
                    print("Check short cue", slug, sub, cue, end)
                if end <= cue:
                    raise ValueError(f"Caption alignment in {slug}")
            block["beats"].append(
                dict(
                    id=slug,
                    frame=clip - block["frame"],
                    duration=duration,
                    voice_in=intro,
                    voice_seconds=length,
                    captions=labels,
                    cues=cue_frames,
                )
            )
            clip += duration
        block["duration"] = clip - block["frame"]
        chapters.append(block)
    data = dict(clock=30, frames=clip, chapters=chapters, captions=captions)
    (WORK / "timeline.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    (WORK / "asr.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
    for item in audit:
        if item["differences"]:
            print(item["id"], ", ".join(item["differences"]))
    for part in chapters:
        print(part["id"], part["title"], ["%.1f" % (b["duration"] / 30) for b in part["beats"]])
    print(f"{clip / 30:.2f}s / {len(captions)} caption cues")
    return data


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--clock-only", action="store_true")
    a = p.parse_args()
    CACHE.mkdir(exist_ok=True, parents=True)
    if not a.clock_only:
        for path, sha in MODEL_SHA.items():
            with (MODEL / path).open("rb") as f:
                if hashlib.file_digest(f, "sha256").hexdigest() != sha:
                    raise ValueError(f"Unexpected model {path}")
        generate()
        listen()
    clock()
