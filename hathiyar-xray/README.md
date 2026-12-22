# Hathiyar X-Ray: reel engine

This makes the 9:16 explainer reels for the Instagram series **बारूद से बुलेट तक** (*Gunpowder to Bullet*, 30 episodes). Each reel has:

- an animated blueprint ("X-ray") diagram
- a Hindi AI voiceover
- word-by-word subtitles in English or Hindi
- synthesised sound effects
- an original music bed

Everything runs offline on your own machine, with no paid APIs.

EP05–EP19 were made with this code in December 2026: flintlock, percussion cap, rifling, Colt revolver, the 1857 cartridge, Dreyse needle gun, brass cartridge, Henry lever-action, Gatling gun, Maxim gun, smokeless powder, .303 Lee-Enfield, Colt 1903 ("Bamtul Bukhara"), silencer and Thompson.

## What's in this folder

| Folder | Contents |
|---|---|
| `engine/` | `template.html` and `engine.js`. They draw the frame for any time `t`: camera, labels, cards and subtitles. |
| `tools/` | The pipeline scripts (see below). |
| `episodes/` | For each episode, a script (`epNN.json`) and a diagram (`epNN.svg`). EP07–EP09 have a Python generator for the diagram. From EP10 on, `gen_epNN.py` writes both files, using the shared helpers in `epkit.py`. |
| `music/` | The three original tracks as MIDI, and track A (रहस्य, the one in use) as FLAC. |
| `fonts/` | Baloo 2, Mukta, Rajdhani and JetBrains Mono, under the SIL Open Font License (licence files included). |
| `posts/` | Covers, bilingual captions, and the posting calendars for 22–25 Dec 2026 and 26 Dec 2026–4 Jan 2027. |

## Setup (once)

1. Install Node 18+ and Playwright's Chromium:

   ```sh
   npm ci
   npx playwright install chromium
   ```

2. Install ffmpeg (with libx264). For the music you also need FluidSynth and the FluidR3 GM SoundFont:

   ```sh
   sudo apt install ffmpeg fluidsynth fluid-soundfont-gm
   ```

3. Create a Python 3.10+ virtual environment with the pinned packages:

   ```sh
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```

4. Download the Kokoro voice model (about 115 MB, not stored in git) into `models/`, and check its hashes:

   ```sh
   mkdir -p models
   for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do
     curl -fL -o "models/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
   done
   sha256sum models/*
   # 6e742170d309016e5891a994e1ce1559c702a2ccd0075e67ef7157974f6406cb  models/kokoro-v1.0.int8.onnx
   # bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d  models/voices-v1.0.bin
   ```

   If the model files are somewhere else, set `KOKORO_MODELS` to that folder.

## Make a reel

```sh
PYTHON=.venv/bin/python sh tools/make.sh episodes/ep09.json out/ep09 out/EP09.mp4 music/A_rahasya.flac -8
```

`make.sh` runs these steps, which you can also run one at a time:

| Step | Command | Output |
|---|---|---|
| Voice | `python -I tools/voice.py <ep.json> <out>` | `voice.wav`, `timings.json` (one clip per line, so every line has exact times) |
| Effect cues | `node tools/render.js <ep.json> <out> events` | `events.json` |
| Effects | `python -I tools/sfx.py <out>` | `sfx.wav` |
| Subtitle check | `node tools/subcheck.js <ep.json> <out>` | Every subtitle chunk with its time; flags any chunk that wraps to two lines |
| Video | `node tools/render.js <ep.json> <out> video` | `video_noaudio.mp4` (1080×1920, 30 fps) |
| Cover | `node tools/render.js <ep.json> <out> cover` | `cover.jpg` (frame at `coverT`, without subtitles) |
| Stills | `node tools/render.js <ep.json> <out> stills:2.5,29` | `still_2.50.png`, … |
| Mix | `sh tools/mix.sh <out> <final.mp4> [music] [gain_db]` | Final reel. Voice at −16 LUFS; music ducked under the voice; master at −14 LUFS, true peak −1.5 dB. |

Leave out the music file to get a version without music (for example, to add a sound inside Instagram instead).

To rebuild the music: `python -I tools/music.py <folder>`. This writes the three tracks from the code. Set `SOUNDFONT` if FluidR3_GM.sf2 is not in `/usr/share/sounds/sf2/`.

