#!/usr/bin/env python3
"""1-Command Single-Pass Short-Form Assembler (Zero MoviePy lag).

Combines:
- 9:16 vertical crop/scale (1080x1920)
- Subtle cinematic contrast & saturation punch
- Optional .ass animated caption burn-in
- -14 LUFS voice mastering + optional sidechain BGM ducking
- Auto GPU (h264_nvenc) vs Fast CPU (libx264 veryfast) detection
- Automatic QA contact sheet (qa_strip.jpg)
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path
from typing import List


def has_nvenc() -> bool:
    try:
        res = subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True, timeout=5)
        return "h264_nvenc" in res.stdout
    except Exception:
        return False


def build_ffmpeg_command(
    video: str,
    output: str,
    bgm: str | None = None,
    bgm_vol: float = 0.20,
    ass_path: str | None = None,
    use_gpu: bool = False,
) -> List[str]:
    cmd: List[str] = ["ffmpeg", "-y", "-i", video]
    if bgm:
        cmd.extend(["-stream_loop", "-1", "-i", bgm])

    v_filters = [
        "scale=1080:1920:force_original_aspect_ratio=increase",
        "crop=1080:1920",
        "eq=contrast=1.05:saturation=1.08",
    ]
    if ass_path:
        # Escape colons/backslashes for FFmpeg ass filter
        safe_ass = str(ass_path).replace("\\", "/").replace(":", "\\:")
        v_filters.append(f"ass='{safe_ass}'")

    v_chain = f"[0:v]{','.join(v_filters)}[vout]"

    if bgm:
        a_chain = (
            f"[0:a]highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11[vnorm];"
            f"[1:a]volume={bgm_vol}[music];"
            f"[music][vnorm]sidechaincompress=threshold=0.02:ratio=6:attack=40:release=350[ducked];"
            f"[vnorm][ducked]amix=inputs=2:duration=first:dropout_transition=2[aout]"
        )
    else:
        a_chain = "[0:a]highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"

    cmd.extend(["-filter_complex", f"{v_chain};{a_chain}", "-map", "[vout]", "-map", "[aout]"])

    if use_gpu:
        cmd.extend(["-c:v", "h264_nvenc", "-preset", "p4", "-cq", "21", "-pix_fmt", "yuv420p"])
    else:
        cmd.extend(["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "0"])

    cmd.extend(["-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", output])
    return cmd


def main() -> None:
    parser = argparse.ArgumentParser(description="Single-pass fast FFmpeg short-form Reel/Short assembler.")
    parser.add_argument("--video", required=True, help="Input video file")
    parser.add_argument("--output", required=True, help="Output final MP4 file")
    parser.add_argument("--bgm", default=None, help="Optional background music MP3/WAV")
    parser.add_argument("--bgm-vol", type=float, default=0.20, help="BGM base volume (default 0.20)")
    parser.add_argument("--ass", default=None, help="Optional .ass animated subtitle file")
    parser.add_argument("--qa", default=None, help="Optional output path for QA contact sheet (e.g. qa_strip.jpg)")
    parser.add_argument("--dry-run", action="store_true", help="Print FFmpeg command without executing")
    args = parser.parse_args()

    if not args.dry_run and not shutil.which("ffmpeg"):
        raise SystemExit("Error: ffmpeg is required on PATH.")

    gpu_ok = False if args.dry_run else has_nvenc()
    cmd = build_ffmpeg_command(
        video=args.video,
        output=args.output,
        bgm=args.bgm,
        bgm_vol=args.bgm_vol,
        ass_path=args.ass,
        use_gpu=gpu_ok,
    )

    if args.dry_run:
        print("DRY_RUN_CMD:", " ".join(cmd))
        return

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(cmd, check=True)
    print(f"Rendered: {args.output} (encoder={'h264_nvenc' if gpu_ok else 'libx264 veryfast'})")

    if args.qa:
        qa_cmd = [
            "ffmpeg", "-y", "-i", args.output,
            "-vf", "fps=1,scale=360:-1,tile=6x4", "-frames:v", "1", args.qa,
        ]
        subprocess.run(qa_cmd, check=True)
        print(f"QA Strip Saved: {args.qa}")


if __name__ == "__main__":
    main()
