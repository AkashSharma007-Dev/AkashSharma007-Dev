# Slide and Reel tools for @rozkitaiyari

Everything the daily run needs to turn a day's content into Instagram images and the daily Reel.

## Posting plan (from 15 Dec 2026)

Two posts a day, nothing else:

- **9:00 AM IST, one picture post**, topic by weekday:
  - Mon, Wed, Fri: current affairs carousel (`ca-1` … `ca-4`)
  - Tue, Thu: Polity, the next part of the 10-part Constitution series (`polity-<N>-1` … `polity-<N>-<K>`)
  - Sat: exam updates, one slide (`exam-1`), only when 2 or more updates are confirmed
  - Sun: weekly quiz (`quiz-1` … `quiz-4`)
- **6:00 PM IST, the 5-second challenge Reel** (`reel.mp4`), Quant and Reasoning on alternate days.

The page was sending 5 to 8 posts a day when Instagram began flagging its posts as potential spam
(10–13 Dec 2026), so keep to this plan.

## No engagement asks

Slides, Reels and captions never ask anyone to comment, like, share, send, save, tag or follow.
Instagram says it won't recommend content that it believes explicitly asks for engagement.
Navigation ("1/4 →", "विश्व · World →") and "Answer on slide 2" are fine.

## Files

- `templates/` holds one HTML fragment per slide type in the notebook theme (from 15 Dec 2026).
  `profile-picture` keeps the dark board as the page logo.
  Each is a single root `<div>`, 1080 x 1350 px, with inline styles only.
  - Current affairs carousel: `ca-1-cover`, `ca-2-india`, `ca-3-world`, `ca-4-gk-revision`
  - Polity series: `polity-1-cover`, `polity-2-content` (copy it for each content slide), `polity-3-exam-facts`
  - Exam updates: `exam-1-updates`
  - Sunday weekly quiz: `quiz-1-cover`, `quiz-2-questions` (use it twice: questions 1–5 and 6–10), `quiz-4-answers`
  - Page assets: `pinned-timetable`, `profile-picture` (1080 x 1080)
- `get_fonts.sh` downloads the brand fonts (Baloo 2, Mukta) from the npm registry.
- `render.py` renders slides to JPEG and refuses any slide that breaks the rules below.
- `reel.py` makes the daily 10-second Reel (1080 x 1920 MP4: question, 5-second countdown, answer)
  from a small JSON file; its docstring lists the fields. Text over its limits, or text that does not fit, is refused.

## Making the daily Reel

```sh
python3 -I tools/reel.py --fonts "$FONTS" --spec /tmp/reel.json --out YYYY-MM-DD/reel.mp4 --preview /tmp/reel.png
```

Use `"kind": "quant"` on Quant days and `"kind": "reasoning"` on Reasoning days. The Reel opens on
its own hook line (`hook_hi`, `hook_en`), promises a shortcut (Quant) or the trap (Reasoning) during
the 5-second countdown, and pays it off in the answer card (`answer_note_*`). Its fixed lines only
say that a new question comes every day at 6 PM. Viewers get only 5 seconds, so keep each question
short. Look at the preview and its "-answer" frame before publishing.

## Making a day's slides

```sh
FONTS=$(sh tools/get_fonts.sh /tmp/rkt-fonts)
mkdir -p /tmp/slides && cp tools/templates/ca-1-cover.html /tmp/slides/ca-1.html   # and so on
# edit only the text inside the copies, then:
python3 -I tools/render.py --fonts "$FONTS" --out YYYY-MM-DD --sheet /tmp/sheet.png /tmp/slides/*.html
```

Name the slide files after their post and position, because the JPEG takes the same name:
`ca-1` … `ca-4`, `polity-<N>-1` … `polity-<N>-<K>`, `exam-1`, `quiz-1` … `quiz-4`.
Look at the contact sheet before publishing.

## Hooks in the posts

- ca-1: the yellow box is the day's most striking confirmed fact, stated plainly (Hindi at most
  34 characters, English at most 40). The line under the "In this post" cells points to the quick
  check on the last slide.
- polity-1: the yellow "One fact" box is one striking confirmed fact from that part.
- ca-4 and polity-3: the yellow quick-check box asks a question whose answer is on an earlier slide
  of the same post, and names that slide.

## Polity slides

- `polity-1-cover`: the yellow chip "राजव्यवस्था · Polity · Part N of 10", the part's title in Hindi
  then English, the "One fact" box and four "In this post" cells.
- `polity-2-content`: one copy per content slide (usually 4). A heading in Hindi with English beside
  it, the chip "Part N · k/K", and 2 or 3 article cards: the yellow article tag, a short English
  title, the point in English and in Hindi, and an optional yellow note line (an amendment or a case).
  The footer names the next slide's topic.
- `polity-3-exam-facts`: always the last slide. A one-line revision table, the quick check, and
  "अगला भाग: … · Next: …" (on Part 10: "संविधान सीरीज़ पूरी · Constitution series complete").

## Exam updates (exam-1)

One slide with 2 to 4 cards. Each card keeps its type chip and colours (नई भर्ती · New vacancy,
अंतिम तिथि · Last date, एडमिट कार्ड · Admit card, रिज़ल्ट · Result), then the exam and what
happened in English and Hindi, then a coloured line with the key numbers and dates copied exactly
from the official notice and the official website's domain. Delete the cards you do not use, and
never leave the `00,000` or `DD Mon YYYY` placeholders in a slide.

## Rules render.py enforces

- No scripts, event handlers, links, images, remote URLs or CSS `url()`: text and inline styles only.
- Exactly 1080 x 1350 (or 1080 x 1080 for the profile picture).
- Nothing may overflow the slide or be wider than its box.
- All text must be in Baloo 2 or Mukta, and both fonts (with their Devanagari part for Hindi) must load.

When a slide fails, shorten its text. Do not shrink the template's font sizes, padding or gaps.

## Style to keep: the notebook theme

- Paper: `#FFFDF6` with faint blue ruled lines (`#E3ECF7`) and a red margin line (`#F3B9B5`) near
  the left edge.
- Text: blue-black ink `#1E2A44`; Hindi body text `#3B4A66`; muted text `#6B7A93`.
- Red pen `#C2352B` for English subtitles, numbers, key facts, note lines, chips and the short
  underline under each heading.
- Yellow highlighter `#FFE45C` for the highlight boxes and article tags (ink text `#1E2A44` on
  yellow, label text `#A12A1F`); an ink badge `#1E2A44` with highlighter text for inverse labels.
- Saffron `#F28C28` only for the round "र" brand mark and the profile-picture ring.
- Cards: white `#FFFFFF` with a 2 px rule `#D3DDEA` (dashed between table rows), corners 22–28 px.
- Exam chips: new vacancy `#0F7A55`, last date `#C2352B`, admit card `#1D5FAF`, result `#6B3FA0`.
- Headings in Baloo 2 (700–800), body in Mukta (400–700). Hindi with English alongside. No emoji.
- Footer handle `@rozkitaiyari` on every slide. The date chip shows the posting date.
- Reels use the same colours and keep everything that matters inside Instagram's safe area:
  250 px clear at the top, 420 px at the bottom and 96 px at each side.
