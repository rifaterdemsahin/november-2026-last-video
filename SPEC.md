# 📐 SPEC: The New Rules of the AI Economy (Draft v1)

> Style, pipeline and rules: see [MASTER_SPEC.md](MASTER_SPEC.md). This file holds only what is specific to this video.

This spec follows the same pipeline as [junior-dev-pilots](https://github.com/rifaterdemsahin/junior-dev-pilots): a plan → an English script → a HyperFrames composition (`index.html`) → a web player (`player.html`) on Fly.io → an MP4 render.

## 1. Pipeline

| Step | Input → Output | Tool / file |
|---|---|---|
| 1. Download | YouTube URL → `transcripts/RxfM8iWtZro.mp3` (not committed) | `yt-dlp -x --audio-format mp3` |
| 2. Transcribe | Turkish audio → `transcripts/RxfM8iWtZro.{txt,srt,vtt,json,tsv}` | `whisper --language tr --model small` |
| 3. Translate + adapt | Turkish transcript → `scripts/vo.json` (16 scene lines, English) → `SCRIPT.en.md` | Claude, using the rules in §4 |
| 4. Voiceover | `scripts/vo.json` → `assets/vo-NN.wav` + `assets/vo.durations.json` | `scripts/make_vo.py` (Kokoro `bm_george`, local, free) |
| 5. Compose | VO durations + scene markup → `index.html`, `scenes.json`, `player.html` | `scripts/build_composition.py` + `scripts/composition.css` |
| 6. Check | `npx hyperframes check`, `snapshot` | HyperFrames CLI 0.9.104 |
| 7. Render | `index.html` → `renders/draft-v1.mp4` | `npx hyperframes render -q draft` |
| 8. Ship | commit → push → `fly deploy` | `Dockerfile`, `nginx.conf`, `fly.toml` |
| 9. Feedback | review notes → `FEEDBACK.md` → edit `vo.json` / generator → back to step 4 | |

## 2. The film

```text
GOAL:    An English-speaking viewer leaves knowing the four new rules: own a piece, steer the AI,
         charge for outcomes, give what machines can't.
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps
TIME:    ~341.6 s (5:42) x 30 = ~10,250 frames. Voice-led; no music in v1.
LOOK:    Same system as junior-dev-pilots (channel consistency):
         paper #F3F0E8 with a 96 px grid at 5.5% ink; dark scenes #0A1020 with a teal grid at 9%.
         Ink #0E1626. Orange #E5470E = the decline / the loser. Teal #08897C (#0BB5A4 on dark) = the upswing / the winner.
         Display: Outfit 800, 84 px, -2% tracking. Numbers: Archivo Black 90–300 px. Labels: JetBrains Mono 600, ≥28 px.
         Body: Inter 500, 32–36 px. Cards: white, 28 px radius, 0 24 60 rgba(14,22,38,.09) shadow.
OBJECTS: $100 split into bars; forecast bars; a pie with one slice (equity); a step line (bargaining power);
         a straight road vs a wild path (the workhorse); a draining well (the junior pipeline);
         a receipt (pay per outcome); a ticket price (experience economy).
MOTION:  enter = power3.out 0.8 s (rise 50 px / slide 80 px); pop = back.out(2) 0.6 s; draw = power2.inOut 2.5–4 s;
         every scene: 0.7 s left-to-right wipe in, a 3% slow push for its whole length.
         Reveals are cued as a fraction of each scene's voice line (draft); v2 should use word timings.
SHOTS:   16 scenes, one per voice line, see SCRIPT.en.md / scenes.json for times.
BANNED:  emoji on screen, neon/glow, purple gradients, everything appearing at once,
         profanity, unverified numbers without a "VERIFY" source line.
QA:      every scene's end frame readable at 28 px+; no overflow; every number has a source line or is in the voice only.
```

## 3. Structure (scene → idea)

| # | Scene | Idea from the Turkish source |
|---|---|---|
| 01 | The middle is disappearing | rich & poor used to grow together; now AI joins the party |
| 02 | Stop playing the old game | new game, new rules |
| 03 | $65 → $53 | US labour share of every $100, lowest on record |
| 04 | 2050 forecasts | economists 50%, fast AI 45%, AI experts 40% |
| 05 | Block | −40% staff, +24% gross profit (with the cost-cutting caveat) |
| 06 | Cheapest option | your pay is set by the cheapest substitute |
| 07 | CoolIT | employees owned a slice: ~$240k each |
| 08 | AI dividend | productivity +10.6%, profits +38%, median real pay +2%; 88% vs 0.6% ownership |
| 09 | Workhorse | AI is strong but doesn't know the road |
| 10 | Seniors up, juniors down | Indeed +19% / −4%, Harvard ≈ −9% juniors, −19 pts when trusting AI wrongly |
| 11 | The well | who trains the next senior? IBM 3×, Shopify 100 → 1,000 |
| 12 | Outcomes | Salesforce $2 / $0, Intercom Fin $0.99, HubSpot $0.50, G2: 9% |
| 13 | Customer is expensive | Lovable 1.2M projects/week, apps 2×, downloads +2% |
| 14 | Base44 | 1 founder, $0 raised, 250k users, $80M from Wix, 8 people |
| 15 | Experience economy | Super Bowl $12 → $4,500, luxury goods −2%, experiences growing |
| 16 | The four rules | close + source credit |

## 4. Translation & adaptation rules

1. **Condense, don't transcribe.** Keep every argument and its strongest number; cut repetition. Target ~150 words per minute of English voice.
2. **Clean language.** The source swears often; the English version doesn't.
3. **Localise for an English audience.** Drop Turkey-only comparisons (Papara, Turkish labour share). Keep vivid images that travel (the Bosphorus, the penguins).
4. **Fix ASR errors** before translating. Known fixes: "EI/EY/E-Yay" → AI · "Golden Sachs" → Goldman Sachs · "Charged Cpt" → ChatGPT · "Indi" → Indeed · "Hulu IT / Cool IT" → CoolIT Systems · "Pete Straubos" → Pete Stavros (KKR) · "Marshmallow'a base 44" → Maor Shlomo, Base44 · "VIX" → Wix · "Antropik" → Anthropic.
5. **Honesty beats stay in.** Keep the source's own caveats (Block "may just be cost-cutting").
6. **Credit the source** on screen in the final scene and in the description.
7. **Verify before air.** Every figure carries a `VERIFY` source line on screen until checked against the original report (see §5).

## 5. Sources to verify before publishing

- US labour share 1947 ≈ 65% → ≈ 53% today (BLS / FRED)
- 2050 labour-share forecast survey (economists, AI experts, forecasters); Goldman Sachs note
- Block (Cash App) February layoffs and gross profit (+24%)
- "Largest US companies": profits +12%, headcount −1% (≈300k fewer) two years running *(left out of v1: source unclear in the transcript)*
- CoolIT Systems: KKR employee-ownership plan; Ecolab $4.75B acquisition; ~$240k average payout
- US productivity +10.6%, corporate profits +38%, median real wage +2% since late 2022
- Federal Reserve DFA: top 10% hold ~88% of equities, bottom 50% ~0.6%
- Indeed Hiring Lab: senior postings +19%, entry-level −4%
- Harvard (~280k firms): junior headcount ≈ −9% after GenAI adoption
- BCG/Harvard "jagged frontier": −19 points on tasks outside AI's frontier
- Meta / Reuters: code +220%, features +36% *(left out of v1: garbled in the transcript)*
- IBM tripling US graduate hiring; Shopify interns 100 → 1,000
- Anthropic learning study: 50% vs 67% quiz score *(left out of v1)*
- Salesforce Agentforce $2/resolution; Intercom Fin $0.99; HubSpot $0.50; Zendesk outcome pricing; G2 survey (9% / 57% / 19%)
- Intercom → Salesforce $3.6B acquisition claim *(left out of v1: verify first)*
- Lovable 1.2M projects/week; App Store launches 2× vs downloads +2%; MIT "95%" study
- Base44 → Wix, $80M upfront + earn-out to 2029
- Bain luxury study (−2% goods, experiences growing); Super Bowl ticket prices
