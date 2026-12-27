---
name: video-editing-ultimate-for-social-media
description: Max-level social media video editing & short-form retention engine for Instagram Reels, YouTube Shorts, TikTok, YouTube, and LinkedIn using 100% free open-source tools (FFmpeg single-pass pipelines, HyperFrames, Remotion, Motion Canvas, Manim, OpenCut, Kdenlive, MatAnyone 2, RobustVideoMatting, Rembg, faster-whisper, WhisperX, auto-editor, Demucs), viral Hormozi/Documentary animated word-level ASS captions, retention pacing & SFX layering, reverse-engineering & style cloning, free MCP servers, and low-spec PC / Google Colab / Kaggle cloud offload.
---
# Ultimate Social Media Video Editing v2.0 — Max-Level Short-Form Engine

End-to-end production skill engineered for **high-retention short-form content (Reels, Shorts, TikTok)** plus YouTube & LinkedIn—built for **100% free open-source tooling**, **1–2 minute single-pass FFmpeg renders**, **animated word-level captions**, **SFX/audio mastering**, **AI background matting**, **style cloning**, **free MCP servers**, and **8 GB non-GPU PC / Google Colab / Kaggle cloud offload**.

---

## Non-Negotiable Production Rules (Max-Retention Standard)

1. **Frame-0 & 0–3s Viral Hook Lock:** Frame 0 is the feed cover. Opening visual/title must be bold, `<= 8` words, high-contrast, with a visual change or motion interrupt within the first `1.5s`.
2. **Strict `1080x1920` Safe Zones:** Keep all primary text, headlines, and captions inside the safe box: `top >= 288px`, `bottom >= 672px`, `left >= 96px`, `right >= 192px` (for `.ass` with `PlayResY=1920`, use `MarginV=680` with `Alignment=2`).
3. **Pattern-Interrupt Cadence (Short-Form):** Never leave a static frame for >3 seconds. Insert a visual shift every `1.5–2.5s` in the first 10s (`2.5–3.5s` after): micro punch-in zoom (`1.0 → 1.07`), B-roll cutaway, kinetic text callout, SFX hit, or angle shift. See [short-form-retention-playbook.md](./references/short-form-retention-playbook.md).
4. **Anti-MoviePy Speed Rule (Single-Pass FFmpeg):** **Never** use MoviePy frame-by-frame Python loops for 1080x1920 renders (causes 1–2 hour render times on CPU). Always compile edits into **single-pass FFmpeg `-filter_complex`** (`-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -movflags +faststart -threads 0`)—renders 60–90s Reels in **30–120 seconds on CPU** (or 10–25s on Colab/Kaggle GPU via `h264_nvenc`).
5. **Hardware & Cloud Offload Guard:** On 8 GB RAM / non-GPU PCs, run light trims/prep/caption generation locally and offload heavy AI matting (`MatAnyone 2`, `RobustVideoMatting`), `Demucs`, `WhisperX large-v3`, and multi-layer renders to **Google Colab CPU / Kaggle 30 hrs/wk Free GPU**. Never burn Colab T4 GPU while editing code. See [low-spec-and-cloud-offload.md](./references/low-spec-and-cloud-offload.md).
6. **Broadcast-Grade Audio & SFX First:** Strip dead air (`auto-editor`), clean vocals (`Demucs`), normalize voice to **`-14 LUFS`** (`-1.5 dBTP`), sidechain-duck BGM (`-20 dB` under speech), and place crisp SFX (whoosh/pop/riser) on key visual beats.
7. **Mandatory Visual QA Before Delivery:** Always run `ffprobe` + generate a contact sheet (`bash scripts/social_video_prep.sh qa-strip final.mp4 qa_strip.jpg`) and inspect frames to confirm zero clipped captions, zero black frames, and clean sync.
8. **Fair Style Cloning & Model Safety:** Clone pacing, cut rhythm, framing, color palette, and caption curves—always swap in original/user-owned footage, scripts, music, and logos. Prefer `.safetensors` weights and inspect third-party install scripts before running.

---

## Mode Router: Pick the Fastest Pipeline

