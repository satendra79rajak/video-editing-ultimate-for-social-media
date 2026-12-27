# Free Open-Source Video Editing Stack: Software, Repos, MCPs & Skills

Curated from verified GitHub repositories for social media video production (YouTube, Instagram Reels, Shorts, LinkedIn).

---

## 1. Free Open-Source Desktop & Browser Video Editors (GUI)

| Tool | Repo | License | Best For |
| :--- | :--- | :--- | :--- |
| **OpenCut** | https://github.com/OpenCut-app/OpenCut | MIT | Open-source CapCut alternative in the browser (multi-track, fast social edits) |
| **Kdenlive** | https://github.com/KDE/kdenlive | GPL-3.0 | Full desktop NLE: multi-track, proxy editing, keyframes, color grading, Whisper subtitles |
| **Shotcut** | https://github.com/mltframework/shotcut | GPL-3.0 | Stable cross-platform NLE powered by MLT |
| **LosslessCut** | https://github.com/mifi/lossless-cut | GPL-2.0 | Instant zero-re-encode trimming, cutting, and merging of huge video files |
| **Blender (VSE)** | https://github.com/blender/blender | GPL-2.0+ | 3D motion graphics, VFX compositing, tracking, and sequence editing |
| **HandBrake** | https://github.com/HandBrake/HandBrake | GPL-2.0 | High-quality compression & transcoding before upload |

---

## 2. Programmatic Video, Motion Graphics & Compositing Engines

| Engine | Repo | License | Best For |
| :--- | :--- | :--- | :--- |
| **HyperFrames** | https://github.com/heygen-com/hyperframes | Apache-2.0 | Write HTML/CSS/GSAP/media → deterministic MP4; built specifically for AI agents |
| **Remotion** | https://github.com/remotion-dev/remotion | Custom (Free for individuals & <=3-person teams) | React + TypeScript 60fps videos, Shorts templates, karaoke captions, data overlays |
| **Motion Canvas** | https://github.com/motion-canvas/motion-canvas | MIT | Procedural TypeScript 2D motion graphics & explainers with real-time editor |
| **Manim Community** | https://github.com/ManimCommunity/manim | MIT | Animated math, system architecture diagrams, and crisp black-canvas explainers |
| **MoviePy** | https://github.com/Zulko/moviepy | MIT | Python scriptable cuts, overlays, text, audio mixing, batch renders |
| **Editly** | https://github.com/mifi/editly | MIT | Declarative JSON/JS video assembly with slick transitions & audio |
| **FFmpeg** | https://github.com/FFmpeg/FFmpeg | LGPL/GPL | Core CLI engine under every pipeline (filters, codecs, cropping, burn-in) |

---

## 3. Free Video Editing MCP Servers (Connect to Claude / Cursor / Antigravity)

| MCP Server | Repo | Highlights |
| :--- | :--- | :--- |
| **KinoCut** | https://github.com/KyaniteLabs/kinocut | Guardrailed local video editing MCP + `kino` CLI (FFmpeg, HyperFrames, repurposing, review cards, audio sync) |
| **Video Audio MCP** | https://github.com/misbahsy/video-audio-mcp | FFmpeg MCP: trimming, concatenation, crossfade transitions, B-roll insertion, silence removal, audio mixing |
| **MCP Video Editor (59 tools)** | https://github.com/AISEO-VirtualabDigital/mcp-video-editor | CapCut + OpenCut + Blender MCP with timeline editing, effects, Remotion/FFmpeg render |
| **MCP Video Editor (Chroma Key)** | https://github.com/chandler767/mcp-video-editor | FFmpeg MCP including `apply_chroma_key` (green screen removal), overlays, transitions |
| **Video Editor MCP (FastMCP)** | https://github.com/akshat-1111/video_editor_mcp | 15 local FFmpeg tools via FastMCP |
| **Execute FFmpeg MCP** | https://github.com/kush36agrawal/video_editor_mcp | Validates and runs FFmpeg commands with progress tracking |

---

## 4. Background Removal, Video Matting & Segmentation

| Tool | Repo | Use Case |
| :--- | :--- | :--- |
| **MatAnyone 2** | https://github.com/pq-yang/matanyone2 | State-of-the-art human video matting (preserves hair & fine boundaries without segmentation artifacts) |
| **MatAnyone** | https://github.com/pq-yang/MatAnyone | Stable video matting with target assignment & consistent memory propagation |
| **RobustVideoMatting (RVM)** | https://github.com/PeterL1n/RobustVideoMatting | Real-time temporal human video matting (no green screen needed; PyTorch/ONNX/CoreML) |
| **Rembg** | https://github.com/danielgatis/rembg | Fast background removal for thumbnails, cutouts, stickers, and frame sequences |
| **ComfyUI-RMBG / SAM 2** | https://github.com/ComfyUI-Workflow/awesome-comfyui | Node-based RMBG-2.0, BiRefNet, SAM 2 object/person masking & background swap |

