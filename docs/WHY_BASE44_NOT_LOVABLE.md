# Why Base44 recorded automatically and Lovable didn't (and what I need from you)

**Short answer:** both sites were recorded the same way, by a script driving your own Chrome. **Base44 let the automated browser in. Lovable put a Cloudflare "Verify you are human" check in front of its homepage.** I stop at bot checks by rule: I never click, solve or work around them. So the Lovable shot (scene 13, about 3:53) needs a human: you.

---

## 1. What happened, side by side

| | **Base44** (scene 14, about 4:11) ✅ | **Lovable** (scene 13, about 3:53) ⛔ |
|---|---|---|
| URL | `https://base44.com/` | `https://lovable.dev/` |
| Tool | `scripts/record_broll.py` (Playwright + your installed Chrome, headless, 1920×1080) | same script, same settings |
| What the page returned | the real homepage: hero, prompt box, gallery of apps | page title **"Just a moment..."**, body **"Performing security verification… verifies you are not a bot"**, a **Cloudflare "Verify you are human"** checkbox (Ray ID `a61a32c4493ded0c`) |
| Cookie banner | declined (necessary only) | never got that far |
| Result | 21 s clip: prompt typed (not submitted), scroll through apps built with Base44 → `assets/media/s14.mp4` | script stopped; scene 13 keeps its `B-ROLL · Lovable screen recording` placeholder |

**What the script saw on Lovable:**

![Lovable bot check](img/lovable-bot-check.png)

**What it recorded on Base44:**

![Base44 recording frame](img/base44-recording-frame.jpg)

## 2. Why the two sites behave differently

Every site decides for itself how hard to screen visitors.

- **Lovable** runs **Cloudflare bot management** with a managed challenge on its homepage. Automated, headless browsers show tell-tale signals: a "headless" mode, automation flags, no real mouse or keyboard history, a fresh profile with no cookies. Cloudflare scores those and serves the "Verify you are human" interstitial instead of the page. A normal person in a normal Chrome usually passes invisibly or with one tick.
- **Base44** doesn't challenge visitors on its homepage, so the automated browser got the same page you would.

Nothing was wrong with the script. The first Lovable attempt failed with "only 1 frame" only because my bot-check detector didn't yet recognise this exact wording. It now does, and it stops cleanly with a message.

## 3. Why I don't get past it

A bot check is the site owner saying "no automated visitors here". Clicking the checkbox, solving a CAPTCHA, faking a human fingerprint or using stealth plugins to avoid the check would override that decision. That's a hard rule for me, whoever asks and whatever the purpose. When a site does this, the only right move is for a **human** (you) to visit it normally.

The same rule shaped the rest of the recording method (see `docs/SCREEN_RECORDING.md`):
- **Public pages only:** no sign-up, no login, no credentials.
- **Prompts are typed but never submitted.**
- **Cookie banners get the privacy-preserving choice.**

## 4. What I need from you (pick one)

### ✅ Option 1 (recommended, ~2 minutes): record it yourself with macOS

1. Open **https://lovable.dev** in your normal Chrome. Use a big window, light mode, other tabs closed, notifications off (Focus mode).
2. Press **⌘⇧5** → **Record Selected Portion** → drag over the web page area (not the tabs) → **Record**.
3. Do this slowly, about 15 seconds:
   - pause 1 s on the hero;
   - click the prompt box and type: *Build a disposable-camera app for weddings: guests snap photos, the couple sees them the next morning*. Don't submit, unless you want to show your own project being built (Option 2);
   - pause, then scroll slowly down to the **community / projects** gallery and hold 2 s.
4. Stop recording (menu-bar ⏹). The `.mov` is saved on your Desktop.
5. **Send me the file path.** I'll convert it to 1920×1080 / 30 fps, drop it into scene 13, re-render and deploy.

### Option 2 (best footage): your own Lovable project being built

The same as Option 1, but logged in to **your** account and with the prompt submitted, so viewers see Lovable actually building the app. This is stronger footage for "building is nearly free now". Only you can do it: I don't log in or create accounts on your behalf.

### Option 3: a published Lovable app URL

If you (or a friend) have an app published on `*.lovable.app`, send me the URL. Published apps are normal public websites, and if they're not behind a bot check I can record them with the same script. This shows *a product made with Lovable* rather than Lovable's homepage, so the narration still fits.

### Option 4: official assets

Lovable may provide a press or media kit (logo, product screenshots, demo video). If you get permission or find assets licensed for this use, send them and I'll animate them in the frame.

### Option 5: keep the placeholder for now

Everything else in the video is finished around it; the slot stays labelled until footage arrives.

---

**What happens when you send footage:**
1. I convert it: `ffmpeg … scale=1920:1080:force_original_aspect_ratio=decrease,pad=…,fps=30` → `assets/media/s13.mp4`.
2. I wire it into scene 13 as `media={"kind": "frame", "fit": "contain", "rect": [96, 380, 900, 506]}`, rebuild and check.
3. I render `draft-v6`, then commit, push and deploy (about 6 minutes in total).
