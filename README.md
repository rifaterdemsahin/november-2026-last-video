# 💸 november-2026-last-video

> I am getting the video from the google ai > youtube
> the spec : from https://github.com/rifaterdemsahin/junior-dev-pilots

# 🎬 The New Rules of the AI Economy (Draft v7)

An English explainer adapted from a Turkish-language video ([source](https://www.youtube.com/watch?v=RxfM8iWtZro)), built with the same pipeline as [junior-dev-pilots](https://github.com/rifaterdemsahin/junior-dev-pilots).

🚀 **Live player (Fly.io):** [november-2026-last-video.fly.dev](https://november-2026-last-video.fly.dev/)
📺 **YouTube (✅ PUBLISHED, public):** watch [youtu.be/mJn4_SS80xc](https://youtu.be/mJn4_SS80xc) · Studio [studio.youtube.com/video/mJn4_SS80xc](https://studio.youtube.com/video/mJn4_SS80xc/edit) · ⚠️ metadata A/B testing is done by hand in Studio ([docs/AB_TEST.md](docs/AB_TEST.md)) · upload guide: [docs/YOUTUBE_UPLOAD.md](docs/YOUTUBE_UPLOAD.md) · 🔗 [references.md](references.md) · 💼 [LINKEDIN_POST.md](LINKEDIN_POST.md)
📝 **Give timecoded feedback:** [/review.html](https://november-2026-last-video.fly.dev/review.html)
🎬 **Draft MP4:** [/renders/draft-v7.mp4](https://november-2026-last-video.fly.dev/renders/draft-v7.mp4)
⏱️ **Length:** ~5:08 · 16 scenes · 1920×1080 · HyperFrames (HTML + GSAP)

## 🧭 Core thesis

> Your labour alone is no longer enough. **Own a piece of the work. Learn to pilot the machine. Sell outcomes, not hours. Chase meaningful things.**

## 📂 Files

| Path | What |
|---|---|
| `MASTER_SPEC.md` | 🧭 Reusable recipe for this video style: pipeline, design system, components, script rules, QA, deploy, review loop |
| `SPEC.md` | 📐 Pipeline, look, structure, translation rules, sources to verify |
| `TODO.md` | ✅ What's still missing before publishing (who does what) |
| `thumbnails.html` | 🖼️ 3 thumbnails, title options, copy-paste description with chapters |
| `IMPROVEMENTS.md` | 🚀 Ranked upgrade plan: real voice, music & SFX, fal.ai imagery, packaging, Shorts |
| `FINAL_SCRIPT.md` | 🎙️ Final English script: read-through + scene-by-scene narration, on-screen text, timecodes (`scripts/make_final_script.py`) |
| `FEEDBACK.md` | 📝 Feedback rounds and known gaps |
| `transcripts/` | 🇹🇷 Whisper Turkish transcript (`.txt .srt .vtt .json .tsv`); the mp3 is not committed |
| `scripts/vo.json` | ✍️ Source of truth for the English voice lines |
| `scripts/make_vo.py` | 🎙️ Kokoro TTS → `assets/vo-NN.wav` + durations |
| `scripts/build_composition.py` | 🎞️ Builds `index.html`, `scenes.json`, `player.html` |
| `index.html` | 🎞️ HyperFrames root composition (generated) |
| `performance.html` | ⏱️ Pipeline timings (render time, × realtime) from `perf/perf.json` (`scripts/benchmark.py`) |
| `review.html` | 📝 Timecoded feedback UI on the MP4 (notes in localStorage → 📋 Copy for Claude) |
| `player.html` | ▶️ Web player with synced audio (generated from `player.template.html`) |
| `renders/` | 🎬 MP4 renders |
| `Dockerfile` / `nginx.conf` / `fly.toml` | ☁️ Fly.io deploy |

## ⚡ Rebuild

```bash
python3 scripts/make_vo.py            # needs ~/.venvs/kokoro (kokoro-onnx, soundfile)
python3 scripts/build_composition.py
npm run check
npx hyperframes render -q draft -o renders/draft-v7.mp4
fly deploy
```
