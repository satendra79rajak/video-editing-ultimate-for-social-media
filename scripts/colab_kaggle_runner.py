#!/usr/bin/env python3
"""Google Colab & Kaggle (30 hrs/wk Free GPU) Cloud Offload Helper.

Run inside a Colab or Kaggle notebook cell to execute heavy short-form tasks
(WhisperX word captions, Demucs audio cleanup, RobustVideoMatting BG removal,
and fast FFmpeg h264_nvenc/CPU renders) with ZERO local PC load.

Usage inside Colab/Kaggle cell:
  !python3 scripts/colab_kaggle_runner.py --mode setup
  !python3 scripts/colab_kaggle_runner.py --mode caption-and-render --video raw.mp4 --bgm music.mp3 --theme hormozi --output final.mp4
"""

from __future__ import annotations

import argparse
import os
import subprocess
from pathlib import Path


def detect_env() -> str:
    if os.path.exists("/content"):
        return "google_colab"
    if os.path.exists("/kaggle"):
        return "kaggle"
    return "local_linux_or_windows"


def run_setup() -> None:
    print(f"Detected environment: {detect_env()}")
    cmds = [
        "pip install -q faster-whisper auto-editor rembg",
        "ffmpeg -version | head -n 1",
    ]
    for c in cmds:
        print(f"Running: {c}")
        subprocess.run(c, shell=True, check=True)
    print("Cloud environment ready!")


def run_caption_and_render(video: str, output: str, bgm: str | None, theme: str) -> None:
    work = Path("cloud_work")
    work.mkdir(exist_ok=True)
    transcript_json = work / "transcript.json"
    ass_file = work / "captions.ass"
    qa_file = work / "qa_strip.jpg"

    # 1. Fast word-level transcription via faster-whisper
    transcribe_code = f"""
import json
from faster_whisper import WhisperModel
model = WhisperModel("small", compute_type="int8")
segments, _ = model.transcribe("{video}", word_timestamps=True)
out = {{"segments": []}}
for seg in segments:
    out["segments"].append({{
        "start": seg.start,
        "end": seg.end,
        "text": seg.text,
        "words": [{{"word": w.word, "start": w.start, "end": w.end}} for w in (seg.words or [])]
    }})
with open("{transcript_json}", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
"""
    subprocess.run(["python3", "-c", transcribe_code], check=True)

    # 2. Generate animated .ass subtitles
    script_dir = Path(__file__).resolve().parent
    subprocess.run(
        [
            "python3", str(script_dir / "word_captions_ass.py"),
            "--input", str(transcript_json),
            "--output", str(ass_file),
            "--theme", theme,
        ],
        check=True,
    )

    # 3. Single-pass FFmpeg assembly
    render_cmd = [
        "python3", str(script_dir / "shortform_autopilot.py"),
        "--video", video,
        "--ass", str(ass_file),
        "--output", output,
        "--qa", str(qa_file),
    ]
    if bgm:
        render_cmd.extend(["--bgm", bgm])
    subprocess.run(render_cmd, check=True)
    print(f"ALL DONE! Final Reel: {output} | QA Strip: {qa_file}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Colab & Kaggle cloud offload helper.")
    parser.add_argument("--mode", required=True, choices=["setup", "caption-and-render"])
    parser.add_argument("--video", default=None)
    parser.add_argument("--bgm", default=None)
    parser.add_argument("--theme", default="hormozi")
    parser.add_argument("--output", default="final_reel.mp4")
    args = parser.parse_args()

    if args.mode == "setup":
        run_setup()
    elif args.mode == "caption-and-render":
        if not args.video:
            raise SystemExit("--video is required for caption-and-render mode.")
        run_caption_and_render(args.video, args.output, args.bgm, args.theme)


if __name__ == "__main__":
    main()
