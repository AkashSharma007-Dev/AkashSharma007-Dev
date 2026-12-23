"""Check finished pixel reels. Usage: python pixel/check.py out/PX07.mp4 [more.mp4 ...]"""
import re
import subprocess
import sys


def ff(*a):
    return subprocess.run(["ffmpeg", "-hide_banner", *a], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr


bad = 0
for f in sys.argv[1:]:
    t = ff("-i", f, "-map", "0:v", "-vf", "scale=270:-2,blackdetect=d=0.1:pix_th=0.06,freezedetect=n=0.001:d=1.2", "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-")
    s = t[t.rfind("Summary:"):]
    h, m, sec = re.search(r"Duration: (\d+):(\d+):([\d.]+)", t).groups()
    dur = int(h) * 3600 + int(m) * 60 + float(sec)
    loud, peak = float(re.search(r"I:\s+(-?[\d.]+)", s)[1]), float(re.search(r"Peak:\s+(-?[\d.]+)", s)[1])
    tests = {"1080x1920": "1080x1920" in t, "30 fps": "30 fps" in t, "h264 yuv420p": bool(re.search(r"h264.*yuv420p", t)), "aac 48 kHz stereo": bool(re.search(r"aac.*48000 Hz, stereo", t)),
             "15-90 s": 15 < dur < 90, "loudness": -15.2 < loud < -13, "peak": peak <= -1, "no black": "black_start" not in t, "no freeze": "freeze_start" not in t}
    fails = [k for k, ok in tests.items() if not ok]
    bad += bool(fails)
    print(f"{f}: {dur:.2f} s, {loud} LUFS, peak {peak} dB:", "all good" if not fails else "FAILED " + ", ".join(fails))
sys.exit(bad)
