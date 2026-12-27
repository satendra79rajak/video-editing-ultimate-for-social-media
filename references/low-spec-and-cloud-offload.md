# Low-Spec PC (8 GB RAM / No GPU) + Free Cloud Offload Playbook

Designed so creators on a **non-GPU 8 GB RAM Windows PC** and **4G hotspot (4–5 Mbps)** get **1–2 minute renders** with zero crashes and zero paid subscriptions.

---

## 1. The Golden Hardware Router

| Task | Where to Run | Expected Time | Why |
| :--- | :--- | :--- | :--- |
| Trim, concat, loudness, `.ass` caption gen | **Local PC (FFmpeg CLI / Python)** | **5 – 30 sec** | Pure CLI / text processing uses <300 MB RAM |
| Full 1080x1920 Reel render (captions + BGM + color) | **Google Colab Free CPU** (direct FFmpeg `-preset veryfast`) | **45 – 120 sec** | Saves T4 GPU quota completely; 10x faster than MoviePy |
| AI Video BG Removal (`MatAnyone 2`, `RVM`) | **Kaggle Notebooks (30 hrs/wk FREE GPU)** or Colab T4 | **1 – 3 min** | Kaggle gives fixed 30 hrs/wk T4×2 / P100 without sudden 2-hr cutoffs |
| `WhisperX large-v3` / `Demucs` vocal split | **Kaggle Free GPU** or Colab T4 | **20 – 60 sec** | 15x faster than CPU |
| Background automated daily Shorts | **GitHub Actions (2,000 free mins/mo)** | **2 – 4 min** | Runs unattended in the cloud; zero hotspot usage |

---

## 2. Anti-MoviePy Rule (How to Cut 1.5 Hours → 90 Seconds)

- **Why MoviePy is slow:** MoviePy decodes frames into NumPy arrays in Python, applies Python loops per frame, and pipes raw uncompressed frames back into FFmpeg. On CPU, a 90s 1080x1920 video takes 45–90 minutes.
- **The Fix:** Use **single-pass FFmpeg `-filter_complex`** (`scripts/shortform_autopilot.py`) with:
  - **CPU Runtime:** `-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -threads 0`
  - **Colab / Kaggle NVIDIA T4 GPU:** `-c:v h264_nvenc -preset p4 -cq 21 -pix_fmt yuv420p` (renders 60s 1080p in ~12 seconds!)

---

## 3. Colab T4 GPU Survival Rules

1. **Never edit or debug code while connected to T4 GPU.** Colab drains GPU quota every minute the runtime is alive—even while idle.
2. Write & test scripts in **CPU Runtime** (or locally/in Gemini), switch to **T4 GPU** ONLY for the final heavy AI cell, then immediately click **Runtime → Disconnect and delete runtime**.
3. **Mount Google Drive** in Colab so large `.mp4` inputs/outputs move inside Google's internal network instead of uploading/downloading repeatedly over a 4G hotspot.
4. When Colab T4 hits limit, switch immediately to **Kaggle Notebooks** (`kaggle.com/code` → Accelerator: **GPU T4 x2** → 30 free hours every week).

---

## 4. Fast AI Agent Rules (Antigravity / Claude Code / Jules)

- Keep large `.mp4`, `.wav`, and `renders/` folders inside `.gitignore` so coding agents don't waste RAM/bandwidth scanning media binaries.
- Use **Fast/Flash models** for routine FFmpeg/script tweaks and save **Pro/Max reasoning models** for complex debugging.
- For heavy repo refactors on slow 4G connections, offload to **Google Jules (`jules.google.com`)** so everything runs on Google's cloud VM.
