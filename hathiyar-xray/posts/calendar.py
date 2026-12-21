# Writes an .ics with one 7:30 PM IST posting reminder per episode (Dec 22-25, 2026).
import importlib.util, sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("captions", HERE / "captions.py")
cap = importlib.util.module_from_spec(spec); spec.loader.exec_module(cap)

PLAN = [("06", "20261222", "Percussion cap · टोपीदार बंदूक"),
        ("07", "20261223", "Rifling · राइफ़लिंग"),
        ("08", "20261224", "Colt revolver · रिवॉल्वर"),
        ("09", "20261225", "1857 Enfield cartridge · कारतूस")]

def esc(s):
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\r\n", "\n").replace("\n", "\\n")

def fold(line):
    out, cur, limit = [], b"", 75
    for ch in line:
        b = ch.encode("utf-8")
        if len(cur) + len(b) > limit:
            out.append(cur); cur = b" "; limit = 75
        cur += b
    out.append(cur)
    return b"\r\n".join(out)

def build():
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Hathiyar X-Ray//Reel plan//EN", "CALSCALE:GREGORIAN", "METHOD:PUBLISH"]
    for ep, day, name in PLAN:
        desc = (f"Post EP {ep} at 7:30 PM IST.\nVideo: EP{ep}_FINAL_EN-subs_musicA.mp4\nCover: EP{ep}_cover.jpg\n"
                "Turn on the AI label (AI voice) before sharing.\n\nCAPTION (copy from the next line):\n" + cap.caption(ep))
        L += ["BEGIN:VEVENT", f"UID:hathiyar-xray-ep{ep}-{day}-v2@hathiyar-xray", f"DTSTAMP:{stamp}",
              f"DTSTART:{day}T140000Z", f"DTEND:{day}T141500Z", "SEQUENCE:1",
              "SUMMARY:" + esc(f"Post EP {ep}: {name}"), "DESCRIPTION:" + esc(desc),
              "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(f"Post EP {ep} at 7:30 PM"), "TRIGGER:-PT15M", "END:VALARM",
              "END:VEVENT"]
    L.append("END:VCALENDAR")
    return b"\r\n".join(fold(x) for x in L) + b"\r\n"

if __name__ == "__main__":
    data = build()
    out = Path(sys.argv[1]); out.write_bytes(data)
    # self-check: every physical line <= 75 octets, valid UTF-8, descriptions round-trip
    raw = data.split(b"\r\n")
    assert all(len(x) <= 75 for x in raw), "line too long"
    text = data.decode("utf-8").replace("\r\n ", "")
    for ep, _, _ in PLAN:
        d = [l for l in text.split("\r\n") if l.startswith("DESCRIPTION:Post EP " + ep + " at 7:30 PM IST")][0][12:]
        un = d.replace("\\n", "\n").replace("\\,", ",").replace("\\;", ";").replace("\\\\", "\\")
        assert un.endswith(cap.caption(ep)), ep
    print(out, len(data), "bytes,", text.count("BEGIN:VEVENT"), "events, checks passed")
