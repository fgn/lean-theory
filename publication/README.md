# Making Theory Builder

Open `index.html` at the repository root in a modern browser. It contains the illustrated report, a searchable library, the captioned film and both downloadable archives. It works offline.

Run the commands below from the repository root. You can check the research and build both archives from a clone. The offline page also contains the published web movie, captions and poster. The editable master and individual voice tracks are excluded from this public edition.

## Source map

| What to inspect | File or directory |
| --- | --- |
| The original findings and limitations | [Report](../REPORT.md), [research](../research/), [recorded evidence](../evidence/README.md) |
| The four Codex skills | [Installation and prompts](../skills/README.md) and [the coordinator](../skills/theory-builder/SKILL.md) |
| Reusable tasks and coordinator controls | [Evaluation guide](../evals/README.md) and [public briefs](../evals/briefs/) |
| Where the displayed values come from | [Lean program](Probe.lean), [30 rows](probe.txt), [checks against the evidence](facts.py) |
| Page content, assembly and browser checks | [Text](content.py), [templates, styles and JavaScript](site/), [reader](library.py), [build](build.py), [tests](check_page.py) |
| Print edition | [Typesetter](print_report.py) and [print styles](site/print.css) |
| Jaro figures | [Four images and post text](jaro/share.md) and [the drawing code](jaro/cards.cjs) |
| Swallow and frog | [Original PNG](site/assets/bird-and-frog.png) and [generation record](site/assets/illustration.md) |
| Spoken text and timing | [Script](film/script.py), [alignment](film/voice.py), [sound and original music](film/sound.py) |
| Animation and delivery | [Mojo-Manim scenes](film/scenes.py), [drawing helpers](film/motion.py), [render command](film/render.sh), [media assembly](film/media.py) |

Run `python3 publication/restore.py` on a clean clone, then run `make package` before you rebuild the publication. The page builder compares the study archive with the source files and checks internal links.

## Redraw the Jaro figures

The PNGs are ready to share. To edit them, use Node 20 or later with Chrome and the Inter Display, Bitstream Charter and JetBrains Mono fonts. Set `CHROME` if Chrome is outside `/usr/bin/google-chrome`. The drawing code calculates medians from the twelve trials in [paths.tsv](../experiments/jaro/cursors/samples/paths.tsv) and checks margins and text overlap.

```sh
npm install --prefix .work/jaro --no-save --ignore-scripts playwright-core@1.66.0
NODE_PATH="$PWD/.work/jaro/node_modules" node publication/jaro/cards.cjs
```

## Check the research separately

The [study guide](../README.md) describes the demo and replay. On a POSIX host with Python 3.12, `make check` checks stored results and runs tests. With Lean, Lake and leanchecker 4.36.0 available, `make verify` also checks proofs. Reproduce the worker table independently with these commands.

```sh
(cd formal && lake build && lake env lean --run ../publication/Probe.lean > ../probe-replay.txt)
diff -u publication/probe.txt probe-replay.txt
```

The publication uses the retained formal models, laboratory tasks and study artifacts. A separate implementation comparison and its measurements are excluded from this public edition.

## Rebuild the static editions

[restore.py](restore.py) restores the published web movie, poster, archives and captions from the tracked offline page. It copies the retained [timeline](film/timeline.json) into the working directory. Existing files with different bytes stop restoration. On a clean clone, restore these inputs before you run `make package`. Rebuild the archives after any source change.

The tested environment used Linux x86-64, Python 3.12, Node.js 24 and npm 11. Installing missing build dependencies requires connectivity or a local package cache. The browser never runs Python, Lean, Node.js or Mojo.

```sh
python3 publication/restore.py
make package
python3 -m venv .work/publish/venv
. .work/publish/venv/bin/activate
python -m pip install -r publication/requirements.txt
mkdir -p .work/publish/tools
cp publication/package*.json .work/publish/tools/
npm ci --prefix .work/publish/tools --ignore-scripts --no-audit --no-fund
python publication/facts.py
python publication/build.py
```

