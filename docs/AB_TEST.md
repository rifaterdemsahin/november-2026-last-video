# 🧪 A/B test kit: thumbnails and titles

Part of the master spec ([MASTER_SPEC.md §9b](../MASTER_SPEC.md), [docs/YOUTUBE_UPLOAD.md](YOUTUBE_UPLOAD.md)).
Video: **The 4 New Rules of the AI Economy**: ✅ **PUBLISHED (public)**
- Watch: https://youtu.be/mJn4_SS80xc
- Studio: https://studio.youtube.com/video/mJn4_SS80xc/edit

> ⚠️ **Metadata A/B testing is a manual step for the creator (Rifat), done in YouTube Studio.** The YouTube Data API cannot start or read Test & Compare (thumbnail or title tests), so the pipeline only prepares the variants below. Starting the test, watching results and applying the winner are done by hand in Studio.

## What's already done via the API

| Item | State |
|---|---|
| Title | **The 4 New Rules of the AI Economy** |
| Description | 1,745 characters: hook in the first two lines, the 4 rules, case studies, creator intro (UK; worked for IBM, Microsoft, Goldman Sachs, Accenture, Capgemini and more), **Skool link** (skool.com/delivery-pilot-8938) + deliverypilot.net, comment question, **chapters**, sources line, AI disclosure, 3 hashtags |
| Tags | 15 (AI economy, future of work, AI and jobs, AI careers, new rules of work, labour share, employee ownership, AI agents, outcome-based pricing, build in public, Lovable, Base44, Delivery Pilot, Rifat Erdem Sahin, UK tech) |
| Category / language | Education (27) · English |
| Thumbnail | **A** set as the default |
| Captions | English (`captions/en.srt`) serving |
| Embedding | on (so the fly.io site can embed it) |
| Visibility | **public** (published by the creator, 2026-11-28) |

Re-push any metadata change: edit `scripts/make_youtube_meta.py` → `python3 scripts/make_youtube_meta.py` → `python3 -I scripts/publish_youtube.py update mJn4_SS80xc --go` (add `--thumb renders/ab/thumb-B.jpg` to swap the default thumbnail).

## Thumbnails ready for Test & Compare

All 1280×720 JPG, under 2 MB, in `renders/ab/` (also at `https://november-2026-last-video.fly.dev/renders/ab/thumb-*.jpg`):

| | File | Angle | Hypothesis |
|---|---|---|---|
| **A** | `renders/ab/thumb-A.jpg` | **$65 → $53** over a torn $100 bill + "4 NEW RULES" | Number-led curiosity; strongest for a data audience |
| **B** | `renders/ab/thumb-B.jpg` | Cockpit: **"Learn to pilot the AI"** / "or get left behind" | Identity and fear of missing out; fits the Delivery Pilot brand |
| **C** | `renders/ab/thumb-C.jpg` | Paper plane into space: **"The 4 new rules of the AI economy"** | Emotional, mirrors the title; the softest click |

## Run the test (YouTube Studio: the API can't start tests)

1. Studio → **Content** → the video → **Details**.
2. **Thumbnail → Test & Compare** → upload `thumb-A.jpg`, `thumb-B.jpg`, `thumb-C.jpg` → **Done**.
   - Test & Compare needs a channel with advanced features and works best on **public** videos, so start it when you publish.
3. **Altered or synthetic content → Yes** (AI voice and imagery). The API request may not stick; set it here.
4. Save. YouTube splits impressions and picks the winner by **watch-time share** (usually days to two weeks).
5. Log the winner in `FEEDBACK.md`; reuse the winning angle in the next video's thumbnail brief.

## Title options

If your Studio offers title testing in Test & Compare, test 1 vs 2 vs 3. Otherwise keep 1 and swap only if click-through is below ~4% after 7 days.

1. ⭐ **The 4 New Rules of the AI Economy** (current)
2. AI Broke the Old Deal. Here Are the 4 New Rules.
3. $65 → $53: Why Hard Work Stopped Paying (and What Does Now)

Pairing that keeps title and thumbnail from repeating each other: title 1 + thumbnail A (number), or title 3 + thumbnail C (the rules).

## Go-live checklist (remaining items are manual, in Studio)

- [ ] Sources added to the description (replace the "being verified" line)
- [ ] Eventbrite link added (Skool link ✅ already in)
- [ ] "Altered or synthetic content" set to **Yes**
- [ ] Test & Compare started with A / B / C
- [ ] End screen: subscribe + Delivery Pilot link; cards at the Base44 (≈4:30) and CTA (≈5:15) moments
- [x] Visibility → Public ✅ published 2026-11-28
