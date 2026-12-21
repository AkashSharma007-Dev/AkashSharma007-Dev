"""Compose three original background tracks as MIDI and render them with FluidSynth.

Usage: python3 -I music.py <out_dir>
Writes A_rahasya.wav, B_yuddh.wav, C_tech.wav (48 kHz stereo, about 52 s each).
Everything is composed here, so there is nothing to license.
"""
import os
import subprocess
import sys
from pathlib import Path

import mido

SF2 = os.environ.get("SOUNDFONT", "/usr/share/sounds/sf2/FluidR3_GM.sf2")
TPB = 480
if len(sys.argv) < 2:
    sys.exit(__doc__)
if not Path(SF2).is_file():
    sys.exit(f"SoundFont not found: {SF2} (install fluid-soundfont-gm or set SOUNDFONT)")
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def n(name):
    """'D3' -> MIDI number."""
    p, o = name[:-1], int(name[-1])
    return 12 * (o + 1) + NOTE[p]


class Song:
    def __init__(self, bpm):
        self.bpm = bpm
        self.ev = []  # (tick, order, msg)

    def prog(self, ch, program, vol=100, pan=64, rev=40):
        self.ev.append((0, 0, mido.Message("program_change", channel=ch, program=program)))
        self.ev.append((0, 0, mido.Message("control_change", channel=ch, control=7, value=vol)))
        self.ev.append((0, 0, mido.Message("control_change", channel=ch, control=10, value=pan)))
        self.ev.append((0, 0, mido.Message("control_change", channel=ch, control=91, value=rev)))

    def note(self, ch, pitch, beat, length, vel=80):
        a = int(beat * TPB)
        b = int((beat + length) * TPB)
        self.ev.append((a, 1, mido.Message("note_on", channel=ch, note=pitch, velocity=vel)))
        self.ev.append((max(a + 1, b), 0, mido.Message("note_off", channel=ch, note=pitch, velocity=0)))

    def save(self, path):
        mid = mido.MidiFile(ticks_per_beat=TPB)
        tr = mido.MidiTrack()
        mid.tracks.append(tr)
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(self.bpm), time=0))
        last = 0
        for tick, _, msg in sorted(self.ev, key=lambda e: (e[0], e[1])):
            tr.append(msg.copy(time=tick - last))
            last = tick
        mid.save(path)


def chord(root, kind="m"):
    r = n(root)
    return [r, r + (3 if kind == "m" else 4), r + 7]