To change EP10 or later, edit its generator and run it first, because it overwrites the two episode files:

```sh
python3 episodes/gen_ep10.py
```

Before saving, the generator checks that every animated part exists in the diagram, every time reference points to a real line, and the voice text has no digits or Latin letters.

## Captions and calendar

`python posts/captions.py posts` rewrites the caption files (EP05–EP19). Each caption has:

- a keyword-first English line, then the Hindi line
- the English text, then the Hindi text
- the series line
- five hashtags

The script refuses captions over 2,200 characters, with more than 5 hashtags, or with "comment / tag / share" bait.

`python posts/calendar.py` rebuilds the reminders: 7:30 PM IST each day, a 15-minute alert, and the caption inside the event.

```sh
python posts/calendar.py posts/Hathiyar-XRay_Dec22-25_v2.ics         # EP06–EP09
python posts/calendar.py posts/Hathiyar-XRay_Dec26-Jan04.ics dec26   # EP10–EP19
```

## Episode format (`episodes/epNN.json`)

Top-level fields:

| Field | Meaning |
|---|---|
| `ep`, `total`, `era` | Episode number, series length, and the era shown in the corner |
| `svg` | Diagram file name in the same folder, e.g. `ep09.svg` |
| `hook` | `{kicker, title}`: the first-seconds title |
| `cover` | `{kicker, title, pill}`: the cover |
| `compactKicker`, `compact` | The small header after the hook |
| `frameTag`, `frameTag2` | Tags on the diagram frame |
| `cam0` | Start camera `{x, y, s}` |
| `coverT` | Time used for the cover |
| `speed`, `tail` | Voice speed (1.15 in use) and silence at the end |
| `subLang` | `"en"` shows `sub_en`; anything else shows `sub` (Hindi) |

Each entry in `lines` is `{id, say, sub, sub_en}`:

- `say` is what the voice reads. Write numbers as words, e.g. "अठारह सौ सत्तावन".
- `sub` and `sub_en` are what the screen shows. Use digits there, and wrap the words to highlight in `{…}`.

A `{highlighted phrase}` stays together on one screen. English subtitles are measured in the real font, so they never wrap.

`actions` drive the animation. Any time can be a number of seconds or a reference to a line:

- `"l3"`: start of line 3
- `"l3.end"`: end of line 3
- `"l3@0.6"`: 60% of the way through line 3
- `["l4", 0.4]`: 0.4 s after line 4 starts

| `t` | What it does |
|---|---|
| `set`, `anim` | Set or animate `rot`, `tx`, `ty`, `op` or `sc` of an SVG element by `id` (`pivot` for rotation and scale) |
| `cam` | Camera move `{x, y, s}` |
| `focus` | Ring and label on a point |
| `label` | Callout with a leader line; `color` is `ora`, `red` or `green` |
| `sparks`, `flash`, `muzzle`, `travel`, `rain`, `draw`, `spinring`, `hot`, `qmark` | Effects |
| `stamp` | Big centre text (`text`, `sub`, `mono`, optional `bigSize`) |
| `card` | List card; each row has `icon` (`x`, `ok` or `n`), `text` and `tag` |
| `endcard` | Next-episode card |
| `sfx` | Extra sound: `click`, `tear`, `hit` or `whoosh` |

## Safety

The engine treats episode files as untrusted input:

- **Diagrams.** SVGs are parsed strictly and stripped of scripts, event handlers, outside links and embedded HTML.
- **Text.** Every piece of text is HTML-escaped. Colours, sizes and class names are checked against allowed values.
- **Page.** It runs under a Content Security Policy and is offline: any request to a non-local address is blocked.
- **Scripts.** They check paths, numbers and lengths before doing anything:
  - the diagram must be a plain file name next to the episode
  - the music gain must be a number from −40 to 0
  - an episode can be at most 180 s long
- **Commands.** Commands run without a shell.

## Licences

- Fonts: SIL Open Font License 1.1 (see `fonts/OFL-*.txt`).
- Music, sound effects, diagrams and code: original work for this series.
- Voice model: Kokoro (Apache 2.0); it is downloaded, not included.

Mark the reels as AI-generated audio when you post them.