---

## 5. Auto-Captions, Silence Removal, Viral Clipping & Audio

| Category | Tool | Repo | What It Does |
| :--- | :--- | :--- | :--- |
| **Transcription** | **faster-whisper** | https://github.com/SYSTRAN/faster-whisper | 4x faster Whisper ASR (CPU/GPU, 8-bit quantization) |
| **Word Timestamps** | **WhisperX** | https://github.com/m-bain/whisperX | Word-level alignment + speaker diarization for Reels/Shorts karaoke captions |
| **Caption Themes** | **remotion-captions-themes** | https://github.com/vshukla7/remotion-captions-themes | Prebuilt `pop`, `karaoke`, `beast`, `hustle`, `soft-ai`, `kinetic-01` caption components |
| **Silence Removal** | **auto-editor** | https://github.com/WyattBlue/auto-editor | Automatically cuts dead air/pauses from talking-head & podcast videos |
| **Viral Clipping** | **OpenShorts** | https://github.com/mutonby/openshorts | Self-hosted Opus Clip alternative: AI highlight detection, face tracking, 9:16 + subtitles |
| **Viral Clipping** | **ClippyMe** | https://github.com/fralapo/clippyme | Long YouTube → 9:16 Shorts with active-speaker tracking & auto-subtitles |
| **Transcript Editor** | **MakeMyClip** | https://github.com/MakeMyClip/editor | Edit video by deleting text in transcript via local `whisper.cpp`, cuts repeated takes |
| **Audio Separation** | **Demucs** | https://github.com/facebookresearch/demucs | Separate vocals from noisy backgrounds/music cleanly |

---

## 6. Top Video Editing & Motion Graphics Agent Skills on GitHub

- **`zhuyansen/awesome-claude-video-skills`** (4.3k+ stars): https://github.com/zhuyansen/awesome-claude-video-skills — 180+ security-graded video/motion agent skills.
- **`remotion-dev/skills`** (10.2k+ stars): https://github.com/remotion-dev/skills — Official Remotion agent skills & best practices.
- **`heygen-com/hyperframes`** (`skills/hyperframes`): https://github.com/heygen-com/hyperframes — 10 core skills for HTML-to-MP4 editing, captions, overlays, and review snapshots.
- **`kajisho5/ffmpeg-skill`**: https://github.com/kajisho5/ffmpeg-skill — Natural-language FFmpeg editing, captions, vertical crop, pause removal, loudness, HTML review strip.
- **`haidrrrry/claude-remotion-skill`**: https://github.com/haidrrrry/claude-remotion-skill — Motion graphics, B-roll, captions, transitions, sound design + automatic visual inspection.
- **`iart-ai/motion-skills`** (3.7k stars): https://github.com/iart-ai/motion-skills — 56 motion design skills (kinetic typography, data-viz, transparent lower thirds, Three.js).
- **`social-media-skills/remotion-shorts-skill`**: https://github.com/social-media-skills/remotion-shorts-skill — Kinetic-text 1080x1920 Shorts/Reels with strict safe-area & hook checks.
- **`AgriciDaniel/claude-shorts`**: https://github.com/AgriciDaniel/claude-shorts — Interactive longform-to-shortform Remotion + FFmpeg workflow.
- **`wilwaldon/Claude-Code-Video-Toolkit`** (2.2k stars): https://github.com/wilwaldon/Claude-Code-Video-Toolkit — Remotion, Manim, screen recording, YouTube clipping, FFmpeg post-processing.
- **`browser-use/video-use`**: https://github.com/browser-use/video-use — Agent video editing craft & production rules.

---

## 7. Hugging Face Spaces & Open-Source AI Models (Voiceover, Matting, Video)

*(Prefer `.safetensors` weights when downloading models locally.)*

