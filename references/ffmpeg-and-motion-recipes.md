# FFmpeg, Motion Graphics, Matting & Caption Recipes

Tested command patterns and platform specs for social media video production.

---

## 1. Platform Export Specs & Safe Zones

| Platform | Aspect | Resolution | Max Length | Audio Target | Safe Zone Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **YouTube Long-Form** | `16:9` | `1920x1080` or `3840x2160` | 12h | `-14 LUFS` | Keep lower-thirds above bottom scrub bar (~10%) |
| **YouTube Shorts** | `9:16` | `1080x1920` | `<=59s` (safe for audio claims) | `-14 LUFS` | Avoid bottom ~35% & right-edge action icons |
| **Instagram Reels** | `9:16` | `1080x1920` | 90s–3m (15–45s sweet spot) | `-14 LUFS` | Center safe box: `top>=288px, bottom>=672px, left>=96px, right>=192px` |
| **Instagram Feed / Carousel** | `4:5` | `1080x1350` | 60s video / 10 slides | `-14 LUFS` | No harsh white borders; test mobile crop |
| **LinkedIn Video** | `16:9` / `4:5` / `1:1` | `1920x1080` / `1080x1350` | `<=10 min` | `-14 LUFS` | Always burn captions (many watch muted on mobile/desktop) |

---

## 2. FFmpeg Production Recipes

### A. Fast Lossless Trim (Zero Quality Loss)
```bash
ffmpeg -ss 00:01:12 -to 00:02:05 -i raw.mp4 -c copy trimmed.mp4
```

### B. 16:9 → 9:16 Vertical with Blurred Background Pad
```bash
ffmpeg -i input_16x9.mp4 -filter_complex \
  "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=25:5[bg]; \
   [0:v]scale=1080:-2[fg]; \
   [bg][fg]overlay=(W-w)/2:(H-h)/2" \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart vertical_padded.mp4
```

### C. 16:9 → 9:16 Center Crop (Talking Head Centered)
```bash
ffmpeg -i input_16x9.mp4 -vf "crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart vertical_crop.mp4
```

### D. Audio Mastering: Loudness (`-14 LUFS`) + Music Auto-Ducking
Single track loudness normalization:
```bash
ffmpeg -i input.mp4 -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:v copy -c:a aac -b:a 192k normalized.mp4
```
Duck background music automatically when voice speaks:
```bash
ffmpeg -i voice_video.mp4 -i bg_music.mp3 -filter_complex \
  "[1:a]volume=0.22[music]; \
   [music][0:a]sidechaincompress=threshold=0.02:ratio=6:attack=50:release=400[ducked]; \
   [0:a][ducked]amix=inputs=2:duration=first:dropout_transition=2[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k mixed.mp4
```

### E. Green Screen / Chroma Key Removal + Background Swap
```bash
ffmpeg -i bg_loop.mp4 -i greenscreen_fg.mp4 -filter_complex \
  "[1:v]chromakey=0x00FF00:0.14:0.08,despill=type=green[fg]; \
   [0:v][fg]overlay=(W-w)/2:(H-h)/2:shortest=1" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k composited.mp4
```

### F. Burn-In Styled Captions (ASS / SRT in Vertical Safe Area)
Use `.ass` for full styling (font, outline, highlight box, safe vertical margin) or SRT with `force_style`:
```bash
ffmpeg -i vertical.mp4 -vf "ass=captions.ass" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart captioned.mp4
```
*(For `1080x1920` `.ass` PlayResX=1080, PlayResY=1920, set `Alignment=2` and `MarginV=680` so subtitles sit cleanly above the Instagram/TikTok/Shorts bottom overlay.)*

### G. Animated Lower-Third / Hook Text Banner (FFmpeg `drawtext`)
```bash
ffmpeg -i input.mp4 -vf \
  "drawtext=text='3 Mistakes Killing Your Reach':fontsize=58:fontcolor=white:box=1:boxcolor=black@0.75:boxborderw=22:x=(w-text_w)/2:y=320:enable='between(t,0,3.2)'" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy hook_banner.mp4
```

### H. Visual QA Contact Sheet (Inspect Before Delivering)
```bash
ffmpeg -i final.mp4 -vf "fps=1,scale=360:-1,tile=6x4" -frames:v 1 qa_strip.jpg
```

---

## 3. Silence Removal & Auto-Captions Workflow

1. **Remove pauses/dead air:**
   ```bash
   auto-editor raw.mp4 --margin 0.15sec -o tight.mp4
   ```
2. **Generate word-level timestamps (WhisperX):**
   ```bash
   whisperx tight.mp4 --model large-v3 --output_format all --output_dir ./subs
   ```
3. **Feed word JSON into Remotion (`vshukla7/remotion-captions-themes`)** or convert `.srt` → `.ass` with active-word highlighting for high-retention Reels/Shorts.

---

## 4. AI Video Background Removal (No Green Screen)

- **Best overall human edge quality (hair/motion):** `pq-yang/matanyone2` (or `pq-yang/MatAnyone`)
- **Fast real-time pipeline:** `PeterL1n/RobustVideoMatting` (`inference.py --variant mobilenetv3 --output-type video --output-composition out.mp4`) → outputs clean foreground/alpha matte ready to composite over any B-roll, screen recording, or Motion Canvas/Remotion canvas.
- **Thumbnails & static overlays:** `rembg i thumb.png thumb_nobg.png`
