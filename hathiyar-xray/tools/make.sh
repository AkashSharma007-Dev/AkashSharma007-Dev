#!/bin/sh
# make.sh <episode.json> <out_dir> <final.mp4> [music_file] [music_gain_db]
# One episode, start to finish: voice -> effect events -> effects track -> subtitle check -> video -> cover -> mix.
set -eu
if [ $# -lt 3 ]; then echo "usage: sh tools/make.sh <episode.json> <out_dir> <final.mp4> [music_file] [music_gain_db]" >&2; exit 2; fi
HERE=$(cd "$(dirname "$0")" && pwd)
EP=$1; OUT=$2; FINAL=$3; MUS=${4:-}; MG=${5:--8}
PY=${PYTHON:-python3}
mkdir -p -- "$OUT"
"$PY" -I "$HERE/voice.py" "$EP" "$OUT"
node "$HERE/render.js" "$EP" "$OUT" events
"$PY" -I "$HERE/sfx.py" "$OUT"
if ! node "$HERE/subcheck.js" "$EP" "$OUT" > "$OUT/subtitles.txt"; then
  echo "warning: some subtitle chunks wrap to two lines, see $OUT/subtitles.txt" >&2
fi
node "$HERE/render.js" "$EP" "$OUT" video
node "$HERE/render.js" "$EP" "$OUT" cover
sh "$HERE/mix.sh" "$OUT" "$FINAL" "$MUS" "$MG"
