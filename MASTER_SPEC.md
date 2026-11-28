# 🧭 MASTER SPEC: "Chart-Paper Explainer" video style

The reusable recipe for turning **any talk or video (any language)** into an **English, voice-led, data explainer** in the chart-paper / dark-cockpit style used by [junior-dev-pilots](https://github.com/rifaterdemsahin/junior-dev-pilots) and [november-2026-last-video](https://github.com/rifaterdemsahin/november-2026-last-video).

Follow it top to bottom for a new video. A per-video `SPEC.md` only records what is **specific** to that video (source, thesis, scenes, sources to verify); everything else lives here.

---

## 0. What this style is

| | |
|---|---|
| **Format** | 16:9, 1920×1080, 30 fps, 4–18 min long-form (+ optional 45 s shorts) |
| **Spine** | One thesis, argued with real numbers, scene by scene. Every scene = one voice line + one picture of one idea. |
| **Voice** | English narrator drives the clock. No on-camera presenter. |
| **Look** | Light *chart paper* for numbers and story; *dark cockpit* for turning points and the close. Orange = the decline / the loser. Teal = the upswing / the winner. |
| **Engine** | [HyperFrames](https://hyperframes.heygen.com): HTML + CSS + GSAP on a paused, seekable timeline → MP4. |
| **Delivery** | Web player + MP4 + timecoded review page on Fly.io; repo on GitHub. |
| **Honesty** | Every figure is sourced in `SPEC.md §Sources` and in the YouTube description (not on screen: the creator prefers clean frames). The source's own caveats stay in the narration. |

---

## 1. Pipeline (inputs → outputs)

```
YouTube URL ─▶ 1 download ─▶ 2 transcribe ─▶ 3 translate+adapt ─▶ 4 voiceover ─▶ 5 compose
            ─▶ 6 check+snapshot ─▶ 7 render ─▶ 8 ship (commit·push·fly deploy) ─▶ 9 review ─▶ back to 3/4/5
```

| # | Step | Command / file | Output |
|---|---|---|---|
| 1 | Download audio | `yt-dlp -x --audio-format mp3 -o "%(id)s.%(ext)s" "<URL>"` (inside `transcripts/`) | `transcripts/<id>.mp3` (**git-ignored**) |
| 2 | Transcribe | `whisper <id>.mp3 --language <tr\|..> --model small --output_format all --output_dir .` | `transcripts/<id>.{txt,srt,vtt,json,tsv}` |
| 3 | Translate + adapt | Write `scripts/vo.json` by the rules in §4 | 1 English line per scene |
| 4 | Voiceover | `python3 scripts/make_vo.py` | `assets/vo-NN.wav`, `assets/vo.durations.json` |
| 5 | Compose | `python3 scripts/build_composition.py` | `index.html`, `scenes.json`, `player.html` |
| 6 | Check | `npx hyperframes check` then `npx hyperframes snapshot --at <t1,t2,…>` and **look at the frames** | 0 errors; frames read |
| 7 | Render | `npx hyperframes render -q draft -o renders/draft-vN.mp4` (final: `-q delivery`) | MP4 with AAC audio |
| 8 | Ship | `git add -A && git commit && git push` → `fly deploy --ha=false` | live at `https://<app>.fly.dev/` |
| 9 | Review | Reviewer uses `/review.html` → **📋 Copy for Claude** → paste in chat → log in `FEEDBACK.md` | next version |

> **Rule: always commit, push and deploy after every change.** No local-only states.

### Tooling setup (macOS, once)

- `brew install ffmpeg yt-dlp openai-whisper flyctl` (Homebrew Python blocks `pip install`: never pip into it).
- Kokoro TTS venv: `uv venv ~/.venvs/kokoro --python 3.12 && uv pip install --python ~/.venvs/kokoro/bin/python kokoro-onnx soundfile`; run TTS with `HYPERFRAMES_PYTHON=~/.venvs/kokoro/bin/python`.
- HyperFrames CLI via the skill launcher: `node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs <cmd>` (≙ `npx hyperframes <cmd>`); pin the version in `package.json`.
- Never pipe a long job into `| tail` without `set -o pipefail`: it hides failures (exit 0 on a crash).

---

## 2. Repository layout

```
/
├── MASTER_SPEC.md          ← this file (style + process, reused across videos)
├── SPEC.md                 ← this video: source, thesis, scene table, translation fixes, sources to verify
├── FINAL_SCRIPT.md         ← generated: read-through + shooting script (timecodes, on-screen, visual, narration)
├── IMPROVEMENTS.md         ← ranked upgrade plan (voice, music/SFX, fal.ai media, packaging)
├── FEEDBACK.md             ← carried-over rules, known gaps, review rounds
├── README.md               ← links: live player, review page, MP4, repo
├── transcripts/<id>.*      ← source-language transcript (mp3 ignored)
├── scripts/
│   ├── vo.json             ← SOURCE OF TRUTH for the words: [{id, label, text}]
│   ├── make_vo.py          ← vo.json → assets/vo-NN.wav + vo.durations.json
│   ├── scenes.py           ← scene markup + reveal cues + rule numbers (EDIT THIS for visuals)
│   ├── build_composition.py← scenes.py + durations → index.html, scenes.json, player.html
│   ├── make_final_script.py← vo.json + index.html → FINAL_SCRIPT.md
│   └── composition.css     ← the design system (§3)
├── assets/vo-NN.wav        ← voice lines
├── index.html              ← GENERATED HyperFrames root composition (never hand-edit)
├── player.template.html    ← web player; generator injects SCENES + TOTAL_DURATION
├── player.html             ← GENERATED
├── review.html             ← timecoded feedback UI on the MP4
├── renders/draft-vN.mp4    ← renders (ignore renders/.* temp dirs)
├── Dockerfile · nginx.conf · fly.toml · .dockerignore · .gitignore
└── package.json · hyperframes.json · meta.json · CLAUDE.md · AGENTS.md
```

---

## 3. Design system

### 3.1 Tokens

| Token | Value | Use |
|---|---|---|
| `--paper` | `#F3F0E8` + 96 px grid lines `rgba(14,22,38,.055)` 2 px | light scenes |
| dark ground | `#0A1020` + 96 px grid `rgba(11,181,164,.09)` | dark scenes (`.scene.dark`) |
| `--ink` | `#0E1626` | text, structural lines, "baseline" bars |
| `--grey` | `#5F6A7D` | labels, source lines |
| `--orange` | `#E5470E` (labels on white: `#C2410C` for 4.5:1 contrast) | decline, cost, the loser, the warning |
| `--teal` | `#08897C` on paper, `#0BB5A4` on dark | growth, the winner, the answer |
| card | `#FFFFFF`, 3 px `rgba(14,22,38,.12)` border, 28 px radius, shadow `0 24px 60px rgba(14,22,38,.09)` | a stat or a claim |

**Colour grammar:** orange and teal are *meaning*, not decoration. One accent idea per scene: the thing going down is orange, the thing going up is teal, everything else is ink.

### 3.2 Type (all bundled in HyperFrames; no @font-face needed)

| Role | Face | Size |
|---|---|---|
| Headline `.h` | Outfit 800, −2% tracking, 1.04 line-height | 84 px, top 120 px, max-width 1700 px |
| Kicker `.kick` | JetBrains Mono 600, +14% tracking, caps, orange (teal on dark) | 26 px, top 64 px |
| Big numbers `.num` / `.big` | Archivo Black, −3% tracking | 90–300 px |
| Body `.sub`, card `p` | Inter 500 | 32–36 px |
| Labels `.mono` | JetBrains Mono 600 caps | **≥ 28 px** |
| Source line `.src` | JetBrains Mono 500, grey, bottom 40 px | 28 px |

Headline emphasis: `<em>` = orange word, `<strong>` = teal word. One emphasised phrase per headline.

### 3.3 Grid and safety

- 96 px outer margins; content inside x 96–1824, y 64–1040.
- Reading text ≥ 28 px (phone floor). Too many words → cut words, never shrink type.
- A hero (number, chart, object) fills ≥ 40% of the frame width or height.

### 3.4 Scene anatomy (every scene)

```
.kick       CONTEXT IN MONO CAPS            (who / where / when)
.h          The claim, with one <em>/<strong> word
[hero]      the one picture: bars | big number | cards | diagram | receipt | list
.sub/.chip  one supporting sentence or the honesty caveat (optional)
.tracker    1 OWN · 2 PILOT · 3 … · 4 …      (rule progress, scenes inside a rule section)
```

### 3.5 Component library (`scripts/composition.css`)

| Component | Markup | Use it for |
|---|---|---|
| **Vertical bars** | `.bars > .col > (.v.num, .b[height], .lbl)` | then vs now; forecasts (2–4 bars) |
| **Horizontal bars** | `.hbars > .row > (span, .hb[width], b)` | comparing 2–3 rates (productivity vs profit vs pay) |
| **Stat card** | `.card` + `.mono` label + `.num` | one figure with its label; border colour = meaning |
| **Card pair / trio** | 2–3 `.card` at fixed lefts | before/after, contrast; a trio only when the three are genuinely parallel |
| **Big number** | `.big` / `.num` + `count` cue | the headline figure counts up |
| **Strike & replace** | `.big.strike` + `.bar` + new `.big` | myth → truth ("OLD GAME" → "NEW RULES") |
| **Line chart (SVG)** | `<path class="ln" pathLength="1">` + `draw` cue | trends, divergence, the "split" |
| **Step line** | SVG path of steps | erosion over time |
| **Metaphor diagram** | SVG (road vs wild path, a well draining, a pie slice) | the abstract idea as an object |
| **Receipt** | `.receipt > .line > (span, b)` | prices, per-unit costs |
| **Stats strip** | `.stats > .st > (.num, p)` | a company story in 4–5 numbers |
| **Rules list** | `.rules > .r > (.n, text)` | the close: the numbered takeaways |
| **Stamp** | `.stamp` | a disruptor arriving ("+ AI") |
| **Chip** | `.chip` | the honesty caveat |
| **Rule banner** | `rule_banner(n, title)` → `.rule-banner > (.rn, .rt)` | replaces the headline at the start of each rule section |
| **Rule tracker** | `rule: n` on the scene → `.tracker > .pill(.done/.on)` | persistent 1-2-3-4 progress, bottom-left |
| **Money bill split** | `.bill > .bill-in > .seg.wk/.seg.ow` + `to` flexGrow + `count` with `from` | "of every $100": a share shrinking |
| **Emoji / icon rider** | `.emo` or `.plane` + `ride` cue on an SVG path id | a character travelling along a line (rich 🤑 vs poor 😟, a plane on a route) |
| **Old vs new price** | `.cmp.old` (struck through) + `.receipt` | pricing-model shift |
| **B-roll slot** | `.broll` (dashed, labelled) | a real screen recording to capture: never fake a real product UI or a real person's post |
| **Star field** | `stars(seed, n, w, h)` (deterministic) | the unknown / scale / ambition |
| **CTA card** | `.skool` | community invite in the final scene |

### 3.5b Emoji

Allowed **as characters** (riders on a chart, a 🎓 in a CTA) when they carry meaning; never as bullet decoration. Max 2 per scene.

### 3.6 Light vs dark

- **Light (paper):** data, evidence, case studies (≈ 70% of scenes).
- **Dark (cockpit):** the reframe (scene 2), the principle (e.g. "AI is a workhorse"), a hero case, and the close.
- Alternate so no more than ~4 light scenes run in a row.

---

## 4. Script: translation and adaptation rules

1. **Structure first.** Read the whole transcript; list its arguments in order; map each to one scene (12–20 scenes for 5–8 min).
2. **One scene = one voice line ≈ 35–60 words ≈ 14–25 s.** About 19 spoken words per idea revealed.
3. **Condense, don't transcribe.** Keep every argument and its strongest number; drop repetition and asides. Target ~150 English words per minute; expect ~3:1 compression from a casual talk.
4. **Clean language.** No profanity, no insults.
5. **Localise.** Drop references only the source audience knows (local apps, local statistics); keep vivid images that travel.
6. **Fix ASR errors before translating** and list each fix in the video's `SPEC.md` (names, companies and products are the usual casualties: "EI" → AI, "Golden Sachs" → Goldman Sachs, "VIX" → Wix…).
7. **Numbers:** say them as words in `vo.json` ("fifty three", "four point seven five billion") so TTS reads them right; show them as figures on screen.
8. **Drop what you can't reconstruct.** Garbled claims or unclear sources → leave out and note "left out of vN" in `SPEC.md §Sources`.
9. **Keep the honesty beats** (the source's own caveats) and add one where a number is contested.
10. **Retention structure:**
    - **Hook (scene 1):** the bold line plus the headline number within ~12 s.
    - **Scene 2:** the old deal is dead; promise the N rules.
    - **Signpost every rule** as its section starts ("Rule two: …").
    - **A pattern interrupt** every ~60 s or after 3+ data scenes ("Too many numbers? Remember one.").
    - **An open loop** at the end of a section that bridges into the next rule.
    - **Last scene:** recap the rules → ask "which rule is yours this year?" → community CTA (Delivery Pilot on Skool; students free at Eventbrite meetups + Skool).
11. **Credit the source** in the description (the creator prefers no on-screen credit). If the source is a third party, confirm the rights or frame the piece as commentary before publishing.

### `scripts/vo.json` format

```json
[{"id":"s01","label":"Hook: the $100 split","visual":"Animated $100 bill splits ...","text":"If you're not wealthy today, ..."}]
```

`id` = scene id (`sNN`), `label` = player menu + FINAL_SCRIPT heading, `visual` = the shooting-script visual note, `text` = exactly what the narrator says.

---

## 5. Voiceover

| | Draft | Final |
|---|---|---|
| Engine | Kokoro (local, free): `npx hyperframes tts "<text>" -v bm_george -o assets/vo-NN.wav` | HeyGen Voice Turbo or a voice clone (`npx hyperframes auth login`) |
| Voice | `bm_george` (British male), speed 1.0 | the creator's own voice |
| Level | track `data-volume="0.9"`, mean ≈ −22 dB, peak ≈ −5 dB | same |
| Music | none in drafts | underscore bed at −18 dB under voice, ducked on lines |

One WAV per scene. Durations are measured and written to `assets/vo.durations.json`; **timing is derived from them, never typed by hand.**

---

## 6. Timing and motion

### 6.1 Timeline maths (in `build_composition.py`)

```
VO_LEAD = 0.4 s   voice starts after the cut
GAP     = 1.0 s   breath after each line
OVERLAP = 0.7 s   wipe transition overlap
END_HOLD= 3.0 s   last frame hold

start[i+1] = start[i] + VO_LEAD + vo[i] + GAP
dur[i]     = VO_LEAD + vo[i] + GAP + OVERLAP        (last: + END_HOLD instead of OVERLAP)
total      = start[last] + dur[last]
```

### 6.2 Motion vocabulary (the only moves allowed)

| Cue | Motion | Ease / duration |
|---|---|---|
| scene in | left-to-right `clipPath` wipe | power3.inOut, 0.7 s |
| scene life | whole scene pushes 1.00 → 1.03 | linear, full duration |
| headline | rise 40 px + fade | power3.out, 0.8 s, at +0.5 s |
| `rise` / `riseX` | up 50 px / in from right 80 px + fade | power3.out, 0.8 s |
| `pop` | scale 0 → 1 | back.out(2), 0.6 s |
| `fade` | opacity | power2.out, 1 s |
| `grow` / `growX` | bar from its base | power3.out 1.2 s / power2.out 1 s |
| `draw` | SVG stroke draws on | power2.inOut, 2.5–4 s |
| `count` | number counts to its value (`extra=[to, pre, suf, dec, from?]`, so it can count *down* from a previous value) | power2.out, 1.6 s |
| `to` | any GSAP vars (`extra={...}`), e.g. `flexGrow` to resize a bill segment, `x/y` to pop a pie slice | per vars |
| `ride` | element follows an SVG path (`extra=["#pathId", seconds, rotate?]`, MotionPathPlugin; `rotate=90` for the plane icon) | power2.inOut |
| `drain` | fill sinks to 12% | power2.inOut, 4 s |

### 6.3 Cues

Each reveal is cued as a **fraction of its scene's voice line**: `(selector, kind, fraction, extra)`. Reveal a thing **when the voice names it**: estimate where the word falls in the line (word index ÷ word count). v2+: transcribe the VO (`npx hyperframes transcribe`) and cue on word timestamps.

Selector rules: scope everything under the scene id. To pick the *n*-th match use `"selector@n"` (0-based). **Never use `:nth-of-type` on `.card`**, because it counts every `div` in the scene and silently matches nothing.

---

## 7. The generator contract (`scripts/scenes.py` → `scripts/build_composition.py`)

```python
S.append(dict(
  id="s04", dark=False, rule=0, kick="BLOCK (CASH APP)",
  html="""<div class="h">Fewer people. <strong>More profit.</strong></div> ... """,
  anims=[(".card@0","rise",0.10,None), (".c1","count",0.25,[-40,"","%",0]), (".chip","rise",0.62,None)]))
```

- The generator writes `index.html` (root `data-composition-id="main"`, one `<section class="scene clip">` per scene, one `<audio id="voNN" class="clip">` per line), `scenes.json` (ids, starts, labels, total) and `player.html` (from `player.template.html`).
- `index.html` and `player.html` are **build outputs**. Edit the generator, CSS or `vo.json`, then rebuild.
- HyperFrames contract it satisfies: every timed element has `class="clip"`, `data-start` and `data-duration`; one paused root timeline registered on `window.__timelines["main"]`; no `Date.now()`, no random values, no network calls; audio as separate `<audio>` elements with ids.

---

## 8. QA gate (before every ship)

1. `npx hyperframes check`: **0 errors**. Warnings you may accept: `nested_structure_needs_subcomposition`, `composition_file_too_large` and `timeline_track_too_dense` (the single-file pattern). Everything else gets fixed:
   - `GSAP target not found` → a dead selector (see §6.3).
   - `text_below_floor` → raise to 28 px.
   - `contrast` → darken the orange label (`#C2410C`).
   - `text_occluded` exactly at a scene's start time → false positive from the clip-path wipe (the checker ignores `clipPath`); accept it after confirming in the snapshot.
   - `text_box_overflow` / `canvas_overflow` → shrink that number or widen its card.
2. `npx hyperframes snapshot --at <each scene at 90% of its length>` → read the contact sheet: no collisions, no off-frame paths, every number readable, labels not crossing lines.
3. After the render: `ffprobe` (h264 + aac, expected duration), one extracted frame, `ffmpeg -af volumedetect` (mean ≈ −22 dB).
4. Live: `curl` the player, `/review.html`, the MP4 (`video/mp4`) and one WAV (`audio/wav`) for 200.

---

## 9. Web delivery (Fly.io)

- **nginx:alpine** on port 8080; `/` → `player.html`; `.md/.txt/.srt/.vtt` served as UTF-8 text; `/assets/` sets `types { audio/wav wav; audio/mpeg mp3; }` and `Accept-Ranges`; `/renders/` is cacheable with ranges.
- `Dockerfile` copies: `player.html review.html index.html *.md scenes.json`, `scripts/vo.json`, `assets/vo-*.wav`, `transcripts/<id>.{txt,srt}`, `renders/`.
- `fly.toml`: `primary_region = "lhr"`, `auto_stop_machines = "stop"`, `min_machines_running = 0`, 256 MB shared CPU. First deploy: `fly apps create <repo-name>`, then `fly deploy --ha=false`.
- Pages: **`/`** player (iframe of `index.html` + synced `<audio>`, scene menu, scrubber) · **`/review.html`** feedback · **`/renders/draft-vN.mp4`** · `/SPEC.md` · `/SCRIPT.en.md` · `/FEEDBACK.md` · `/transcripts/<id>.txt`.

---

## 10. Review loop

1. Reviewer opens `/review.html`, plays the MP4, presses **N** at a moment, picks a type (visual / voice / script / timing / fact / other) and a priority (must / should / nice), writes the note, then **⌘+Enter**.
2. **📋 Copy for Claude** produces `N. **[mm:ss.s] SNN · type · PRIORITY**: note`, followed by that scene's voice line → paste in chat.
3. Log the notes in `FEEDBACK.md` under "Draft vN: your notes" and act on them by type:
   - voice / script → `vo.json` → `make_vo.py`
   - visual / timing → `build_composition.py` / `composition.css`
   - fact → `SPEC.md §Sources` + the scene's `.src`
4. Rebuild → `make_final_script.py` → check → render `draft-v(N+1).mp4` → bump `VERSION` + MP4 path in `review.html` and the title in `player.template.html` → commit, push, deploy.
5. A larger rewrite (a retention brief) → keep the previous `vo.json` as `scripts/vo.vN.json` and log the brief and each note → change in `FEEDBACK.md`.

---

## 11. Banned in this style

neon, glow, lens flares, particles · purple/blue gradients, glass cards · everything appearing at once · text that moves while it's read · KPI grids of decorative numbers · logos docked in corners · profanity · `VERIFY`/source lower-thirds on screen (keep sources in SPEC + description) · a finished diagram dropped on screen in one go (build it as the voice names each part).

---

## 12. New video checklist

- [ ] New repo; copy `MASTER_SPEC.md`, `scripts/`, `player.template.html`, `review.html`, `nginx.conf`, `Dockerfile`, `.dockerignore`, `.gitignore`, `package.json`, `hyperframes.json`, `CLAUDE.md`; set the `fly.toml` app name
- [ ] Download and transcribe the source (§1.1–2)
- [ ] Write `SPEC.md` (source, thesis, scene table, ASR fixes, sources to verify)
- [ ] Write `scripts/vo.json` (§4) → `make_vo.py`
- [ ] Write the scenes in `build_composition.py` (§3.5 components, §6 cues) → build
- [ ] QA gate (§8)
- [ ] Render `draft-v1.mp4`
- [ ] Update README links; commit → push → `fly apps create` → `fly deploy`
- [ ] Send `/review.html`; loop (§10)
- [ ] Before publishing: verify every source, swap in the final voice, add music, confirm rights