| Editing Goal | Best Free Tool / Bundled Script | Reference |
| :--- | :--- | :--- |
| **1-Command Short-Form Final Assembly** | `python3 scripts/shortform_autopilot.py` (crop + color + loudnorm + BGM duck + ASS burn + QA strip) | [ffmpeg-and-motion-recipes.md](./references/ffmpeg-and-motion-recipes.md) |
| **Hormozi / MrBeast / Doc Word Captions** | `faster-whisper` / `WhisperX` → `python3 scripts/word_captions_ass.py` (4 animated `.ass` themes) | [short-form-retention-playbook.md](./references/short-form-retention-playbook.md) |
| **Retention Pacing, Hooks & SFX Map** | 0–3s hook templates, 2s pattern-interrupt rhythm, looping outros, SFX mixing | [short-form-retention-playbook.md](./references/short-form-retention-playbook.md) |
| **8 GB PC / Colab / Kaggle Offload** | `scripts/colab_kaggle_runner.py` (CPU fast-FFmpeg + T4 `h264_nvenc` + Kaggle 30h/wk GPU) | [low-spec-and-cloud-offload.md](./references/low-spec-and-cloud-offload.md) |
| **Free Video Editing MCP Servers** | Ready JSON configs (`video-audio-mcp`, `ffmpeg-mcp-server`, `mnehmos.ffmpeg-llm.mcp`, `kinocut`) | [mcp-configs.json](./references/mcp-configs.json) & [tools-repos-mcps.md](./references/tools-repos-mcps.md) |
| **Motion Graphics & Kinetic Text** | HyperFrames (HTML→MP4), Remotion (React), Motion Canvas (TS), Manim (Python) | [tools-repos-mcps.md](./references/tools-repos-mcps.md) |
| **AI Background Removal / Matting** | `MatAnyone 2`, `RobustVideoMatting`, `Rembg`, FFmpeg `chromakey` + `despill` | [tools-repos-mcps.md](./references/tools-repos-mcps.md) |
| **Dead-Air Removal & Audio Mastering** | `auto-editor`, `Demucs`, `scripts/social_video_prep.sh` (`loudnorm`, `music-duck`) | [ffmpeg-and-motion-recipes.md](./references/ffmpeg-and-motion-recipes.md) |
| **Reverse-Engineer / Clone Any Reel or UI** | `reverse-video`, `hypit`, `reelmimic`, `openmotion`, `OpenMontage`, `webcloner` | [reverse-engineering-and-cloning.md](./references/reverse-engineering-and-cloning.md) |

---

## Max-Level 6-Step Short-Form Production Workflow

### Step 1: Inspect & Remove Dead Air (Fast Local / CPU)
```bash
bash scripts/social_video_prep.sh info raw.mp4
auto-editor raw.mp4 --margin 0.12sec -o tight.mp4
```
*(If noisy room audio: `demucs --two-stems=vocals tight.mp4` on Colab/Kaggle GPU.)*

### Step 2: Generate Animated Word-Level `.ass` Captions (Hormozi / Doc / Minimal)
1. Extract word timestamps via `faster-whisper` or `whisperx tight.mp4 --model medium --output_format json`.
2. Build animated `.ass` subtitles in strict safe zone (`MarginV=680`, max 3 words/chunk, active-word color pop + scale bounce):
```bash
python3 scripts/word_captions_ass.py --input transcript.json --output captions.ass --theme hormozi
# Themes: hormozi | documentary | beast | minimal
```

### Step 3: Reframe, Punch-Zoom & Background Swap (Optional)
- **9:16 Vertical Blur Pad:** `bash scripts/social_video_prep.sh vertical-pad tight.mp4 vertical.mp4`
- **Dynamic Micro Punch-Zoom (Retention Boost):** `bash scripts/social_video_prep.sh punch-zoom vertical.mp4 dynamic.mp4`
- **AI BG Removal (No Green Screen):** Run `RobustVideoMatting` or `MatAnyone 2` on Kaggle/Colab GPU via `scripts/colab_kaggle_runner.py`.

### Step 4: 1-Command Single-Pass Final Assembly (Audio + BGM Duck + Color + Captions + QA)
```bash
python3 scripts/shortform_autopilot.py \
  --video tight.mp4 \
  --bgm music.mp3 \
  --ass captions.ass \
  --output final_reel.mp4 \
  --qa qa_strip.jpg
```
Runs in **1 single FFmpeg pass** (`-preset veryfast -crf 20`, `-14 LUFS`, sidechain BGM ducking, subtle contrast/saturation punch, safe-zone captions, and auto `qa_strip.jpg`).

### Step 5: Programmatic Motion Graphics / Style Cloning (When Needed)
- **HTML/CSS/GSAP Motion & UI Promos:** **HyperFrames** (`heygen-com/hyperframes`).
- **React 60fps Templates & Data Overlays:** **Remotion** (`remotion-dev/remotion` + `vshukla7/remotion-captions-themes`).
- **Reference Reel Teardown → Clone:** Run `bash scripts/social_video_prep.sh scene-cuts ref.mp4 0.30` and follow [reverse-engineering-and-cloning.md](./references/reverse-engineering-and-cloning.md).

### Step 6: Mandatory Visual QA & Export Check
Inspect `qa_strip.jpg` and verify:
- Opening Frame 0 looks like a clickable thumbnail (`<= 8` words).
- Zero caption overlap with Reels/Shorts bottom-right UI icons.
- Audio peaks cleanly at `-14 LUFS` with zero clipping or sync drift.
- Length matches platform sweet spot (`15–45s` Reels, `<= 59s` Shorts, or `90–135s` high-retention documentary).