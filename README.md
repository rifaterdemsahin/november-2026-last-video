# 💸 november-2026-last-video

> I am getting the video from the google ai > youtube
> the spec : from https://github.com/rifaterdemsahin/junior-dev-pilots

# 🎬 The New Rules of the AI Economy (Draft v1)

An English explainer adapted from a Turkish-language video ([source](https://www.youtube.com/watch?v=RxfM8iWtZro)), built with the same pipeline as [junior-dev-pilots](https://github.com/rifaterdemsahin/junior-dev-pilots).

🚀 **Live player (Fly.io):** [november-2026-last-video.fly.dev](https://november-2026-last-video.fly.dev/)
📝 **Give timecoded feedback:** [/review.html](https://november-2026-last-video.fly.dev/review.html)
🎬 **Draft MP4:** [/renders/draft-v1.mp4](https://november-2026-last-video.fly.dev/renders/draft-v1.mp4)
⏱️ **Length:** ~5:42 · 16 scenes · 1920×1080 · HyperFrames (HTML + GSAP)

## 🧭 Core thesis

> Your labour alone is no longer enough. **Own a piece. Steer the AI. Charge for outcomes. Give what machines can't.**

## 📂 Files

| Path | What |
|---|---|
| `MASTER_SPEC.md` | 🧭 Reusable recipe for this video style: pipeline, design system, components, script rules, QA, deploy, review loop |
| `SPEC.md` | 📐 Pipeline, look, structure, translation rules, sources to verify |
| `FINAL_SCRIPT.md` | 🎙️ Final English script: read-through + scene-by-scene narration, on-screen text, timecodes (`scripts/make_final_script.py`) |
| `SCRIPT.en.md` | 🇬🇧 English script per scene (generated from `scripts/vo.json`) |
| `FEEDBACK.md` | 📝 Feedback rounds and known gaps |
| `transcripts/` | 🇹🇷 Whisper Turkish transcript (`.txt .srt .vtt .json .tsv`); the mp3 is not committed |
| `scripts/vo.json` | ✍️ Source of truth for the English voice lines |
| `scripts/make_vo.py` | 🎙️ Kokoro TTS → `assets/vo-NN.wav` + durations |
| `scripts/build_composition.py` | 🎞️ Builds `index.html`, `scenes.json`, `player.html` |
| `index.html` | 🎞️ HyperFrames root composition (generated) |
| `review.html` | 📝 Timecoded feedback UI on the MP4 (notes in localStorage → 📋 Copy for Claude) |
| `player.html` | ▶️ Web player with synced audio (generated from `player.template.html`) |
| `renders/` | 🎬 MP4 renders |
| `Dockerfile` / `nginx.conf` / `fly.toml` | ☁️ Fly.io deploy |

## ⚡ Rebuild

```bash
python3 scripts/make_vo.py            # needs ~/.venvs/kokoro (kokoro-onnx, soundfile)
python3 scripts/build_composition.py
npm run check
npx hyperframes render -q draft -o renders/draft-v1.mp4
fly deploy
```