| Category | Hugging Face Space / Model | What It Does |
| :--- | :--- | :--- |
| **AI Voiceover (Lightweight & Fast)** | https://huggingface.co/spaces/hexgrad/Kokoro-TTS | **Kokoro-82M** — fast, natural, low-VRAM open-source TTS for Reels/Shorts narration |
| **AI Voiceover & Voice Cloning** | https://huggingface.co/spaces/Inferless/Open-Source-TTS-Gallary | Side-by-side open TTS: **F5-TTS**, **XTTS-v2** (multilingual), **Dia-1.6B**, **Chatterbox**, **Spark-TTS** |
| **Video Background Matting** | https://huggingface.co/spaces/PeiqingYang/MatAnyone | Interactive human video matting (clean hair/edges, exports foreground + alpha mask) |
| **Prompt-Based Video Matting** | https://huggingface.co/spaces/fffiloni/Video-Matting-Anything | Describe subject & background via text prompts to isolate & swap video backgrounds |
| **Hardcoded Subtitle / Watermark Removal** | https://huggingface.co/spaces/paulpang/video-subtitle-remover | AI pixel-inpainting to remove burned-in captions/text from clips |
| **Fast AI Video Generation** | https://huggingface.co/spaces/Lightricks/ltx-video-distilled | Open-source text/image-to-video B-roll generation |

---

## 8. Other Open-Source Platforms & Registries (GitLab, Docker Hub, PyPI, Glama/Smithery, CodePen)

| Platform | Verified Resources | Link |
| :--- | :--- | :--- |
| **Docker Hub** | **`linuxserver/faster-whisper`** (local Whisper server) · **`fedirz/faster-whisper-server`** · **`mcp/n8n`** (automation) | https://hub.docker.com/r/linuxserver/faster-whisper |
| **PyPI (Quick Local CLI)** | `pip install faster-whisper auto-editor moviepy rembg` | https://pypi.org/project/faster-whisper/ · https://pypi.org/project/auto-editor/ |
| **Glama & Smithery (MCP)** | **`suriyaprakash-25/mcp`** (YT Shorts + IG Reels OAuth uploader) · **`ext-faheem/veed-crawl`** (social video search) · safe-area & bitrate MCPs | https://glama.ai/mcp/servers?query=short+video · https://smithery.ai/servers/ext-faheem/veed-crawl |
| **GitLab** | **`tuba`** (`yt-dlp` + FFmpeg cutter) · **`noPause`** (pause remover) | https://gitlab.com/explore/projects/topics/instagram |
| **CodePen & Web Motion** | Public HTML/CSS/GSAP kinetic typography, glassmorphism cards, & UI motion snippets (drop directly into **HyperFrames** or **Remotion**) | https://codepen.io |
| **Codeberg / grep.app** | Privacy-first Git hosting & instant public code search for FFmpeg/Remotion/Shader recipes | https://codeberg.org · https://grep.app |

---

## 9. Social Media Page Viewing, Downloading & Video-Analysis MCPs

*(Also available as standalone skill `/download-social-media`)*

| Tool / MCP | Repo | What It Enables |
| :--- | :--- | :--- |
| **yt-dlp** | https://github.com/yt-dlp/yt-dlp | Inspect metadata & download Reels/Shorts/long videos/subtitles across 1,500+ sites (YT, IG, FB, TikTok, X) |
| **Instaloader** | https://github.com/instaloader/instaloader | Inspect & download public Instagram profiles, Reels, carousels, captions & JSON metadata |
| **gallery-dl** | https://github.com/mikf/gallery-dl | Download Instagram/X/Reddit carousels, photos & galleries |
| **Cobalt** | https://github.com/imputnet/cobalt | Self-hostable clean media saver (Web UI + API) for YT, IG, FB, TikTok, X |
| **Facebook Video Download API** | https://github.com/sh13y/Facebook-Video-Download-API | FastAPI + Docker service for `facebook.com/reel/...` & Watch videos |
| **MCP Video Analyzer** | https://github.com/guimatheus92/mcp-video-analyzer | 1-shot MCP: transcripts + key frames + OCR + metadata across YT, IG, FB, TikTok, X |
| **WatchReel** | https://github.com/chevgan/watchreel | Local video-analysis MCP with accurate OCR (`--ocr`), fast-flash detection (0.08–0.5s), zero hallucinated speech |
| **ClaudeTube** | https://github.com/thoughtpunch/claudetube | 59-tool MCP (`yt-dlp` + `faster-whisper` + on-demand frames) for 1,500+ sites |
| **yt-dlp-mcp** | https://github.com/kevinwatt/yt-dlp-mcp · https://github.com/manshaaazar/yt-dlp-mcp | Download video/audio, transcripts, search YT, sync playlists via MCP |
| **Video URL Analyzer MCP** | https://github.com/u2n4/video-url-analyzer-mcp | Analyze YT/TikTok/IG URLs via `yt-dlp -g` stream + FFmpeg frames |


