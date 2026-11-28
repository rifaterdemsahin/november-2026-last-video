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