The build produces the single file and **dist/theory-builder-site.zip**. The latter is a two-file edition for static hosting with a separate 1080p MP4. Keep both files together. No deployment occurs. The reading copy has all the same content.

## Check the interface and print the report

```sh
python -m pip install -r publication/requirements-check.txt
python publication/check_page.py
python publication/print_report.py
```

The default browser path is `/usr/bin/google-chrome`. Set `CHROME` to the executable if needed. The tests exercise offline playback, navigation, responsive layouts, data controls, exact downloads and an automated accessibility check. The PDF uses Chromium and checks its destinations and page numbering. Browser versions can affect pagination. The additional test engines need Playwright's own browser downloads and system libraries.

```sh
python -m playwright install firefox webkit
for browser in firefox webkit
do
  python publication/check_page.py --engine "$browser" --steps video,files,results,sections,library,layout,mobile
done
```

## Inspect or remake the film

The edited 361.033-second film uses an integer 30 Hz timeline. Each tick spans two 60 Hz master frames. The eight chapter starts and 146 English captions share the same clock. A separate implementation-study segment was cut from chapter seven. The published MP4 retains the other sections, including the distinction between a checked theorem and a transport assumption. Its audio and video were re-encoded after the cut. The timeline records retained caption and scene positions, not individual voice-track durations.

With FFmpeg and ffprobe on the path, check the exported streams, packet times, subtitles and chapter boundaries without rendering. A new master and mix require regenerated narration. The production used FFmpeg 6.1.1 with libx264 and AAC.

```sh
python -c 'import sys; sys.path.insert(0,"publication/film"); from media import verify, WEB, VIDEO; verify(WEB / VIDEO, 30)'
python -m pip install -r publication/requirements-film.txt
python publication/film/voice.py
python publication/film/sound.py
```

The renderer expects the **mojo_manim** package in the sibling **mojo-manim** directory. The original production used commit `5abee30a3fb60b8d179bd3ce2a52962df000165d`. Rendering uses Linux x86-64, Pixi, a C compiler, Mojo 1.2.0, MAX 26.7.0 and Manim Community 0.21.0. The HTML fonts are embedded and their notices are in the reader. The render script uses the accompanying Inter and JetBrains Mono fonts via a local Fontconfig configuration. This production used an NVIDIA GPU and x264. Other machines can differ in font rasterization, encoding or render time.

```sh
(cd ../mojo-manim && pixi install)
bash publication/film/render.sh master 1 2 3 4 5 6 7 8 Cover
python publication/film/media.py
python publication/build.py
```

Use `preview 2` in place of `master 1 2 3 4 5 6 7 8 Cover` for a single 720p draft of chapter two. `MOJO_ENV` can point to an existing compatible environment. `WORKERS` defaults to two. The renderer copies the package into **.work/publish/mojo** on first use to isolate compiled files. The assembly script uses original H.264 frames and checks their timing. Changing the script length can require retiming scenes and their tests.

### Optional new narration

The English voice was synthesized locally with Kokoro using the weighted voice styles in [voice.py](film/voice.py). The independent transcript check used faster-whisper. The public edition includes the spoken script and retained caption timings. To generate new speech, install `publication/requirements-voice.txt` in addition to the film requirements. Place these optional files in **.work/publish/models**.

- [Kokoro model files v1.0](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) supply `kokoro-v1.0.onnx` and `voices-v1.0.bin`.
- [Systran faster-whisper-base.en](https://huggingface.co/Systran/faster-whisper-base.en/tree/main) supplies `config.json`, `model.bin`, `tokenizer.json` and `vocabulary.txt` for the **asr** subdirectory.

Run `python publication/film/voice.py`, review the changed cues and remake the sound and affected scenes. The script checks the model weight hashes before synthesis. `python publication/film/listen.py dist/theory-builder.mp4 --takes` transcribes the finished mix for comparison. Speech recognition can change spelling or mishear words, so use the reviewed transcript for reading.
