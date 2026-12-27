#!/usr/bin/env bash
set -euo pipefail

# Helper CLI for social media video inspection, vertical framing, audio mastering,
# caption burn-in, and visual QA contact-sheet generation via FFmpeg/FFprobe.

usage() {
  cat <<'EOF'
Usage:
  social_video_prep.sh info <input.mp4>
  social_video_prep.sh vertical-pad <input.mp4> <output.mp4>
  social_video_prep.sh loudnorm <input.mp4> <output.mp4>
  social_video_prep.sh captions <input.mp4> <output.mp4> <subs.ass|subs.srt>
  social_video_prep.sh qa-strip <input.mp4> <output.jpg> [fps=1]
  social_video_prep.sh scene-cuts <input.mp4> [threshold=0.30]
EOF
}

if [ "$#" -lt 2 ]; then
  usage
  exit 1
fi

cmd="$1"
shift

require_bin() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "Error: '$1' is required on PATH." >&2
    exit 2
  fi
}

case "$cmd" in
  info)
    require_bin ffprobe
    ffprobe -v error -show_format -show_streams "$1"
    ;;
  vertical-pad)
    require_bin ffmpeg
    [ "$#" -ge 2 ] || { usage; exit 1; }
    in="$1"; out="$2"
    ffmpeg -y -i "$in" -filter_complex \
      "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=25:5[bg]; \
       [0:v]scale=1080:-2[fg]; \
       [bg][fg]overlay=(W-w)/2:(H-h)/2" \
      -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart "$out"
    ;;
  loudnorm)
    require_bin ffmpeg
    [ "$#" -ge 2 ] || { usage; exit 1; }
    in="$1"; out="$2"
    ffmpeg -y -i "$in" -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
      -c:v copy -c:a aac -b:a 192k -movflags +faststart "$out"
    ;;
  captions)
    require_bin ffmpeg
    [ "$#" -ge 3 ] || { usage; exit 1; }
    in="$1"; out="$2"; subs="$3"
    case "$subs" in
      *.ass|*.ASS)
        vf="ass=${subs}"
        ;;
      *)
        vf="subtitles=${subs}:force_style='FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=120'"
        ;;
    esac
    ffmpeg -y -i "$in" -vf "$vf" \
      -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart "$out"
    ;;
  qa-strip)
    require_bin ffmpeg
    [ "$#" -ge 2 ] || { usage; exit 1; }
    in="$1"; out="$2"; fps="${3:-1}"
    ffmpeg -y -i "$in" -vf "fps=${fps},scale=360:-1,tile=6x4" -frames:v 1 "$out"
    ;;
  scene-cuts)
    require_bin ffmpeg
    in="$1"; thresh="${2:-0.30}"
    ffmpeg -i "$in" -vf "select='gt(scene,${thresh})',showinfo" -f null - 2>&1 | grep -E "pts_time:[0-9.]+" || true
    ;;
  *)
    usage
    exit 1
    ;;
esac
