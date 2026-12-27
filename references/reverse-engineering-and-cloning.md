# Video Reverse-Engineering, Style Cloning & Page Cloning Skills

Complete open-source toolkit for tearing down any Reel/YouTube video, copying its editing/motion style with your own assets, and cloning any web page/UI (for brand replicas or promo videos).

> **Fair-Use & Originality Rule:** Clone **structure, pacing, shot rhythm, typography, color tokens, transitions, and animation curves**—never steal someone else's copyrighted footage, voice, music, logos, or brand identity.

---

## 1. Video & Reel Reverse-Engineering Skills (Teardown → `style.json`)

| Repo | License | What It Extracts & Produces |
| :--- | :--- | :--- |
| **[kelano86/reverse-video](https://github.com/kelano86/reverse-video)** | MIT | 100% local & free. Produces a 12-section `teardown.md` + machine-readable `style.json`: cuts/min & cut types (OpenCV), camera push-ins/snap-zooms, YuNet face framing, `faster-whisper` WPM & hook timing, RapidOCR caption placement/colors, Lab k-means palette, FFmpeg EBU R128 + Demucs + AST/CLAP SFX detection, and YouTube most-replayed curve. |
| **[sharon-laicc/viral-video-decomposer](https://github.com/sharon-laicc/viral-video-decomposer)** | Open Source | Breaks hot short videos into shot-by-shot analysis, reusable production blueprints, and AI-ready briefs. |
| **[zhenbai123/GPT-code-video-skills](https://github.com/zhenbai123/GPT-code-video-skills)** | Open Source | Zero-dependency video reverse-engineering, 4-layer `VIDEO.md` spec, and high-fidelity code animation replication. |
| **[social-media-skills/skills (`viral-reverse-engineering`)](https://github.com/social-media-skills/skills)** | MIT | Structural teardown of why a post/Reel worked (hook, curiosity loop, retention beats, payoff). |

---

## 2. Reel & Video Style Cloning Skills (Copy Any Edit / Motion Style)

| Repo | Highlights | Best For |
| :--- | :--- | :--- |
| **[hypit-ai/hypit](https://github.com/hypit-ai/hypit)** | 33.5k+ stars · Compiles any reference video into word-anchored `SVML` workflow (footage, captions, B-roll, effects) so you can swap face, script, and B-roll to ship 100 variants. | High-volume viral Reels/Shorts cloning |
| **[edenfunf/reelmimic](https://github.com/edenfunf/reelmimic)** | 2.1k+ stars · Takes a local clip or YouTube link → extracts editing rhythm, shot lengths, transitions, framing, colors, camera moves → multi-agent rebuilds an original animation in that style. | Copying 2D/animated Reel styles with zero copied assets |
| **[nexu-io/openmotion](https://github.com/nexu-io/openmotion)** | 20.9k+ stars · Turns any reference video into editable motion graphics with your brand kit (300+ `Motion.md` guides). | Branded motion graphics & CapCut/Motion alternative |
| **[OpenMontageInc/OpenMontage](https://github.com/openmontageinc/openmontage)** | 91k+ stars · Paste a YouTube/Short/Reel/TikTok reference → compiles a grounded Remotion or HyperFrames production plan. | End-to-end reference-driven video production |
| **[Romeoonchain/recut](https://github.com/Romeoonchain/recut)** | Learns any creator's editing style and recuts your own raw clips to match that pacing and rhythm. | Talking-head & creator edit cloning |
| **[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)** | 6.5k+ stars (MIT) · Recreates visual styles of 100+ viral YouTube 3D & animation channels (Vox, etc.) in pure Three.js & Canvas ($0 AI video cost). | Faceless YouTube explainers & 3D motion cloning |
| **[motalim-ai/motion-starter-kit](https://github.com/motalim-ai/motion-starter-kit)** | Generates Remotion motion-graphics projects from any reference video (supports Claude Code, Codex, Antigravity). | Remotion style cloning |
| **[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)** | 113.7k+ stars (Apache-2.0) · Edit footage or remake any video/HTML layout deterministically to MP4. | HTML/GSAP video remakes & UI promos |
| **`mrpaidsocial-video-editor-agent`** (in [awesome-ai-creator-stack](https://github.com/Wellux/awesome-ai-creator-stack)) | Short-form editing skill pack including reference style cloning. | Paid social / ad creative variants |

---

## 3. Page / Website / UI Cloning Skills (For Brand Sites & Product Promo Videos)

Use these to reverse-engineer any landing page or web app UI, extract its exact `design-dna.json` (fonts, computed CSS, colors, GSAP/Framer Motion animations), swap in your brand, and optionally render animated UI promos in HyperFrames/Remotion:

| Repo | License | Workflow |
| :--- | :--- | :--- |
| **[veyralabsgroup/webcloner](https://github.com/veyralabsgroup/webcloner)** | MIT | 6-phase visual cloning: recon (`extract-styles.mjs`), foundation, section specs, parallel build, assembly, and automated pixel-diff QA loop (`compare.mjs` + `visual-loop.mjs`) + GSAP/Framer Motion animation playbook. |
| **[Jane-xiaoer/claude-skill-web-clone](https://github.com/Jane-xiaoer/claude-skill-web-clone)** | Open Source | "Real source first" methodology for static, React/Next.js, and WebGL/Three.js sites + `design-dna.json` rebrand mode ("keep the DNA, swap the content"). |
| **[JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template)** | Open Source | Portable `.agents/skills/clone-website/` (Map → Observe → Build → Compare) into clean Next.js components. |
| **[drshailesh88/ui-cloner-skill](https://github.com/drshailesh88/ui-cloner-skill)** | Open Source | 5-phase pipeline: Site DNA extraction → Brand Interview → Merge Spec → Build → Visual Iterator. |
| **[Mood-Global-Services/How-to-Clone-Website---Claude-Skills](https://github.com/Mood-Global-Services/How-to-Clone-Website---Claude-Skills)** | Open Source | Reconnaissance → Foundation → Component Specs → Parallel git-worktree builds → Visual diff QA. |
| **[Jakeschincariol/replica-skill](https://github.com/Jakeschincariol/replica-skill)** | MIT | 11 skills to reverse-engineer, rebuild, and QA-test any web app/page. |

---

## 4. Built-In Execution Protocol (Run Directly Without Extra Paid APIs)

### A. Reverse-Engineer Any Reference Reel / Video
1. **Acquire & Inspect:** Download/use local file (`yt-dlp` or user clip) → run `ffprobe` (`bash scripts/social_video_prep.sh info ref.mp4`).
2. **Detect Scene Cuts & Pacing:**
   ```bash
   bash scripts/social_video_prep.sh scene-cuts ref.mp4 0.30
   ```
   Compute **cuts per minute**, average shot duration, and hook cut timing (0–3s).
3. **Sample Keyframes Visually:**
   - First 5 seconds frame-by-frame (`fps=2`) + full contact sheet (`bash scripts/social_video_prep.sh qa-strip ref.mp4 ref_strip.jpg 1`).
   - Inspect caption placement, font weight/outline, color palette, framing (close-up vs wide), and B-roll transitions.
4. **Extract Transcript & Audio Profile:**
   - Run `faster-whisper` / `whisperx` for word-level WPM, pause durations, and exact hook phrasing.
   - Check loudness (`ebur128`) and optionally split vocals/music with `demucs` to see music ducking and SFX hits.
5. **Output `teardown.md` + `style.json`:** Document the repeatable formula:
   - Hook structure (words, visual change at `t=0s`)
   - Cut cadence (e.g., cut/zoom every `1.8s` in first 10s, `2.5s` after)
   - Caption style (word-by-word pop/karaoke, safe vertical position, color highlights)
   - Color palette & audio SFX cues (riser, whoosh, pop)
6. **Rebuild With Original Assets:** Apply `style.json` to the user's own script, footage, and brand kit via **Remotion**, **HyperFrames**, or **FFmpeg**.

### B. Clone Any Web Page / UI Into a Brand Site or Promo Video
1. **Recon & Design DNA:** Inspect target URL via browser/Playwright/scripts (`extract-styles.mjs` pattern) to capture computed fonts, spacing, palette, layout grid, and scroll/hover animations (`GSAP` / `Framer Motion`).
2. **Rebrand Swap:** Replace all copy, logos, product screenshots, and claims with the user's brand (`keep the DNA, swap the content`).
3. **Render Destination:**
   - **Live Page:** Build clean React/Next.js/HTML components and run side-by-side screenshot diff QA.
   - **Social Promo Video:** Feed the cloned/rebranded HTML sections directly into **HyperFrames** or **Remotion** to render animated scroll-throughs, feature callouts, and 9:16 Reels/Shorts product demos.
