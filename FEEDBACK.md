# 📝 Feedback Log

Each round: write notes here → update `scripts/vo.json` and/or `scripts/build_composition.py` → `python3 scripts/make_vo.py && python3 scripts/build_composition.py` → check → render → commit, push, `fly deploy`.

## Round 0: notes carried over from junior-dev-pilots (applied in v1)

- [x] Same look system (paper + dark cockpit, orange = decline, teal = upswing) for channel consistency
- [x] Honesty beat kept (Block cost-cutting caveat)
- [x] Every number shows a `VERIFY` source line until checked
- [x] Source credited on screen (final scene)
- [x] Reading text ≥ 28 px, no overflow (HyperFrames check passes)

## Draft v1: known gaps (2026-11-28)

- [ ] **Voice:** Kokoro `bm_george` (local, free) is a placeholder. Swap for HeyGen Voice Turbo or a voice clone for the final (`npx hyperframes auth login`)
- [ ] **Music:** none yet. Add an underscore bed under the voice (−18 dB)
- [ ] **Timing:** reveals are cued as a fraction of each voice line. Transcribe the VO for word timings so each number lands on its word
- [ ] **Structure:** a single-file composition like the reference; split into `compositions/sNN.html` sub-compositions for Studio editing
- [ ] **Facts:** go through SPEC.md §5 and replace `VERIFY` lines with real citations
- [ ] **Rights:** the source is a third-party Turkish video. Confirm permission or frame it as commentary before publishing
- [ ] **Thumbnail / title / description kit** (like junior-dev-pilots `thumbnails.html`)

## Draft v1: your notes

Use **https://november-2026-last-video.fly.dev/review.html**: press **N** at any moment, type the note, **⌘/Ctrl+Enter**, then **📋 Copy for Claude** and paste in chat. Claude logs the pasted notes here.

<!-- Add notes here, e.g. "s05: too fast", "s12: drop HubSpot line" -->


## Round 1: your notes on draft-v1 (2026-11-28) → addressed in draft-v2

| # | Time | Note | v2 change |
|---|---|---|---|
| 1 | 00:05.6 S01 | Animated rich/poor on the lines, with emoji | 🤑 rides the green "rich" line, 😟 rides the red line (scene 02) |
| 2 | 00:40.1 S03 | Show the dollar figures with the animation | Hook is now an animated $100 bill: $65/$35 → $53/$47 |
| 3–5, 7 | various | Remove all "verify" lower thirds | All on-screen source/VERIFY lines removed (sources stay in SPEC.md §5) |
| 6 | 02:48.0 S09 | Skool promotion at the end; students free at Eventbrite meetups + Skool | CTA card in scene 16 |
| 8 | 05:13.7 S15 | Pilot → delivery pilot; the director matters more; drop watches/Super Bowl; being a pilot takes courage | Scene 15 rewritten as Rule 4 |
| 9 | 05:23.3 S16 | More unknown than known; pilots with meaning who genuinely need the resources | Scene 15 narration + star-field visual |
| 10 | 05:25.1 S16 | Remove "translated from Turkish" | Credit line removed |
| 11 | 05:30.6 S16 | Rule 2 → "learn to pilot the AI" | "Learn to pilot the machine" (also signposted at scene 09) |
| 12 | 05:33.7 S16 | Rule 4 → focus on the meaningful | "Chase meaningful things" |
| 13 | 05:41.4 S16 | Invite to the Delivery Pilot Skool community | CTA card + narration |

### Rewrite brief (retention editor), applied in draft-v2

