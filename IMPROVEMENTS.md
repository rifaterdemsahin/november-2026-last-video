# 🚀 IMPROVEMENTS: taking "The New Rules of the AI Economy" from draft to publish

> **Status (draft-v3, 2026-11-28):** #1 voice ✅ (ElevenLabs George) · #2 music + SFX ✅ · #3 word-timed reveals ✅ · #5 hero imagery ✅ (scenes 06, 09, 15) · #6 thumbnail kit ✅ · #7 captions file ✅ (burned-in still open). What's left: **[TODO.md](TODO.md)**.

Where v2 stands: a clean, readable, data-driven explainer (5:08, 16 scenes) with a **placeholder voice**, **no music or sound design**, **two empty B-roll slots** and **flat vector visuals only**. Most of the remaining gap to a channel-quality video is **sound** and **real imagery**. This doc ranks what to do, how to do it in this repo, and where fal.ai fits.

> Model names and slugs on fal.ai change often. Check [fal.ai/models](https://fal.ai/models) for the current slug and price before wiring one in.

---

## 0. Priority order (do these in this order)

| # | Upgrade | Impact | Effort | Tool |
|---|---|---|---|---|
| 1 | **Real voice** (your own clone, or a premium TTS) | ★★★★★ | S | ElevenLabs (direct or on fal) / HeyGen voice clone |
| 2 | **Music bed + sound effects** on every reveal | ★★★★★ | M | fal: music + SFX models; HyperFrames audio tracks |
| 3 | **Word-timed reveals** (numbers land on the spoken word) | ★★★★ | S | `npx hyperframes transcribe` on the new VO |
| 4 | **Fill the B-roll slots** with real screen recordings (Lovable, Base44 posts) | ★★★★ | S | QuickTime / OBS, your own captures |
| 5 | **Hero imagery per rule** (cockpit, $100 bill, talent well, starfield) | ★★★★ | M | fal: FLUX / Nano Banana images → Kling / Veo image-to-video |
| 6 | **Thumbnail + title kit** | ★★★★ | S | fal image models + `thumbnails.html` like junior-dev-pilots |
| 7 | **Captions** (burned-in, word-highlight) | ★★★ | S | HyperFrames captions from the VO transcript |
| 8 | **Shorts cut-downs** (4 × 45 s, one per rule) | ★★★ | M | HyperFrames portrait compositions |
| 9 | **Fact pass** (sources in the description) | ★★★ | M | `SPEC.md §5` checklist |
| 10 | **Presenter cameo** (intro + CTA on camera or as an avatar) | ★★ | M–L | your camera / HeyGen avatar |

---

## 1. Audio (the biggest single upgrade)

### 1.1 Voice

The current voice is Kokoro `bm_george`: free and local, but it sounds synthetic, its pacing is flat and it has no emphasis. Options, best first:

1. **Record it yourself.** Read `FINAL_SCRIPT.md` → one take per scene → save as `assets/vo-NN.wav`. Then `make_vo.py` is skipped and only the durations need measuring. Most authentic for a channel.
2. **Clone your voice.** ElevenLabs (Professional Voice Clone) or HeyGen (`npx hyperframes auth login`, then the media-use voice flow). This lets every future script iteration re-voice in minutes.
3. **Premium stock TTS on fal.ai.** fal hosts ElevenLabs TTS (multilingual v2 / turbo), MiniMax Speech (HD) and others. These are pay-per-character with no extra subscription.

**How to wire it in:** add a `--engine` switch to `scripts/make_vo.py` (`kokoro | fal | files`), call fal's TTS endpoint per scene with the `text` from `vo.json`, and save `assets/vo-NN.wav`. Durations are re-measured automatically, so the whole film re-times itself.

**Settings to aim for:** about 155 wpm, slightly more stability for a documentary read, emphasis on the numbers. Export 48 kHz WAV and normalise to **−16 LUFS** integrated for YouTube (`ffmpeg -af loudnorm=I=-16:TP=-1.5:LRA=11`).

### 1.2 Music

- **One underscore bed** for the whole film, with mood changes at the act turns: tension (hook to scene 05) → lift (Rule 1) → drive (Rules 2–3) → wonder (Rule 4) → warm resolve (CTA).
- **Make it on fal.ai** with a text-to-music model (Stable Audio, Lyria-class or similar). Prompt per act: e.g. *"minimal documentary underscore, 92 BPM, muted piano and soft synth pulse, tense, no vocals, 60 seconds"*. Generate 4 cues, crossfade at scene cuts.
- **Mix:** music at −18 to −22 dB under the voice, side-chain duck 6 dB while the voice speaks. HyperFrames: add `<audio id="music" class="clip" data-volume="0.18">`. See the `media-use` skill's mixing guidance.

### 1.3 Sound design (cheap, huge perceived quality)

| Moment | SFX |
|---|---|
| Scene wipe | soft whoosh (−24 dB) |
| `count` numbers | short tick-roll ending on a "ding" |
| `pop` / stamp "+ AI" | thud / stamp hit |
| Bars growing | rising swell |
| Strike-through (old pricing) | marker scratch |
| Plane flights | jet pass-by (Rule 2), distant engine and wind (Rule 4) |
| Rule banners | a consistent "rule chime" (brand sonic logo, 4 uses) |

Generate the set once with a fal text-to-audio / SFX model (or a video-to-audio model on the rendered MP4). Keep them in `assets/sfx/`, and place them from the same cue table in `scripts/scenes.py`: each anim can emit an `<audio>` at its `at` time.

---

## 2. Visuals with fal.ai

### 2.1 Where real imagery would lift each scene

| Scene | Now | Upgrade (fal) |
|---|---|---|
| 01 $100 split | flat bill | **Photoreal $100 bill** (image) torn in two, animated with an image-to-video model; keep the HTML numbers on top |
| 02 Old deal | line chart + emoji | keep (it works). Add a faint background photo of a 1950s factory → modern empty office (two images, crossfade) |
| 05 Cheapest option | step line | a price tag being re-stickered cheaper (short image-to-video clip) |
| 06 Rule 1 · CoolIT | pie | **liquid-cooled server rack** macro shot (image → 4 s video), pie overlaid |
| 09 Rule 2 · pilot | route lines | **cockpit POV over clouds** (video model), route lines drawn over it, dark-scene look retained |
| 11 Talent well | drawn well | a stone well with water draining (image-to-video), or keep the vector |
| 13 / 14 B-roll | placeholders | **real screen recordings** (don't generate fake UIs or fake posts of real people) |
| 15 Rule 4 · unknown | star field | **deep-space flythrough** (video model), plane silhouette crossing; huge emotional lift for the "courage" line |
| 16 CTA | text card | your face, or the Delivery Pilot brand art + Skool screenshot |

### 2.2 Models to try on fal.ai

- **Images:** Nano Banana (fast, cheap, good text) for cards and thumbnails; FLUX (pro / ultra) for photoreal stills. Your repo already has the `image-generation` skill (`generate_image.py --model nano-banana-2`).
- **Image → video (4–8 s clips):** Kling, Veo, MiniMax/Hailuo, Wan. Animate a still you approved, rather than prompting video from scratch: much more control over the look.
- **Upscale / clean-up:** an upscaler such as ESRGAN or Clarity to get clean 1080p from 720p video outputs.
- **Background removal:** for cut-outs (bill halves, the plane) to composite over the paper grid.

### 2.3 Style rules so AI imagery doesn't break the look

- Grade every clip toward the palette: paper `#F3F0E8`, ink `#0E1626`, orange `#E5470E`, teal `#0BB5A4`. Use `npx hyperframes media-treatment`, not CSS filters.
- Footage sits **behind** the HTML layer at 35–60% opacity on dark scenes, or inside a card frame on light scenes. **The numbers stay HTML**: never bake figures into generated images.
- No generated text in images (models garble it), no fake logos, no fake screenshots of real products, no real people's likeness.
- Prompt template: *"cinematic documentary still, [subject], muted teal and burnt-orange palette, soft directional light, shallow depth of field, clean negative space on the left for text, 16:9, no text, no logos"*.

### 2.4 Wiring fal into this repo

1. `export FAL_KEY=...` (from [fal.ai/dashboard/keys](https://fal.ai/dashboard/keys)). Keep it out of git; it's **not set** in the current shell.
2. Add `scripts/media.json`: one entry per scene `{id, prompt, model, kind: image|video, seconds}`.
3. Add `scripts/make_media.py`: calls fal for each entry (images through the existing `generate_image.py`; video through fal's queue API), saves to `assets/media/sNN.(png|mp4)`, and records the model, prompt and seed in `assets/media/manifest.json` for reproducibility.
4. In `scenes.py`, add an optional `bg` per scene: `<video class="clip bg" src="assets/media/s09.mp4" muted>` behind the content.
5. Check → snapshot → render → commit, push, deploy as usual.

---

## 3. Story and retention

- **Cold open (first 3 s):** start on the $100 bill already tearing, voice mid-sentence. No title card.
- **Pattern interrupts every 45–60 s:** v2 has one (scene 07). Add one in Rule 3 (a quick "Wait, it gets weirder" before Lovable) and a 1-second silence beat before Rule 4.
- **Open loops:** tease Rule 4 in scene 02 ("the last rule is the one nobody talks about").
- **Personal stake:** one 10-second story from you (an onboarding / delivery-pilot moment) inside Rule 2. This is the thing AI-generated channels can't copy.
- **Chapters:** YouTube chapters = the scene labels in `scenes.json`; auto-generate the description block.
- **End screen:** final 20 s, with the Delivery Pilot Skool card plus a linked follow-up video ("Build your first AI workflow").

## 4. Packaging

- **Thumbnail:** torn $100 bill, left half orange "$53", right half dark "OWNERS", one word **"RULES"** in teal. Make 3 variants with fal (Nano Banana) and A/B test.
- **Titles:** "The 4 New Rules of the AI Economy" · "AI Broke the Old Deal. Here Are the New Rules." · "$65 → $53: Why Working Hard Stopped Paying (and What Does)".
- **Description:** chapters, Skool link, Eventbrite link, sources list from `SPEC.md §5`.
- Copy the junior-dev-pilots `thumbnails.html` kit pattern.

## 5. Captions, Shorts and accessibility

- **Burned-in captions** with word highlight, generated from the new VO transcript (HyperFrames captions). They lift retention on mobile and with sound off.
- **Shorts:** one 45 s portrait clip per rule (1080×1920), each with hook → number → rule → "full video" CTA.
- Upload an `.srt` to YouTube (the same transcript).

## 6. Trust and rights

- **Sources:** VERIFY lines were removed from screen at your request. Put the sources list in the description instead, and run the `SPEC.md §5` check before publishing. A wrong number in a numbers video costs more than any visual gains.
- **Source credit:** the on-screen credit to the original Turkish video was removed at your request. Get the creator's permission or credit them in the description, since the structure and examples come from their video.
- **Disclosures:** mark AI-generated imagery and voice per YouTube's "altered or synthetic content" setting.

## 7. Proposed v3 plan (one iteration)

1. Voice: clone or record → `assets/vo-NN.wav` (re-times automatically).
2. Word timings: transcribe the VO → cue reveals on words.
3. Music bed (4 cues) + SFX set → audio tracks.
4. fal media for scenes 01, 06, 09 and 15 (4 hero clips) + real recordings for 13 and 14.
5. Captions + thumbnail kit.
6. Render `draft-v3.mp4` (`-q delivery`) → review page → your notes → v4 = publish.
