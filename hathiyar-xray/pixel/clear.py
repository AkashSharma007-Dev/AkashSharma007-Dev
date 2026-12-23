"""Is every spoken line easy to hear? Compares voice and background in the speech band, line by line.
Usage: python pixel/clear.py out/px07 [more folders ...]   (needs voice.wav, sfx.wav, tts/timings.json, starts.json)"""
import json
import re
import subprocess
import sys

import numpy as np

import sound as S


def lufs(p):
    t = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.search(r"I:\s+(-?[\d.]+)", t[t.rfind("Summary:"):])[1])


bad = 0
for d in sys.argv[1:]:
    v, b = S.read_wav(d + "/voice.wav")[0], S.read_wav(d + "/sfx.wav")[0] * 0.5
    v = v * 10 ** ((-16 - lufs(d + "/voice.wav")) / 20)
    v, b = S.band(v, 300, 3400), S.band(b, 300, 3400)
    lines, starts = json.load(open(d + "/tts/timings.json"))["lines"], json.load(open(d + "/starts.json"))
    row = []
    for k, q in lines.items():
        a, e = S.n_(starts[k]), S.n_(starts[k] + q["end"] - q["start"])
        r = 20 * np.log10(np.sqrt(np.mean(v[a:e] ** 2)) / np.sqrt(np.mean(b[a:e] ** 2)))
        row.append(f"{k} {r:.0f}")
        bad += r < 9
    print(d, "voice over background, dB:", ", ".join(row))
sys.exit(int(bad > 0))
