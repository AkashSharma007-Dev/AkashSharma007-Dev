# Writes an .ics with one 7:30 PM IST posting reminder per episode.
# Usage: python3 calendar.py <out.ics> [dec22|dec26]   (dec22 = EP06-09, Dec 22-25; dec26 = EP10-19, Dec 26 - Jan 4)
import importlib.util, sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("captions", HERE / "captions.py")
cap = importlib.util.module_from_spec(spec); spec.loader.exec_module(cap)

PLANS = {
    "dec22": ("v2", 1, [("06", "20261222", "Percussion cap · टोपीदार बंदूक"),
                        ("07", "20261223", "Rifling · राइफ़लिंग"),
                        ("08", "20261224", "Colt revolver · रिवॉल्वर"),
                        ("09", "20261225", "1857 Enfield cartridge · कारतूस")]),
    "dec26": ("v1", 0, [("10", "20261226", "Dreyse needle gun · सुई वाली बंदूक"),
                        ("11", "20261227", "Brass cartridge · पीतल का कारतूस"),
                        ("12", "20261228", "Henry lever-action · लीवर-एक्शन"),
                        ("13", "20261229", "Gatling gun · गैटलिंग गन"),
                        ("14", "20261230", "Maxim gun · मैक्सिम गन"),
                        ("15", "20261231", "Smokeless powder · बिना धुएँ का बारूद"),
                        ("16", "20270101", ".303 Lee-Enfield · ली-एनफ़ील्ड"),
                        ("17", "20270102", "Bamtul Bukhara · बमतुल बुख़ारा"),
                        ("18", "20270103", "Silencer · साइलेंसर का सच"),
                        ("19", "20270104", "Tommy Gun · टॉमी गन")]),
}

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

def build(plan):
    tag, seq, PLAN = PLANS[plan]
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Hathiyar X-Ray//Reel plan//EN", "CALSCALE:GREGORIAN", "METHOD:PUBLISH"]
    for ep, day, name in PLAN:
        desc = (f"Post EP {ep} at 7:30 PM IST.\nVideo: EP{ep}_FINAL_EN-subs_musicA.mp4\nCover: EP{ep}_cover.jpg\n"
                "Turn on the AI label (AI voice) before sharing.\n\nCAPTION (copy from the next line):\n" + cap.caption(ep))
        L += ["BEGIN:VEVENT", f"UID:hathiyar-xray-ep{ep}-{day}-{tag}@hathiyar-xray", f"DTSTAMP:{stamp}",
              f"DTSTART:{day}T140000Z", f"DTEND:{day}T141500Z", f"SEQUENCE:{seq}",
              "SUMMARY:" + esc(f"Post EP {ep}: {name}"), "DESCRIPTION:" + esc(desc),
              "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(f"Post EP {ep} at 7:30 PM"), "TRIGGER:-PT15M", "END:VALARM",
              "END:VEVENT"]
    L.append("END:VCALENDAR")
    return b"\r\n".join(fold(x) for x in L) + b"\r\n"

if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit("usage: python3 calendar.py <out.ics> [" + "|".join(PLANS) + "]")
    plan = sys.argv[2] if len(sys.argv) > 2 else "dec22"
    if plan not in PLANS:
        sys.exit("unknown plan: " + plan + " (use one of: " + ", ".join(PLANS) + ")")
    data = build(plan)
    out = Path(sys.argv[1]); out.write_bytes(data)
    # self-check: every physical line <= 75 octets, valid UTF-8, descriptions round-trip
    raw = data.split(b"\r\n")
    assert all(len(x) <= 75 for x in raw), "line too long"
    text = data.decode("utf-8").replace("\r\n ", "")
    for ep, _, _ in PLANS[plan][2]:
        d = [l for l in text.split("\r\n") if l.startswith("DESCRIPTION:Post EP " + ep + " at 7:30 PM IST")][0][12:]
        un = d.replace("\\n", "\n").replace("\\,", ",").replace("\\;", ";").replace("\\\\", "\\")
        assert un.endswith(cap.caption(ep)), ep
    print(out, len(data), "bytes,", text.count("BEGIN:VEVENT"), "events, checks passed")
