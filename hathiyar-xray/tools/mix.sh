#!/bin/sh
# mix.sh <out_dir> <final.mp4> [music.wav] [music_gain_db]
# Voice (-16 LUFS) + sound effects + optional music ducked under the voice; master at -14 LUFS.
set -eu
if [ $# -lt 2 ]; then echo "usage: sh mix.sh <out_dir> <final.mp4> [music.wav] [music_gain_db]" >&2; exit 2; fi
D="$1"; OUT="$2"; MUS="${3:-}"; MG="${4:--8}"
# gain: a plain number of dB between -40 and 0 (it goes inside an ffmpeg filter, so nothing else is allowed)
if ! printf '%s' "$MG" | grep -Eq '^-?[0-9]{1,2}(\.[0-9]{1,2})?$'; then echo "music gain must be a number like -8" >&2; exit 2; fi
if [ "$(printf '%s\n' "$MG" | awk '{print ($1 < -40 || $1 > 0)}')" = 1 ]; then echo "music gain must be between -40 and 0 dB" >&2; exit 2; fi
case "$OUT" in -*) echo "output name must not start with -" >&2; exit 2;; esac
for f in "$D/video_noaudio.mp4" "$D/voice.wav" "$D/sfx.wav"; do [ -f "$f" ] || { echo "missing $f" >&2; exit 2; }; done
if [ -n "$MUS" ] && [ ! -f "$MUS" ]; then echo "missing $MUS" >&2; exit 2; fi
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/video_noaudio.mp4")
FADE=$(printf '%s\n' "$DUR" | awk '$1+0 > 2 {printf "%.3f", $1-1.2; exit} {exit 1}') || { echo "could not read video length" >&2; exit 2; }
if [ -n "$MUS" ]; then
  ffmpeg -hide_banner -loglevel error -y -i "$D/video_noaudio.mp4" -i "$D/voice.wav" -i "$D/sfx.wav" -stream_loop -1 -i "$MUS" -filter_complex \
  "[1:a]aresample=48000,loudnorm=I=-16:TP=-2:LRA=11,aresample=48000,asplit=2[v][vk];[2:a]volume=0.5[s];[3:a]aresample=48000,volume=${MG}dB[mu0];[mu0][vk]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[mu];[v][s][mu]amix=inputs=3:normalize=0:duration=first[m];[m]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=t=out:st=${FADE}:d=1.2[out]" \
  -map 0:v -map "[out]" -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart -- "$OUT"
else
  ffmpeg -hide_banner -loglevel error -y -i "$D/video_noaudio.mp4" -i "$D/voice.wav" -i "$D/sfx.wav" -filter_complex \
  "[1:a]aresample=48000,loudnorm=I=-16:TP=-2:LRA=11,aresample=48000[v];[2:a]volume=0.5[s];[v][s]amix=inputs=2:normalize=0:duration=first[m];[m]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]" \
  -map 0:v -map "[out]" -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart -- "$OUT"
fi
echo "wrote $OUT"
