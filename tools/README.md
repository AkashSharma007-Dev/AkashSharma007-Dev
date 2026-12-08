# Slide tools for @rozkitaiyari

Everything the daily run needs to turn a day's content into Instagram images.

## Files

- `templates/` holds one HTML fragment per slide type, copied from the launch designs (5 Dec 2026).
  Each is a single root `<div>`, 1080 x 1350 px, with inline styles only.
  - Current affairs carousel: `ca-1-cover`, `ca-2-india`, `ca-3-world`, `ca-4-gk-revision`
  - Quant: `quant-1-question`, `quant-2-solution`
  - Reasoning: `reasoning-1-question`, `reasoning-2-answer`
  - Daily exam updates: `exam-1-updates`
  - Sunday weekly quiz: `quiz-1-cover`, `quiz-2-questions` (use it twice: questions 1–5 and 6–10), `quiz-4-answers`
  - Page assets: `pinned-timetable`, `profile-picture` (1080 x 1080)
- `get_fonts.sh` downloads the brand fonts (Baloo 2, Mukta) from the npm registry.
- `render.py` renders slides to JPEG and refuses any slide that breaks the rules below.
- `reel.py` makes the daily 10-second Reels (1080 x 1920 MP4: question, 5-second countdown, answer)
  from a small JSON file; its docstring lists the fields. Text over its limits, or text that does not fit, is refused.

## Making the daily Reels

```sh
python3 -I tools/reel.py --fonts "$FONTS" --spec /tmp/reel-gk.json --out YYYY-MM-DD/gk-reel.mp4 --preview /tmp/reel-gk.png
python3 -I tools/reel.py --fonts "$FONTS" --spec /tmp/reel.json --out YYYY-MM-DD/reel.mp4 --preview /tmp/reel.png
python3 -I tools/reel.py --fonts "$FONTS" --spec /tmp/reel-reasoning.json --out YYYY-MM-DD/reasoning-reel.mp4 --preview /tmp/reel-reasoning.png
```

The 9 AM GK Reel asks one question from that day's current affairs (`"kind": "gk"` in its spec).
The 6 PM Quant Reel uses the same question as that day's Quant post (`"kind": "quant"`, the default).
The 9 PM Reasoning Reel uses the same question as that day's 8 PM Reasoning post (`"kind": "reasoning"`).
Every Reel opens on its own hook line (`hook_hi`, `hook_en`), asks viewers to comment their answer
during the 5-second countdown, promises a trick (Quant), a bonus fact (GK) or the trap (Reasoning)
at the end, and pays it off in the answer card (`answer_note_*`). Viewers get only 5 seconds, so keep
each question short. Look at each preview and its "-answer" frame before publishing.

## Hooks in the posts

- ca-1: the line under "Current Affairs" is the day's most striking confirmed fact, stated plainly.
  The line under the topic chips points to the quiz on the last slide (Sundays: the 10 AM quiz).
- quant-1 and reasoning-1 say one option is a trap: one wrong option must be the answer a common
  mistake gives, and the solution slide names it and says why it is wrong.

## Exam updates (exam-1)

One slide with 2 to 4 cards. Each card keeps its type chip and colours (नई भर्ती · New vacancy,
अंतिम तिथि · Last date, एडमिट कार्ड · Admit card, रिज़ल्ट · Result), then the exam and what
happened in English and Hindi, then a grey line with the key numbers and dates copied exactly from
the official notice and the official website's domain. Delete the cards you do not use, and never
leave the `00,000` or `DD Mon YYYY` placeholders in a slide.

## Making a day's slides

```sh
FONTS=$(sh tools/get_fonts.sh /tmp/rkt-fonts)
mkdir -p /tmp/slides && cp tools/templates/ca-1-cover.html /tmp/slides/ca-1.html   # and so on
# edit only the text inside the copies, then:
python3 -I tools/render.py --fonts "$FONTS" --out YYYY-MM-DD --sheet /tmp/sheet.png /tmp/slides/*.html
```

Name the slide files after their post and position, because the JPEG takes the same name:
`ca-1` … `ca-4`, `exam-1`, `quant-1`, `quant-2`, `reasoning-1`, `reasoning-2`, `quiz-1` … `quiz-4`.
Look at the contact sheet before publishing.

## Rules render.py enforces

- No scripts, event handlers, links, images, remote URLs or CSS `url()`: text and inline styles only.
- Exactly 1080 x 1350 (or 1080 x 1080 for the profile picture).
- Nothing may overflow the slide or be wider than its box.
- All text must be in Baloo 2 or Mukta, and both fonts (with their Devanagari part for Hindi) must load.

When a slide fails, shorten its text. Do not shrink the template's font sizes, padding or gaps.

## Style to keep

Colours: background `#FFF8EC`, indigo `#1F2A6B`, body text `#2A2F45`, muted `#5A5F73`, saffron `#F28C28`,
dark saffron text `#A84C0A`, chips `#FFE3C4` with `#7A3304` text, answer green `#16794A`, light accent `#FFC58A`,
borders `#EADFCB`. Headings in Baloo 2, body in Mukta. Hindi with English alongside. No emoji.
Footer handle `@rozkitaiyari` on every slide. The date chip on each slide shows the posting date.