def song_a():
    """Mystery / tension: D minor, 88 bpm, pizzicato ostinato, ticking wood block, low strings."""
    s = Song(88)
    s.prog(0, 48, 82, 64, 70)   # string ensemble pad
    s.prog(1, 45, 92, 50, 40)   # pizzicato
    s.prog(2, 47, 90, 64, 60)   # timpani
    s.prog(3, 9, 60, 80, 80)    # glockenspiel
    s.prog(4, 32, 95, 64, 30)   # acoustic bass
    prog = [("D3", "m"), ("A#2", "M"), ("G2", "m"), ("A2", "M")]
    bars = 19
    for bar in range(bars):
        root, kind = prog[(bar // 2) % 4]
        b0 = bar * 4
        if bar % 2 == 0:
            for p in chord(root, kind):
                s.note(0, p + 12, b0, 8, 46)
            s.note(4, n(root) - 12 + 12, b0, 7.5, 70)
            s.note(2, n(root) - 12 + 12, b0, 1, 70)
        c = chord(root, kind)
        pat = [c[0] + 24, c[2] + 12, c[1] + 24, c[2] + 12, c[0] + 24, c[2] + 12, c[1] + 24, c[2] + 24]
        for i, p in enumerate(pat):
            s.note(1, p, b0 + i * 0.5, 0.4, 70 if i % 2 == 0 else 52)
        for i in range(8):  # ticking clock
            s.ev.append((int((b0 + i * 0.5) * TPB), 1, mido.Message("note_on", channel=9, note=76 if i % 2 == 0 else 77, velocity=44 if i % 2 == 0 else 30)))
            s.ev.append((int((b0 + i * 0.5 + 0.1) * TPB), 0, mido.Message("note_off", channel=9, note=76 if i % 2 == 0 else 77, velocity=0)))
        if bar % 4 == 3:
            s.note(3, c[2] + 36, b0 + 2, 1.5, 55)
            s.note(3, c[1] + 36, b0 + 3, 1, 45)
    return s


def song_b():
    """Epic / battle: E minor, 116 bpm, staccato strings, taiko and timpani, brass swells."""
    s = Song(116)
    s.prog(0, 48, 96, 64, 50)   # strings (staccato by short notes)
    s.prog(1, 61, 70, 64, 60)   # brass section
    s.prog(2, 47, 100, 64, 50)  # timpani
    s.prog(3, 116, 110, 64, 40) # taiko
    s.prog(4, 52, 60, 64, 90)   # choir aahs
    s.prog(5, 43, 90, 64, 40)   # contrabass
    prog = [("E2", "m"), ("C2", "M"), ("D2", "M"), ("B1", "m")]
    bars = 25
    for bar in range(bars):
        root, kind = prog[bar % 4]
        b0 = bar * 4
        c = chord(root, kind)
        rhythm = [0, 0.5, 0.75, 1, 1.5, 1.75, 2, 2.5, 2.75, 3, 3.5, 3.75]
        for i, r in enumerate(rhythm):
            p = c[0] + 24 if i % 3 != 2 else c[2] + 24
            s.note(0, p, b0 + r, 0.2, 92 if r in (0, 2) else 68)
            s.note(0, p + 12, b0 + r, 0.2, 60)
        s.note(5, c[0] + 12, b0, 3.8, 80)
        for r in (0, 1.5, 2):
            s.note(3, n("C3"), b0 + r, 0.5, 100 if r == 0 else 80)
        if bar % 2 == 0:
            s.note(2, c[0] + 12, b0, 1, 95)
        if bar % 4 in (0, 2) and bar >= 4:
            for p in c:
                s.note(1, p + 12, b0, 3.5, 64)
        if bar >= 8:
            for p in c:
                s.note(4, p + 24, b0, 4, 50)
        if bar % 8 == 7:
            for k in range(8):
                s.ev.append((int((b0 + 2 + k * 0.25) * TPB), 1, mido.Message("note_on", channel=9, note=38, velocity=40 + k * 9)))
                s.ev.append((int((b0 + 2 + k * 0.25 + 0.1) * TPB), 0, mido.Message("note_off", channel=9, note=38, velocity=0)))
    return s


def song_c():
    """Tech / science: A minor, 100 bpm, synth arpeggio, pulse bass, light electronic drums."""
    s = Song(100)
    s.prog(0, 81, 62, 40, 50)   # square lead as arpeggio
    s.prog(1, 38, 92, 64, 20)   # synth bass
    s.prog(2, 89, 66, 64, 90)   # warm pad
    s.prog(3, 98, 50, 90, 90)   # crystal fx
    prog = [("A2", "m"), ("F2", "M"), ("C3", "M"), ("G2", "M")]
    bars = 22
    for bar in range(bars):
        root, kind = prog[(bar // 2) % 4]
        b0 = bar * 4
        c = chord(root, kind)
        arp = [c[0] + 24, c[1] + 24, c[2] + 24, c[0] + 36]
        for i in range(16):
            s.note(0, arp[i % 4], b0 + i * 0.25, 0.2, 58 if i % 4 == 0 else 40)
        for i in range(8):
            s.note(1, c[0] + (12 if i % 4 == 3 else 0), b0 + i * 0.5, 0.4, 85 if i % 2 == 0 else 65)
        if bar % 2 == 0:
            for p in c:
                s.note(2, p + 12, b0, 8, 50)
        if bar % 4 == 1:
            s.note(3, c[2] + 36, b0 + 1, 2, 45)
        if bar >= 2:
            for k in range(4):
                for drum, beat, vel in ((36, k, 82 if k % 2 == 0 else 0), (42, k, 40), (42, k + 0.5, 30), (39, k, 55 if k % 2 == 1 else 0)):
                    if vel:
                        s.ev.append((int((b0 + beat) * TPB), 1, mido.Message("note_on", channel=9, note=drum, velocity=vel)))
                        s.ev.append((int((b0 + beat + 0.1) * TPB), 0, mido.Message("note_off", channel=9, note=drum, velocity=0)))
    return s


for name, fn in (("A_rahasya", song_a), ("B_yuddh", song_b), ("C_tech", song_c)):
    mid = out / f"{name}.mid"
    fn().save(mid)
    raw = out / f"{name}_raw.wav"
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.6", "-r", "48000", "-F", str(raw), SF2, str(mid)], check=True)
    wav = out / f"{name}.wav"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(raw), "-t", "52",
                    "-af", "afade=t=in:st=0:d=0.4,afade=t=out:st=49:d=3,loudnorm=I=-18:TP=-2:LRA=9", "-ar", "48000", "-ac", "2", str(wav)], check=True)
    raw.unlink()
    print("ok", wav.name)