- [x] Tighter hook: the $65 → $53 split lands within ~12 s; "four new rules" promised in scene 02
- [x] Each rule signposted when its section starts (RULE n banner + a persistent 1-2-3-4 tracker)
- [x] Pattern interrupt between CoolIT and the productivity numbers (scene 07, "Too many numbers?")
- [x] Open loop at the end of scene 08 → Rule 2
- [x] Piloting/steering language (the workhorse became "pilot the machine")
- [x] Dynamic visuals: animated $100 bill, emoji riders, plane on motion paths, pricing side by side, B-roll slots for Lovable/Base44
- [x] Closing CTA: "Which rule is yours this year?" + Delivery Pilot Skool invite
- [ ] Real screen recordings for the B-roll slots (scenes 13, 14), to capture

## Draft v2: your notes

Use **https://november-2026-last-video.fly.dev/review.html** (now on v2): press **N**, note, **⌘+Enter**, then **📋 Copy for Claude**.


## Round 2 (2026-11-28): "implement the improvements" → draft-v3

Implemented with fal.ai: ElevenLabs voice (George) with word timings, 4-act ducked music bed, 8 auto-placed SFX, 3 Kling hero clips, 3 thumbnails, title/description kit, SRT captions. Remaining gaps → [TODO.md](TODO.md).

## Draft v3: your notes

Use **https://november-2026-last-video.fly.dev/review.html** (now on v3).


## Round 3 (2026-11-28) → draft-v4

| Request | Change |
|---|---|
| Screen recording for the Lovable scene (3:53) | Blocked by Cloudflare bot verification → handed to you (docs/SCREEN_RECORDING.md, Option B). Placeholder kept |
| Same technique for the Base44 scene (4:11) | Recorded automatically: base44.com, prompt typed (not submitted), scroll to apps built with Base44; promo bar hidden |
| Last scene: focus on the CTA, centre the Skool part | New s17: centred "Delivery Pilot on Skool" end card; s16 is now a centred recap + "tell me in the comments" |
| Update the master spec | Screen-recording rules (§10b), media modes, CTA end card, recap/CTA split |


## Round 4 (2026-11-28) → draft-v5

| Request | Change |
|---|---|
| After the hook, a friendly section introducing who I am: Rifat Erdem Sahin, at IBM, UK-based, helping people build and fix AI systems to adapt to the new economy | New scene **s02i** (after s02): white intro card, RES monogram (drop `assets/me.jpg` to use a photo), "Hi, I'm Rifat 👋" with a waving hand, chips for UK · IBM · build & fix AI systems, mission line, "views are my own". Voiced with George (1 paid call); music act A regenerated for the longer act (1 paid call) |


## Round 5 (2026-11-28) → draft-v6

| Request | Change |
|---|---|
| Retry Lovable with the Cloudflare browser token (Key Vault) | Works: Cloudflare Browser Rendering gets the real lovable.dev. 10 typing frames + full-page shot → eased 30 fps scroll to "Millions count on Lovable" (`scripts/record_broll_cf.py`) |
| Image-search + zoom fallback; document strategies | `scripts/kenburns.py` + MASTER_SPEC §10b B-roll ladder (5 rungs, licence rules) |
| Keys in Key Vault, documented without exposing | MASTER_SPEC §1.4 (vault name, secret names, fetch command) |
| Upload to YouTube (rifaterdemsahin channel) | `scripts/publish_youtube.py` (private, channel guard) + `youtube_auth.py` (token in Key Vault); MASTER_SPEC §9b |


## Round 6 (2026-11-28) → draft-v7

| Request | Change |
|---|---|
| Use my picture at 0:40 | `assets/me.jpg` (headshot from Downloads, cropped square) replaces the RES monogram in a ringed badge |
| Not working at IBM; worked for IBM, Microsoft, Goldman Sachs, Accenture, Capgemini, "animate there is more" | Intro re-voiced; employer pills pop on each spoken name, then "+ more…" with pulsing dots; "views are my own" removed |
| Skool community link | `skool.com/delivery-pilot-8938` on the CTA card and as the first link in the YouTube description |
| Delete the old upload; spec rule | Guarded `publish_youtube.py delete` (ours + private + same channel + within 24 h); MASTER_SPEC §9b deletion rule |
