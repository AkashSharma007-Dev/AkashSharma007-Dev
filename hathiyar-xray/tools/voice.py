"""Make the Hindi voiceover for one episode, one clip per line, and the line timings.

Usage: python3 -I voice.py <episode.json> <out_dir> [voice] [speed]
Writes <out_dir>/voice.wav (24 kHz mono) and <out_dir>/timings.json.
The Kokoro model files are read from $KOKORO_MODELS (default: <project>/models).
"""
import json
import math
import os
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

MODELS = Path(os.environ.get("KOKORO_MODELS") or Path(__file__).resolve().parent.parent / "models")
MAX_SECONDS = 180


def bounded(v, lo, hi, name):
    """A finite number within [lo, hi], or stop with a clear message."""
    try:
        x = float(v)
    except (TypeError, ValueError):
        sys.exit(f"{name} must be a number")
    if not (math.isfinite(x) and lo <= x <= hi):
        sys.exit(f"{name} must be between {lo} and {hi}")
    return x


if len(sys.argv) < 3:
    sys.exit(__doc__)
ep = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
out = Path(sys.argv[2])
voice = sys.argv[3] if len(sys.argv) > 3 else ep.get("voice", "hf_alpha")
speed = bounded(sys.argv[4] if len(sys.argv) > 4 else ep.get("speed", 1.1), 0.5, 2.0, "speed")
if not isinstance(voice, str) or not re.fullmatch(r"[a-z]{2}_[a-z0-9]{1,20}", voice):
    sys.exit("voice must be a Kokoro voice name like hf_alpha")
lines_in = ep.get("lines")
if not isinstance(lines_in, list) or not 1 <= len(lines_in) <= 60:
    sys.exit("episode needs 1-60 lines")
seen = set()
for ln in lines_in:
    lid = ln.get("id") if isinstance(ln, dict) else None
    if not isinstance(lid, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,32}", lid) or lid in seen:
        sys.exit(f"bad or repeated line id: {lid!r}")
    seen.add(lid)
    if not isinstance(ln.get("say"), str) or not 0 < len(ln["say"]) <= 600:
        sys.exit(f"line {lid}: \"say\" must be 1-600 characters of text")
for f in ("kokoro-v1.0.int8.onnx", "voices-v1.0.bin"):
    if not (MODELS / f).is_file():
        sys.exit(f"missing {MODELS / f}: download it (see README) or set KOKORO_MODELS")
out.mkdir(parents=True, exist_ok=True)

k = Kokoro(str(MODELS / "kokoro-v1.0.int8.onnx"), str(MODELS / "voices-v1.0.bin"))


def trim(a, sr, thr=0.012, pad=0.03):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    s = max(0, idx[0] - int(pad * sr))
    e = min(len(a), idx[-1] + int(pad * sr))
    return a[s:e]


sr = 24000
lead = bounded(ep.get("lead", 0.06), 0, 5, "lead")
gap = bounded(ep.get("gap", 0.2), 0, 5, "gap")
tail = bounded(ep.get("tail", 2.4), 0, 10, "tail")
t = lead
chunks = [np.zeros(int(lead * sr), dtype=np.float32)]
lines = {}
for ln in lines_in:
    a, sr = k.create(ln["say"], voice=voice, speed=bounded(ln.get("speed", speed), 0.5, 2.0, "line speed"), lang="hi")
    a = trim(np.asarray(a, dtype=np.float32), sr)
    d = len(a) / sr
    lines[ln["id"]] = {"start": round(t, 3), "end": round(t + d, 3)}
    chunks.append(a)
    t += d
    g = bounded(ln.get("gap", gap), 0, 5, "line gap")
    chunks.append(np.zeros(int(g * sr), dtype=np.float32))
    t += g
    if t > MAX_SECONDS:
        sys.exit(f"voiceover is longer than {MAX_SECONDS} s")
chunks.append(np.zeros(int(tail * sr), dtype=np.float32))
t += tail
audio = np.concatenate(chunks)
sf.write(out / "voice.wav", audio, sr)
(out / "timings.json").write_text(json.dumps({"lines": lines, "duration": round(len(audio) / sr, 3), "voice": voice, "speed": speed}, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k2: v for k2, v in lines.items()}, ensure_ascii=False))
print("duration", round(len(audio) / sr, 2))
