"""Assemble the original H.264 frames, timed English text, chapters and prepared local score."""

import argparse
import json
from pathlib import Path
import subprocess as sp

LAB = Path(__file__).resolve().parents[2]
WORK = LAB / ".work/publish"
SCENES = WORK / "master/videos/scenes/1440p60"
WEB = WORK / "site"
DIST = LAB / "dist"
CLOCK = json.loads((WORK / "timeline.json").read_text())
TITLE = "Theory Builder in Lean"
CREDIT = "A worked study in Lean 4. Original Mojo-Manim animation and score. Local synthetic English narration."
VIDEO = "theory-builder.mp4"
VTT = DIST / "theory-builder.en.vtt"
SRT = DIST / "theory-builder.en.srt"
TEXT = DIST / "theory-builder-transcript.md"
METADATA = WORK / "chapters.txt"


def stamp(n, sep="."):
    minutes, ms = divmod(round(n * 1000 / CLOCK["clock"]), 60000)
    hours, minutes = divmod(minutes, 60)
    secs, ms = divmod(ms, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02}{sep}{ms:03}"


def times(tick):
    m, s = divmod(int(tick / 30), 60)
    return f"{m:02}:{s:02}"


def ff(*args):
    sp.run(["ffmpeg", "-hide_banner", "-v", "error", "-y", *map(str, args)], check=True)


def probe(file, *args):
    return json.loads(sp.check_output(["ffprobe", "-v", "error", *args, "-of", "json", file]))


def timed():
    meta = [";FFMETADATA1", f"title={TITLE}", f"comment={CREDIT}"]
    transcript = [f"# {TITLE}", "", CREDIT, ""]
    for part in CLOCK["chapters"]:
        start = part["frame"]
        end = part["frame"] + part["duration"]
        meta.extend(
            ["[CHAPTER]", "TIMEBASE=1/30", f"START={start}", f"END={end}", f"title={part['title']}"]
        )
        transcript.extend([f"## {times(start)}  {part['title']}", ""])
        for beat in part["beats"]:
            transcript.extend([" ".join(beat["captions"]), ""])
    METADATA.write_text("\n".join(meta) + "\n")
    TEXT.write_text("\n".join(transcript))
    for file, sep, strings in [(VTT, ".", ["WEBVTT", ""]), (SRT, ",", [])]:
        last = -1
        for i, q in enumerate(CLOCK["captions"], 1):
            if not (last <= q["start"] < q["end"] <= CLOCK["frames"]):
                raise ValueError(f"Caption {i}")
            strings.extend(
                [str(i), stamp(q["start"], sep) + " --> " + stamp(q["end"], sep), q["text"], ""]
            )
            last = q["end"]
        file.write_text("\n".join(strings))
    print(
        "Script",
        len(CLOCK["chapters"]),
        "chapters and",
        len(CLOCK["captions"]),
        "captions",
        flush=True,
    )


def assemble():
    # Mojo-Manim's individual MP4 segments can differ by a few 1/15360-second
    # ticks after intermediate concatenations. Check the nearest original frame,
    # then put the original bitstream back on its exact integer frame clock.
    playlist = ["ffconcat version 1.0"]
    for ch in CLOCK["chapters"]:
        name = f"Chapter{ch['id']:02}.mp4"
        clip = SCENES / name
        info = probe(clip, "-show_entries", "stream=time_base:packet=pts,dts")
        packets = info["packets"]
        if info["streams"][0]["time_base"] != "1/15360" or len(packets) != 2 * ch["duration"]:
            raise ValueError(f"Unexpected time base or duration in {clip.name}")
        if (
            max(abs(v - i * 256) for i, v in enumerate(sorted(p["pts"] for p in packets))) >= 100
            or max(abs(p["dts"] - (i - 2) * 256) for i, p in enumerate(packets)) >= 100
        ):
            raise ValueError("Packet timing changed in " + name)
        playlist.extend(
            ["file '" + str(clip.relative_to(WORK)) + "'", f"duration {ch['duration'] / 30:.9f}"]
        )
    (WORK / "scenes.ffconcat").write_text("\n".join(playlist) + "\n")
    ff(
        "-f",
        "concat",
        "-safe",
        0,
        "-i",
        WORK / "scenes.ffconcat",
        "-i",
        WORK / "final.wav",
        "-f",
        "ffmetadata",
        "-i",
        METADATA,
        "-i",
        SRT,
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-map",
        "3:s:0",
        "-map_metadata",
        2,
        "-map_chapters",
        2,
        "-c:v",
        "copy",
        "-video_track_timescale",
        15360,
        "-bsf:v",
        "setts=pts=round(PTS/256)*256:dts=round(DTS/256)*256:duration=256",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-c:s",
        "mov_text",
        "-metadata:s:s:0",
        "language=eng",
        "-metadata:s:s:0",
        "handler_name=English",
        "-metadata:s:a:0",
        "language=eng",
        "-disposition:s:0",
        0,
        "-movflags",
        "+faststart",
        DIST / VIDEO,
    )
    verify(DIST / VIDEO, 60)
    ff(
        "-i",
        SCENES / "Cover.mp4",
        "-frames:v",
        1,
        "-vf",
        "scale=1600:900:flags=lanczos",
        "-q:v",
        2,
        WEB / "cover.jpg",
    )


