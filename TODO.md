# ✅ TODO: what's still missing before publishing

Status after **draft-v3** (2026-11-28). Done items are listed so the gap is clear; open items are ranked. Each open item says **who** has to do it: some need you (a camera, your accounts, your links or your judgement).

## Done in v3 (from [IMPROVEMENTS.md](IMPROVEMENTS.md))

- [x] **Real voice:** ElevenLabs *George* (British storyteller) via fal.ai replaces Kokoro; loudness-normalised (`scripts/make_vo.py`)
- [x] **Word-timed reveals:** every key number and card lands on its spoken word (ElevenLabs timestamps → `WORD_CUES` in `scripts/scenes.py`)
- [x] **Music bed:** 4 act cues (tense → hopeful → driving → wonder) generated with CassetteAI on fal, crossfaded and **side-chain ducked** under the voice (`scripts/make_audio.py`)
- [x] **Sound design:** 8 ElevenLabs SFX (whoosh, tick, thud, swell, marker, jet, rule chime, riser), auto-placed on cuts, counts, pops, bars, planes and rule banners
- [x] **Hero visuals:** fal Nano Banana stills → Kling image-to-video for scene 06 (liquid-cooled rack), 09 (cockpit above clouds) and 15 (deep space) (`scripts/make_media.py`, prompts in `scripts/media.json`)
- [x] **Thumbnail kit:** 3 thumbnails (fal backgrounds + HTML headlines) → `renders/thumb-{a,b,c}.png`, 4 title options and a ready description with chapters (`/thumbnails.html`)
- [x] **Captions file:** `captions/en.srt` (154 cues from the word timings) to upload to YouTube

## Open: needs you

| # | Item | Why it matters | How |
|---|---|---|---|
| 1 | **Fact-check every number** | It's a numbers video; one wrong figure costs credibility. On-screen VERIFY lines were removed, so this is the only safeguard | Go through `SPEC.md §5`, replace the `[ADD VERIFIED SOURCES]` block in the description (`/thumbnails.html`) |
| 2 | **Rights to the source** | The structure and examples come from a third-party Turkish video, and the on-screen credit was removed | Get the creator's OK, or credit them in the description |
| 3 | **Lovable screen recording (s13, ~3:53)** | lovable.dev blocks automated browsers with a Cloudflare check, so this one needs you. Base44 (s14) is done ✅ | Follow `docs/SCREEN_RECORDING.md` Option B (⌘⇧5, ~15 s), send me the file path |
| 4 | **Skool + Eventbrite links** | The CTA and description point to them | Paste them into the description's `[ADD LINK]` lines |
| 5 | **Pick the thumbnail and title** | Packaging drives click-through | Recommended: thumbnail **A** + title "The 4 New Rules of the AI Economy"; A/B test with B |
| 6 | **Personal story (10 s) in Rule 2** | The one thing an AI-made channel can't copy | Record one Delivery Pilot / onboarding anecdote → insert after scene 09 |
| 6b | **Intro in your own voice and photo** | The intro (s02i, ~0:35) is in George's voice saying "I'm Rifat"; your real voice and face make it authentic | Record the line, or clone your voice; drop a photo at `assets/me.jpg` and I'll rebuild |
| 7 | **Voice: your own clone?** | George is good; your voice builds the channel | ElevenLabs Professional Voice Clone → set `VOICE` in `scripts/make_vo.py`, re-run, and everything re-times |
| 8 | **Listen-through on headphones** | Generated music can have odd moments; SFX levels are first guesses | Note anything on `/review.html` (type: voice/other) |

## Done in v4

- [x] **Base44 screen recording (s14):** automated, public site, prompt typed but not submitted, promo bar hidden (`scripts/record_broll.py`, `docs/SCREEN_RECORDING.md`)
- [x] **CTA scene:** the ending split into a centred recap (s16) and a centred **Delivery Pilot on Skool** end card (s17); both lines re-voiced with George (2 paid calls, logged)

## Open: Claude can do next

| # | Item | Notes |
|---|---|---|
| 9 | **Burned-in captions** (word highlight) | For Shorts and sound-off viewing. YouTube CC from `en.srt` covers long-form already |
| 10 | **4 Shorts** (one per rule, 1080×1920, ~45 s) | Reuse the scenes as portrait compositions + the same voice lines |
| 11 | **More hero media** | Scene 01 (torn bill photo behind the HTML bill), 05 (price tag re-stickered), 11 (well) |
| 12 | **Grade hero clips** with `npx hyperframes media-treatment` | Currently colour comes only from the prompts + a dark shade overlay |
| 13 | **Split into sub-compositions** | Clears the remaining HyperFrames structure warnings; makes Studio editing easier |
| 14 | **Delivery-quality render** (`-q delivery`) | Only after your final review; slower than the draft |
| 15 | **YouTube chapters check** | Chapters are generated from `scenes.json`. Confirm the first is 0:00 and each is ≥ 10 s |
| 16 | **Disclosure** | Mark "altered or synthetic content" on upload (AI voice + AI imagery) |

## Housekeeping

- **fal.ai spend for draft-v3** (made before the call log existed; from the session record):
  - ElevenLabs TTS: 16 scene lines + 2 tests (~4.6k characters)
  - ElevenLabs SFX v2: 8 effects + 1 test (v1: 1 failed call)
  - CassetteAI: 4 music cues + 1 test; CassetteAI SFX: 1 test
  - Nano Banana 2: 3 hero stills + 3 thumbnail backgrounds
  - Kling v2.1 standard image-to-video: 3 × 10 s clips

  Check the exact total in the fal.ai dashboard. From now on every call is logged in `perf/fal_calls.jsonl`.

- The **fal key** you shared is valid for one day and lives only in a session-only file (never committed). Re-running `make_vo.py`, `make_audio.py`, `make_media.py` or `make_thumbs.py` after it expires needs a new `FAL_KEY`.
- Music **act stems** (`assets/music/act-*.wav`, 60 MB) are git-ignored. `make_audio.py --remix` needs them locally; without them, `make_audio.py` regenerates new ones (different music).
- Known false positive: HyperFrames `check` flags `text_occluded` at the exact moment of a wipe (it ignores `clip-path`). Accepted after checking the frame.
