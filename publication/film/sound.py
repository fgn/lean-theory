"""Original stereo score, voice mix and measured loudness for the local film."""

import json
from pathlib import Path
import subprocess as sp
import re
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

WORK = Path(__file__).resolve().parents[2] / ".work/publish"
CLOCK = json.loads((WORK / "timeline.json").read_text())
RATE = 48000
TICK = RATE // CLOCK["clock"]
LENGTH = CLOCK["frames"] * TICK
rng = np.random.default_rng(59)


def put(track, at, samples):
    n = len(samples)
    if at < 0:
        n += at
        samples = samples[-at:]
        at = 0
    n = min(n, max(0, len(track) - at))
    if n > 0:
        track[at : at + n] += samples[:n]


def center(track, left, right, sec, a, pan):
    start = round(sec * RATE)
    put(track[:, 0], start, left * a * np.sqrt(1.0 - pan))
    put(track[:, 1], start, right * a * np.sqrt(1.0 + pan))


def key(track, sec, midi, gain=0.062, pan=0.0, decay=0.51):
    """Felt mallet. Slightly inharmonic partials and three early reflections."""
    hz = 440 * 2 ** ((midi - 69) / 12)
    t = np.arange(round(RATE * decay * 7.7)) / RATE
    phase = 2 * np.pi * t * hz
    v = (
        np.exp(-t / decay) * (0.71 * np.sin(phase) + 0.17 * np.sin(phase * 1.0037))
        + np.exp(-2.87 * t / decay) * (0.20 * np.sin(phase * 2.002) + 0.085 * np.sin(phase * 3.018))
        + np.exp(-6.02 * t / decay) * (0.044 * np.sin(phase * 4.68) + 0.021 * np.sin(phase * 6.37))
    )
    v *= 1 - np.exp(-t / 0.008)
    v[-200:] *= np.linspace(1.0, 0.0, 200)
    center(track, v, v, sec, gain, pan)
    for lag, weight, angle in [(0.041, 0.15, -0.65), (0.081, 0.095, 0.73), (0.139, 0.063, -0.4)]:
        center(track, v, v, sec + lag, gain * weight, angle)


def chord(track, sec, notes, amount=0.04, spread=0.14, length=1.1):
    for j, k in enumerate(notes):
        key(
            track,
            sec + j * spread,
            k,
            amount * (0.95**j),
            (-1) ** j * 0.32,
            length * (1 - j * 0.081),
        )


def score(clock):
    out = np.zeros((LENGTH, 2), np.float32)
    chord(out, 0.10, (50, 57, 64, 69), 0.078, 0.227, 0.86)
    key(out, 1.22, 73, 0.063, 0.22, 0.71)
    key(out, 1.64, 74, 0.052, -0.14, 0.86)
    key(out, 2.29, 66, 0.054, 0.21, 0.65)
    harmonies = [
        (43, 54, 59),
        (50, 57, 61),
        (45, 52, 59),
        (47, 54, 62),
        (43, 50, 59),
        (45, 52, 61),
        (50, 57, 64),
    ]
    for chapter, harmony in zip(clock["chapters"][1:], harmonies):
        t = chapter["frame"] / 30
        chord(out, t - 0.22, harmony, 0.051, 0.157, 0.56)
        key(out, t + 0.202, harmony[-1] + 12, 0.028, 0.22, 0.284)
    # Musical punctuation follows a change in the depicted state.
    cue_map = {
        "01b": [(2, 0.54, 55)],
        "01c": [(2, 1.06, 78), (3, 1.04, 69)],
        "02a": [(1, 0.84, 71)],
        "02d": [(0, 0.35, 62)],
        "03c": [(2, 0.45, 62), (2, 1.94, 66), (4, 0.16, 69)],
        "03e": [(3, k * 0.5 + 0.26, 66 + k * 2) for k in range(3)],
        "04c": [(4, 0.86, 74)],
        "04d": [(4, 0.07, 66)],
        "05c": [(4, 0.56, 55)],
        "05d": [(1, -0.38, 71)],
        "05e": [(4, 0.48, 78)],
        "06b": [(3, -0.24 + 0.765 * i, 62 + i * 2) for i in range(3)],
        "06d": [(1, 0.12, 59), (1, 0.42, 64), (2, 0.40, 69), (4, 0.03, 74)],
        "06e": [(3, -0.10, 52), (4, 0.26, 71)],
        "08c": [(2, 0.18, 61), (3, 0.24, 69)],
    }
    for ch in clock["chapters"]:
        for b in ch["beats"]:
            for cue, offset, note in cue_map.get(b["id"], []):
                t = (ch["frame"] + b["frame"] + b["cues"][cue]) / 30 + offset
                key(out, t, note, 0.024, rng.uniform(-0.45, 0.45), 0.218)
    t = clock["frames"] / 30
    chord(out, t - 10.43, (45, 52, 61), 0.025, 0.18, 1.12)
    chord(out, t - 6.92, (43, 50, 59), 0.022, 0.18, 1.21)
    chord(out, t - 3.68, (50, 57, 66, 73), 0.023, 0.18, 1.2)
    key(out, t - 1.32, 69, 0.044, -0.23, 0.52)
    key(out, t - 1.09, 74, 0.045, 0.18, 0.45)
    out[-int(0.6 * RATE) :] *= np.linspace(1.0, 0.0, int(0.6 * RATE))[:, None] ** 1.5
    return out