def web():
    # Native HTML video takes its English track from the in-page WebVTT.
    ff(
        "-i",
        DIST / VIDEO,
        "-i",
        WORK / "final.wav",
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-map_chapters",
        0,
        "-metadata:s:a:0",
        "language=eng",
        "-vf",
        "fps=30,scale=1920:1080:flags=lanczos",
        "-c:v",
        "libx264",
        "-preset",
        "medium",
        "-crf",
        19,
        "-g",
        90,
        "-pix_fmt",
        "yuv420p",
        "-threads",
        10,
        "-c:a",
        "aac",
        "-b:a",
        "128k",
        "-movflags",
        "+faststart",
        WEB / VIDEO,
    )
    verify(WEB / VIDEO, 30)


def verify(file, rate):
    data = probe(file, "-show_streams", "-show_chapters")
    v, a = data["streams"][:2]
    n = CLOCK["frames"] * rate // 30
    if (
        v["codec_name"] != "h264"
        or v["pix_fmt"] != "yuv420p"
        or v["avg_frame_rate"] != f"{rate}/1"
        or int(v["nb_frames"]) != n
        or (v["width"], v["height"]) != ((2560, 1440) if rate == 60 else (1920, 1080))
    ):
        raise ValueError(f"Video clock or codec on {file}  {v}")
    if a["codec_name"] != "aac" or abs(float(a["duration"]) - n / rate) > 0.033:
        raise ValueError(f"Audio on {file}")
    if len(data["chapters"]) != len(CLOCK["chapters"]):
        raise ValueError("Chapter count")
    for x, y in zip(CLOCK["chapters"], data["chapters"]):
        if (
            y["tags"]["title"] != x["title"]
            or abs(float(y["start_time"]) - x["frame"] / 30) > 0.0011
        ):
            raise ValueError(f"Chapter times {x['id']}")
    if rate == 60:
        packets = probe(file, "-select_streams", "v", "-show_entries", "packet=pts,dts")["packets"]
        if sorted(p["pts"] for p in packets) != list(range(0, n * 256, 256)) or any(
            p["dts"] != (i - 2) * 256 for i, p in enumerate(packets)
        ):
            raise ValueError("Frame alignment")
        if data["streams"][2]["codec_name"] != "mov_text":
            raise ValueError("Subtitle track")
        ff("-i", file, "-map", "0:s:0", WORK / "extracted.srt")
        if (WORK / "extracted.srt").read_text().strip() != SRT.read_text().strip():
            raise ValueError("Exported captions changed during mux")
    print(
        file.relative_to(LAB),
        f"{file.stat().st_size / 1e6:.2f} MB",
        v["width"],
        v["height"],
        n,
        "frames",
        len(data["chapters"]),
        "chapters",
        flush=True,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--step", choices=["all", "text", "master", "web", "test"], default="all")
    a = p.parse_args()
    WEB.mkdir(exist_ok=True, parents=True)
    DIST.mkdir(exist_ok=True)
    if a.step in ("all", "text", "master"):
        timed()
    if a.step in ("all", "master"):
        assemble()
    if a.step in ("all", "web"):
        web()
    if a.step == "test":
        verify(DIST / VIDEO, 60)
        verify(WEB / VIDEO, 30)
