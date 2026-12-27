#!/usr/bin/env python3
"""Generate animated word-level .ass subtitles (Hormozi, Documentary, Beast, Minimal)
for 1080x1920 vertical short-form videos inside strict Reels/Shorts safe zones.

Supports WhisperX / faster-whisper JSON (segments[].words[]) or plain SRT files.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Dict, List, Tuple

THEMES: Dict[str, Dict[str, str]] = {
    "hormozi": {
        "font": "Montserrat ExtraBold",
        "size": "84",
        "primary": "&H00FFFFFF",      # White
        "highlight": "&H0015CCFA",    # Vibrant Yellow (#FACC15 in BGR)
        "outline": "&H00000000",
        "outline_w": "7",
        "shadow": "4",
        "margin_v": "680",
        "uppercase": "true",
    },
    "documentary": {
        "font": "Inter Bold",
        "size": "72",
        "primary": "&H00F8FAFC",      # Crisp Off-White
        "highlight": "&H00A6B814",    # Electric Teal (#14B8A6 in BGR)
        "outline": "&H00101218",
        "outline_w": "5",
        "shadow": "3",
        "margin_v": "680",
        "uppercase": "false",
    },
    "beast": {
        "font": "Impact",
        "size": "92",
        "primary": "&H00FFFFFF",
        "highlight": "&H0000E5FF",    # Bright Gold
        "outline": "&H00000000",
        "outline_w": "8",
        "shadow": "5",
        "margin_v": "700",
        "uppercase": "true",
    },
    "minimal": {
        "font": "Inter SemiBold",
        "size": "64",
        "primary": "&H00E2E8F0",
        "highlight": "&H00FFFFFF",
        "outline": "&H000B0E14",
        "outline_w": "3",
        "shadow": "2",
        "margin_v": "680",
        "uppercase": "false",
    },
}


def fmt_ass_time(sec: float) -> str:
    sec = max(0.0, float(sec))
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    cs = int(round((sec - int(sec)) * 100))
    if cs >= 100:
        cs = 99
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def _parse_srt_time(ts: str) -> float:
    h, m, rest = ts.strip().split(":")
    s, ms = rest.replace(".", ",").split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def load_words(input_path: Path) -> List[Dict[str, float | str]]:
    text = input_path.read_text(encoding="utf-8")
    if input_path.suffix.lower() == ".json":
        data = json.loads(text)
        words: List[Dict[str, float | str]] = []
        if isinstance(data, list):
            # Direct list of word dicts
            for w in data:
                if "word" in w and "start" in w and "end" in w:
                    words.append({"word": str(w["word"]).strip(), "start": float(w["start"]), "end": float(w["end"])})
        elif isinstance(data, dict):
            for seg in data.get("segments", []):
                seg_words = seg.get("words") or []
                if seg_words:
                    for w in seg_words:
                        tok = str(w.get("word", "")).strip()
                        if tok and "start" in w and "end" in w:
                            words.append({"word": tok, "start": float(w["start"]), "end": float(w["end"])})
                else:
                    # Fallback: split segment text evenly across segment duration
                    tokens = str(seg.get("text", "")).strip().split()
                    if not tokens:
                        continue
                    s0, s1 = float(seg.get("start", 0.0)), float(seg.get("end", 1.0))
                    step = max(0.05, (s1 - s0) / len(tokens))
                    for i, tok in enumerate(tokens):
                        words.append({"word": tok, "start": s0 + i * step, "end": s0 + (i + 1) * step})
        return words

    # SRT fallback: distribute word timings evenly per cue
    words = []
    blocks = re.split(r"\r?\n\r?\n", text.strip())
    for blk in blocks:
        lines = [ln.strip() for ln in blk.splitlines() if ln.strip()]
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        t_start, t_end = lines[1].split("-->")
        s0, s1 = _parse_srt_time(t_start), _parse_srt_time(t_end)
        cue_tokens = " ".join(lines[2:]).split()
        if not cue_tokens:
            continue
        step = max(0.05, (s1 - s0) / len(cue_tokens))
        for i, tok in enumerate(cue_tokens):
            words.append({"word": tok, "start": s0 + i * step, "end": s0 + (i + 1) * step})
    return words


def chunk_words(words: List[Dict[str, float | str]], max_words: int = 3) -> List[List[Dict[str, float | str]]]:
    chunks: List[List[Dict[str, float | str]]] = []
    buf: List[Dict[str, float | str]] = []
    for w in words:
        buf.append(w)
        tok = str(w["word"])
        if len(buf) >= max_words or tok.endswith((".", "?", "!", ",")):
            chunks.append(buf)
            buf = []
    if buf:
        # Prevent single orphan word at the very end by merging into previous chunk if <= 3 words
        if len(buf) == 1 and chunks and len(chunks[-1]) < 4:
            chunks[-1].extend(buf)
        else:
            chunks.append(buf)
    return chunks


def build_ass(words: List[Dict[str, float | str]], theme_name: str = "hormozi", max_words: int = 3) -> str:
    t = THEMES.get(theme_name, THEMES["hormozi"])
    upper = t["uppercase"] == "true"

    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,{t['font']},{t['size']},{t['primary']},&H000000FF,{t['outline']},&H80000000,-1,0,0,0,100,100,0,0,1,{t['outline_w']},{t['shadow']},2,110,192,{t['margin_v']},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events: List[str] = []
    for chunk in chunk_words(words, max_words=max_words):
        for active_idx, active_w in enumerate(chunk):
            start_ts = fmt_ass_time(float(active_w["start"]))
            end_ts = fmt_ass_time(float(active_w["end"]))
            parts: List[str] = []
            for idx, w in enumerate(chunk):
                txt = str(w["word"]).replace("{", "").replace("}", "")
                if upper:
                    txt = txt.upper()
                if idx == active_idx:
                    # Pop scale animation + active color highlight
                    parts.append(
                        f"{{\\c{t['highlight']}\\fscx114\\fscy114\\t(0,90,\\fscx100\\fscy100)}}{txt}{{\\r}}"
                    )
                else:
                    parts.append(txt)
            line_text = " ".join(parts)
            events.append(f"Dialogue: 0,{start_ts},{end_ts},Default,,0,0,0,,{line_text}")

    return header + "\n".join(events) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate animated word-level .ass captions for 9:16 Reels/Shorts.")
    parser.add_argument("--input", required=True, help="WhisperX/faster-whisper JSON or SRT file")
    parser.add_argument("--output", required=True, help="Output .ass file path")
    parser.add_argument("--theme", default="hormozi", choices=list(THEMES.keys()))
    parser.add_argument("--max-words", type=int, default=3, help="Max words per caption chunk (default: 3)")
    args = parser.parse_args()

    words = load_words(Path(args.input))
    if not words:
        raise SystemExit("No words found in input transcript.")

    ass_content = build_ass(words, theme_name=args.theme, max_words=args.max_words)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ass_content, encoding="utf-8")
    print(f"Generated {out_path} ({len(words)} words, theme={args.theme})")


if __name__ == "__main__":
    main()
