# Short-Form Retention, Pacing, Hooks & Sound Design Playbook

Engineered specifically for **Instagram Reels, YouTube Shorts, and TikTok** to maximize **3-second hold rate (>75%)**, **average view duration (>85–110%)**, and **shares/saves**.

---

## 1. The 0–3 Second Hook Architecture (Make-or-Break Window)

Every short-form video MUST combine **3 simultaneous hooks** in the first 2.5 seconds:
1. **Visual Hook (Frame 0):** Immediate motion, bold visual contrast, prop/diagram, or clean upper-center title card (`<= 8 words`, large bold sans-serif). Never open on a static blank frame or slow fade-in.
2. **Verbal Hook (First Sentence):** Zero intros (*"Hey guys welcome back"* = instant swipe). Open directly with a curiosity gap, contrarian claim, or concrete number:
   - *Contrarian:* `"99% log FFmpeg ko galat tarike se use karte hain..."`
   - *Numbers + Stakes:* `"Roz 13,000 trains ek hi track par daudti hain, phir bhi takrati kyun nahi?"`
   - *Result First:* `"Ye 2-minute ka setup aapke 4 ghante bacha dega..."`
3. **Audio Hook:** Crisp sub-bass riser, paper-flip, or subtle whoosh at `t = 0.0–0.4s` to snap attention.

---

## 2. Pattern-Interrupt Pacing Map

Viewers drop off whenever the screen stays unchanged for >3 seconds.

| Timeline Segment | Target Visual Change Cadence | Best Low-Cost Interrupts (FFmpeg / Remotion / HyperFrames) |
| :--- | :--- | :--- |
| **0s – 10s (Hook & Setup)** | Every **1.5 – 2.2 seconds** | Punch-in zoom (`1.0 → 1.07`), bold kinetic keyword pop, B-roll cutaway, SFX hit |
| **10s – 45s (Core Value / Story)** | Every **2.5 – 3.5 seconds** | Alternating talking-head / B-roll / upper-left two-tier headline card / animated stat |
| **Last 3s – 5s (Payoff & Loop)** | Fast **1.5s** final beat | Seamless audio loop back to Frame 0 OR crisp 1-word Comment-to-DM CTA |

---

## 3. Word-Level Animated Captions Standard

- **Chunk size:** **2–3 words per line** (max 1–2 lines). Never put full sentences on screen.
- **No orphan words:** Avoid leaving a single short word dangling alone on line 2.
- **Active-word highlight:** Highlight the currently spoken word in **High-Contrast Yellow (`#FACC15`)** or **Electric Teal (`#14B8A6`)** with a slight scale pop (`100% → 114% → 100%` over 90ms).
- **Safe vertical position (`1080x1920`):** Center-lower safe zone (`MarginV=680` in `.ass`, well above Instagram/Shorts caption and right-side Like/Comment buttons).
- **Use bundled generator:**
  ```bash
  python3 scripts/word_captions_ass.py --input transcript.json --output captions.ass --theme hormozi
  ```

---

## 4. Sound Design & SFX Layering Rules (Pro Feel Without Heavy Editing)

Good audio makes a 7/10 visual feel like a 10/10 cinema Reel:
1. **Voice Master:** High-pass filter at `80Hz` (kills rumble) + subtle compression + normalize to **`-14 LUFS`** (`TP=-1.5`).
2. **BGM Level & Auto-Ducking:** Set BGM base around **`-20 dB` to `-24 dB`** under speech, and apply FFmpeg `sidechaincompress` so music automatically dips when the narrator speaks and breathes up in 0.3s pauses.
3. **3-Act Music Shift (For 60–135s Documentaries):**
   - Act 1 (0–25%): Subtle investigative pulse / tension.
   - Act 2 (25–75%): Driving rhythmic bed + hard 0.5s **silence drop** right before the main reveal/twist.
   - Act 3 (75–100%): Uplifting or conclusive swell.
4. **Essential Free SFX Pack (Keep 5 Files Handy):**
   - `whoosh_soft.wav` (on B-roll / slide transitions)
   - `pop_click.wav` (on keyword / number pop-ups)
   - `riser_sub.wav` (into the 0–3s hook or big twist)
   - `camera_shutter.wav` or `paper_flip.wav` (on documentary dossier cards)
   - `thud_hit.wav` (on shocking stat reveal)

---

## 5. Seamless Looping Outro Formula (>100% Retention Hack)

To make viewers replay the first 2 seconds automatically:
- End your final sentence so it grammatically flows into your opening sentence:
  - *Outro:* `"...aur yahi asli reason hai ki..."`
  - *Intro (Frame 0):* `"...roz 13,000 trains ek hi track par bina takraye chalti hain."`
- Cut the final `0.15s` of dead silence at the very end using `auto-editor` so the loop snaps with zero gap.