def speech(clock):
    out = np.zeros(LENGTH, np.float32)
    end = 0
    for ch in clock["chapters"]:
        for take in ch["beats"]:
            path = WORK / "audio" / (take["id"] + ".wav")
            voice, sr = sf.read(path, dtype="float32")
            v = resample_poly(voice, RATE, sr)
            if abs(len(v) / RATE - take["voice_seconds"]) > 1e-4:
                raise ValueError(f"Stale clock at {path.name}")
            # Match perceived level across takes and round off only the tallest peaks.
            v *= 0.105 / np.sqrt(np.mean(v**2))
            s = 0.45
            v = np.sign(v) * np.where(abs(v) < s, abs(v), s + 0.24 * np.tanh((abs(v) - s) / 0.24))
            start = (ch["frame"] + take["frame"] + take["voice_in"]) * TICK
            if start < end or start + len(v) >= len(out):
                raise ValueError("Overlapping speech")
            put(out, start, v)
            end = start + len(v)
    return out


def measure(path):
    command = [
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-i",
        str(path),
        "-vn",
        "-sn",
        "-af",
        "loudnorm=I=-16:LRA=9:TP=-1.8:print_format=json",
        "-f",
        "null",
        "-",
    ]
    res = sp.run(command, capture_output=True, check=True, text=True)
    return json.loads(re.search(r'\{[^}]*"input_i"[^}]*\}', res.stderr).group(0))


def main():
    dialog = speech(CLOCK)
    music = score(CLOCK)
    raw = WORK / "mix.wav"
    sf.write(raw, music + dialog[:, None], RATE, subtype="PCM_24")
    print(
        f"Speech {20 * np.log10(np.std(dialog)):.1f} dBFS, accents {20 * np.log10(np.std(music)):.1f} dBFS",
        flush=True,
    )
    m = measure(raw)
    print("Premix", m, flush=True)
    norm = (
        "loudnorm=I=-16:LRA=9:TP=-1.8:linear=true:"
        f"measured_I={m['input_i']}:measured_LRA={m['input_lra']}:measured_TP={m['input_tp']}:"
        f"measured_thresh={m['input_thresh']}:offset={m['target_offset']},aresample=48000,apad,atrim=end_sample={LENGTH}"
    )
    dest = WORK / "final.wav"
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            str(raw),
            "-af",
            norm,
            "-c:a",
            "pcm_s24le",
            str(dest),
        ],
        check=True,
    )
    assert sf.info(dest).frames == LENGTH
    j = measure(dest)
    print("Final mix", j, flush=True)
    (WORK / "loudness.json").write_text(json.dumps(j, indent=2))
    if abs(float(j["input_i"]) + 16) > 0.6 or float(j["input_tp"]) > -1.2:
        raise ValueError("Mix outside target")


if __name__ == "__main__":
    main()
