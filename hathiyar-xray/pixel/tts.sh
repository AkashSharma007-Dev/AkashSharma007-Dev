#!/bin/sh
# tts.sh <nn> : speak pixel/ep<nn>.json into out/px<nn>/tts and list the pauses inside every line
set -eu
cd "$(dirname "$0")/.."
mkdir -p "out/px$1/tts"
.venv/Scripts/python.exe tools/voice.py "pixel/ep$1.json" "out/px$1/tts" > /dev/null
.venv/Scripts/python.exe - "out/px$1/tts" <<'PY'
import json, sys
import numpy as np, soundfile as sf
x, sr = sf.read(sys.argv[1] + "/voice.wav")
k = sr // 100
e = np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x), k)) / k)
for i, q in json.load(open(sys.argv[1] + "/timings.json"))["lines"].items():
    a, b = int(q["start"] * 100), int(q["end"] * 100)
    quiet, out, s = e[a:b] < .012, [], None
    for j, z in enumerate(list(quiet) + [False]):
        if z and s is None: s = j
        if not z and s is not None:
            if j - s >= 6 and s > 3: out.append(f"{s / 100:.2f}-{j / 100:.2f}")
            s = None
    print(f"{i:4} {q['end'] - q['start']:.2f} s   pauses", ", ".join(out))
PY
