"""Build index.html (HyperFrames root composition) from scripts/vo.json + assets/vo.durations.json.

Each scene's reveals are cued as a fraction of its voiceover length (draft v1: no word-level timing yet).
Re-run after regenerating the voiceover:  python3 scripts/make_vo.py && python3 scripts/build_composition.py
"""
import json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
vo = {s["id"]: s for s in json.load(open(root / "scripts/vo.json"))}
dur = json.load(open(root / "assets/vo.durations.json"))

VO_LEAD = 0.4      # voice starts this long after the scene's cut
GAP = 1.0          # breath between voice lines
OVERLAP = 0.7      # wipe transition overlap
END_HOLD = 3.0

# ---------------------------------------------------------------- scenes
# anims: (selector inside scene, kind, fraction of VO, extra)
#   kinds: rise | riseX | pop | fade | draw | grow | growX | count(extra=[to, prefix, suffix, decimals])
S = []

S.append(dict(id="s01", dark=False, kick="THE NEW ECONOMY", html="""
<div class="h">The middle is <em>disappearing</em>.</div>
<svg width="1728" height="520" viewBox="0 0 1728 520" style="position:absolute;left:96px;top:420px">
<line x1="0" y1="500" x2="1728" y2="500" stroke="#0E1626" stroke-width="3"/>
<path class="ln a" pathLength="1" d="M0 420 C300 360 600 300 860 250 S1300 90 1700 20" fill="none" stroke="#08897C" stroke-width="12" stroke-linecap="round"/>
<path class="ln b" pathLength="1" d="M0 440 C300 380 600 320 860 270 S1300 300 1700 330" fill="none" stroke="#E5470E" stroke-width="12" stroke-linecap="round"/>
<line class="split" x1="860" y1="0" x2="860" y2="500" stroke="#5F6A7D" stroke-width="3" stroke-dasharray="10 12"/>
<text class="t1" x="1700" y="0" text-anchor="end" font-family="JetBrains Mono" font-size="30" font-weight="600" fill="#08897C">TOP</text>
<text class="t2" x="1700" y="390" text-anchor="end" font-family="JetBrains Mono" font-size="30" font-weight="600" fill="#E5470E">EVERYONE ELSE</text>
<text class="t3" x="880" y="490" font-family="JetBrains Mono" font-size="28" fill="#5F6A7D">THE SPLIT</text>
</svg>
<div class="stamp">+ AI</div>
""", anims=[(".ln.a", "draw", 0.12, 3), (".ln.b", "draw", 0.12, 3), (".split", "fade", 0.42, 1), (".t3", "fade", 0.42, 1),
            (".t1", "fade", 0.55, 1), (".t2", "fade", 0.55, 1), (".stamp", "pop", 0.82, None)]))

S.append(dict(id="s02", dark=True, kick="TODAY'S QUESTION", html="""
<div class="h">Stop playing the <em>old game</em>.</div>
<div class="big strike" style="left:96px;top:330px;font-size:220px;color:#5F6A7D">OLD GAME<div class="bar"></div></div>
<div class="big tl new" style="left:96px;top:600px;font-size:220px">NEW RULES</div>
<div class="sub" style="top:880px">Is work still worth it? What sells when everything is abundant?</div>
""", anims=[(".strike", "rise", 0.05, None), (".strike .bar", "growX", 0.35, None), (".new", "pop", 0.45, None), (".sub", "rise", 0.62, None)]))

S.append(dict(id="s03", dark=False, kick="OF EVERY $100 A US COMPANY EARNS", html="""
<div class="h">How much goes to the <em>workers</em>?</div>
<div class="bars" style="left:180px;top:330px;height:560px">
  <div class="col"><div class="v num c1">$0</div><div class="b" style="height:420px;background:#0E1626"></div><div class="lbl">1947</div></div>
  <div class="col"><div class="v num org c2">$0</div><div class="b" style="height:342px;background:#E5470E"></div><div class="lbl">TODAY</div></div>
</div>
<div class="card" style="left:1080px;top:380px;width:740px">
  <h3>Lowest on record.</h3><p>Owning the work now pays more than doing it.</p></div>
<div class="src">US LABOUR SHARE (BLS) · VERIFY BEFORE AIR</div>
""", anims=[(".col:nth-child(1) .b", "grow", 0.3, None), (".c1", "count", 0.3, [65, "$", "", 0]),
            (".col:nth-child(2) .b", "grow", 0.45, None), (".c2", "count", 0.45, [53, "$", "", 0]), (".card", "riseX", 0.7, None)]))

S.append(dict(id="s04", dark=False, kick="LABOUR SHARE IN 2050 · FORECASTS", html="""
<div class="h">Every forecast points <em>down</em>.</div>
<div class="bars" style="left:120px;top:330px;height:600px;gap:70px">
  <div class="col"><div class="v num">53%</div><div class="b" style="height:424px;background:#0E1626"></div><div class="lbl">TODAY</div></div>
  <div class="col"><div class="v num org">50%</div><div class="b" style="height:400px;background:#E5470E"></div><div class="lbl">ECONOMISTS</div></div>
  <div class="col"><div class="v num org">45%</div><div class="b" style="height:360px;background:#E5470E"></div><div class="lbl">FAST AI</div></div>
  <div class="col"><div class="v num org">40%</div><div class="b" style="height:320px;background:#E5470E"></div><div class="lbl">AI EXPERTS, FAST</div></div>
</div>
<div class="src">SURVEY OF ~60 ECONOMISTS, 45 AI EXPERTS + FORECASTERS · VERIFY</div>
""", anims=[(".col:nth-child(1)", "rise", 0.05, None), (".col:nth-child(2)", "rise", 0.38, None),
            (".col:nth-child(3)", "rise", 0.5, None), (".col:nth-child(4)", "rise", 0.68, None)]))

S.append(dict(id="s05", dark=False, kick="BLOCK (CASH APP) · FEBRUARY", html="""
<div class="h">Fewer people. <strong>More profit.</strong></div>
<div class="card" style="left:96px;top:340px;width:820px;height:440px;border-color:#E5470E">
  <div class="mono org" style="font-size:28px;font-weight:600">STAFF</div>
  <div class="num org c1" style="font-size:200px;margin-top:30px">0%</div>
  <p>~10,000 → under 6,000</p></div>
<div class="card" style="left:1000px;top:340px;width:820px;height:440px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px;font-weight:600">GROSS PROFIT</div>
  <div class="num tl c2" style="font-size:200px;margin-top:30px">0%</div>
  <p>same period</p></div>
<div class="chip" style="left:96px;top:840px">Some analysts: this is plain cost-cutting, not AI.</div>
""", anims=[(".card@0", "rise", 0.1, None), (".c1", "count", 0.25, [-40, "", "%", 0]),
            (".card@1", "rise", 0.45, None), (".c2", "count", 0.5, [24, "+", "%", 0]), (".chip", "rise", 0.62, None)]))

S.append(dict(id="s06", dark=True, kick="HOW YOUR SALARY IS SET", html="""
<div class="h" style="max-width:1700px">Your pay = the <strong>cheapest option</strong> that could do your job.</div>
<svg width="1728" height="430" viewBox="0 0 1728 430" style="position:absolute;left:96px;top:520px">
<line x1="0" y1="410" x2="1728" y2="410" stroke="#9FB3BD" stroke-width="3"/>
<path class="ln" pathLength="1" d="M0 40 L300 40 L300 110 L620 110 L620 190 L940 190 L940 260 L1260 260 L1260 320 L1700 320" fill="none" stroke="#0BB5A4" stroke-width="12" stroke-linejoin="round"/>
<text x="0" y="20" font-family="JetBrains Mono" font-size="28" fill="#9FB3BD">YOUR BARGAINING POWER</text>
<text x="1700" y="380" text-anchor="end" font-family="JetBrains Mono" font-size="28" fill="#9FB3BD">EVERY YEAR →</text>
</svg>
""", anims=[(".ln", "draw", 0.3, 4)]))

S.append(dict(id="s07", dark=False, kick="COOLIT SYSTEMS · CANADA", html="""
<div class="h">Same job. They <strong>owned a slice</strong>.</div>
<svg width="460" height="460" viewBox="-230 -230 460 460" style="position:absolute;left:120px;top:380px">
<circle r="200" fill="#0E1626"/>
<path class="slice" d="M0 0 L200 0 A200 200 0 0 1 61.8 190.2 Z" fill="#08897C"/>
</svg>
<div class="card" style="left:700px;top:360px;width:520px;height:300px"><div class="mono gr" style="font-size:28px">SOLD TO ECOLAB</div><div class="num" style="font-size:110px;margin-top:24px">$4.75B</div></div>
<div class="card" style="left:1280px;top:360px;width:544px;height:300px;border-color:#08897C"><div class="mono tl" style="font-size:28px">AVG PER EMPLOYEE</div><div class="num tl c1" style="font-size:110px;margin-top:24px">$0k</div></div>
<div class="sub" style="left:700px;top:720px;max-width:1120px">KKR gave staff equity when it bought the company. ~650 employees shared the payout.</div>
<div class="src">VERIFY FIGURES WITH KKR / ECOLAB RELEASES</div>
""", anims=[(".slice", "pop", 0.2, None), (".card@0", "rise", 0.55, None), (".card@1", "rise", 0.7, None),
            (".c1", "count", 0.72, [240, "$", "k", 0]), (".sub", "rise", 0.85, None)]))

S.append(dict(id="s08", dark=False, kick="USA · SINCE LATE 2022", html="""
<div class="h">The AI dividend went to <em>owners</em>.</div>
<div class="hbars" style="left:96px;top:340px;width:1000px">
  <div class="row"><span>Output per hour</span><div class="hb" style="width:279px;background:#0E1626"></div><b>+10.6%</b></div>
  <div class="row"><span>Corporate profits</span><div class="hb" style="width:1000px;background:#08897C"></div><b class="tl">+38%</b></div>
  <div class="row"><span>Median real pay</span><div class="hb" style="width:53px;background:#E5470E"></div><b class="org">+2%</b></div>
</div>
<div class="card own" style="left:1200px;top:340px;width:624px;height:560px">
  <div class="mono gr" style="font-size:28px">WHO OWNS THE STOCK</div>
  <div class="num tl" style="font-size:150px;margin-top:30px">88%</div><p>held by the top 10%</p>
  <div class="num org" style="font-size:90px;margin-top:30px">0.6%</div><p>held by the bottom half</p></div>
""", anims=[(".row:nth-child(1)", "rise", 0.05, None), (".row:nth-child(1) .hb", "growX", 0.08, None),
            (".row:nth-child(2)", "rise", 0.22, None), (".row:nth-child(2) .hb", "growX", 0.25, None),
            (".row:nth-child(3)", "rise", 0.35, None), (".row:nth-child(3) .hb", "growX", 0.38, None), (".own", "riseX", 0.6, None)]))

S.append(dict(id="s09", dark=True, kick="AI IS A WORKHORSE", html="""
<div class="h">Strong. Tireless. <em>Doesn't know the road.</em></div>
<svg width="1728" height="560" viewBox="0 0 1728 560" style="position:absolute;left:96px;top:400px">
<path class="ln w" pathLength="1" d="M40 280 C140 120 220 420 320 250 S480 90 560 360 S720 460 800 180 S960 80 1000 400 S1120 380 1140 140" fill="none" stroke="#E5470E" stroke-width="9" stroke-linecap="round"/>
<path class="ln s" pathLength="1" d="M40 280 L1640 280" fill="none" stroke="#0BB5A4" stroke-width="12" stroke-linecap="round"/>
<circle class="flag" cx="1640" cy="280" r="26" fill="#0BB5A4"/>
<text class="tw" x="1170" y="130" font-family="JetBrains Mono" font-size="30" fill="#E5470E">NO EXPERIENCE: DRAGGED AROUND</text>
<text class="ts" x="1640" y="350" text-anchor="end" font-family="JetBrains Mono" font-size="30" fill="#0BB5A4">KNOWS THE ROAD: ARRIVES</text>
</svg>
""", anims=[(".ln.w", "draw", 0.55, 4), (".tw", "fade", 0.75, 1), (".ln.s", "draw", 0.62, 2.5), (".flag", "pop", 0.8, None), (".ts", "fade", 0.8, 1)]))

S.append(dict(id="s10", dark=False, kick="THE JOB MARKET SAYS IT", html="""
<div class="h">Seniors <strong>up</strong>. Juniors <em>down</em>.</div>
<div class="card" style="left:96px;top:340px;width:540px;height:400px;border-color:#08897C"><div class="mono tl" style="font-size:28px">SENIOR POSTINGS · INDEED</div><div class="num tl" style="font-size:150px;margin-top:40px">+19%</div></div>
<div class="card" style="left:690px;top:340px;width:540px;height:400px;border-color:#E5470E"><div class="mono org" style="font-size:28px">ENTRY-LEVEL POSTINGS</div><div class="num org" style="font-size:150px;margin-top:40px">−4%</div></div>
<div class="card" style="left:1284px;top:340px;width:540px;height:400px;border-color:#E5470E"><div class="mono org" style="font-size:28px">JUNIORS AFTER AI · HARVARD</div><div class="num org" style="font-size:150px;margin-top:40px">≈−9%</div></div>
<div class="sub" style="top:800px;max-width:1700px">Trusting AI on a task it can't do: <b class="org">19 points</b> less likely to get it right.</div>
<div class="src">INDEED HIRING LAB · HARVARD (~280K FIRMS) · VERIFY</div>
""", anims=[(".card@0", "rise", 0.12, None), (".card@1", "rise", 0.25, None),
            (".card@2", "rise", 0.45, None), (".sub", "rise", 0.72, None)]))

S.append(dict(id="s11", dark=False, kick="THE PIPELINE PROBLEM", html="""
<div class="h">Who trains the <em>next senior</em>?</div>
<svg width="420" height="520" viewBox="0 0 420 520" style="position:absolute;left:96px;top:380px">
<path d="M60 40 L60 480 Q60 500 80 500 L340 500 Q360 500 360 480 L360 40" fill="none" stroke="#0E1626" stroke-width="10"/>
<rect class="water" x="70" y="140" width="280" height="350" fill="#08897C" opacity=".85"/>
<text x="210" y="30" text-anchor="middle" font-family="JetBrains Mono" font-size="28" fill="#5F6A7D">THE WELL</text>
</svg>
<div class="card" style="left:640px;top:380px;width:560px;height:340px;border-color:#08897C"><div class="mono tl" style="font-size:28px">IBM · US GRAD HIRING</div><div class="num tl" style="font-size:150px;margin-top:40px">3×</div></div>
<div class="card" style="left:1264px;top:380px;width:560px;height:340px;border-color:#08897C"><div class="mono tl" style="font-size:28px">SHOPIFY · INTERNS</div><div class="num tl" style="font-size:84px;margin-top:70px">100→1,000</div></div>
<div class="sub" style="left:640px;top:780px">"Stop investing in juniors, and the well runs dry."</div>
""", anims=[(".water", "drain", 0.3, None), (".card@0", "rise", 0.6, None), (".card@1", "rise", 0.72, None), (".sub", "rise", 0.86, None)]))

S.append(dict(id="s12", dark=False, kick="WHAT THE CUSTOMER PAYS FOR", html="""
<div class="h">Not hours. Not seats. <strong>Outcomes.</strong></div>
<div class="receipt" style="left:96px;top:330px">
  <div class="mono gr" style="font-size:28px;margin-bottom:24px">PRICE PER RESOLVED CASE</div>
  <div class="line l1"><span>Salesforce agent · resolved</span><b class="tl">$2.00</b></div>
  <div class="line l2"><span>Salesforce agent · handed to a human</span><b class="org">$0.00</b></div>
  <div class="line l3"><span>Intercom Fin · per resolution</span><b class="tl">$0.99</b></div>
  <div class="line l4"><span>HubSpot · per resolved conversation</span><b class="tl">$0.50</b></div>
</div>
<div class="card g2" style="left:1240px;top:330px;width:584px;height:460px;border-color:#E5470E"><div class="mono org" style="font-size:28px">BUYERS WHO CALL PER-SEAT PRICING FAIR</div><div class="num org" style="font-size:200px;margin-top:40px">9%</div><p>G2 survey, ~1,000 executives</p></div>
""", anims=[(".l1", "riseX", 0.3, None), (".l2", "riseX", 0.38, None), (".l3", "riseX", 0.52, None), (".l4", "riseX", 0.66, None), (".g2", "rise", 0.8, None)]))

S.append(dict(id="s13", dark=False, kick="BUILDING IS NEARLY FREE", html="""
<div class="h">The product is cheap. <em>The customer</em> is expensive.</div>
<div class="card" style="left:96px;top:380px;width:540px;height:380px"><div class="mono gr" style="font-size:28px">LOVABLE · NEW PROJECTS / WEEK</div><div class="num" style="font-size:150px;margin-top:40px">1.2M</div></div>
<div class="card" style="left:690px;top:380px;width:540px;height:380px"><div class="mono gr" style="font-size:28px">APP STORE · NEW APPS</div><div class="num" style="font-size:150px;margin-top:40px">2×</div></div>
<div class="card" style="left:1284px;top:380px;width:540px;height:380px;border-color:#E5470E"><div class="mono org" style="font-size:28px">DOWNLOADS</div><div class="num org" style="font-size:150px;margin-top:40px">+2%</div></div>
<div class="sub" style="top:820px">One founder messaged 300 people <b>before</b> writing code. 12 events booked, then built it with AI.</div>
""", anims=[(".sub", "rise", 0.05, None), (".card@0", "rise", 0.5, None), (".card@1", "rise", 0.62, None), (".card@2", "rise", 0.74, None)]))

S.append(dict(id="s14", dark=True, kick="BASE44 · BUILT IN PUBLIC", html="""
<div class="h">Distribution <strong>beat</strong> the product.</div>
<div class="stats">
  <div class="st"><div class="num">1</div><p>founder</p></div>
  <div class="st"><div class="num">$0</div><p>outside money</p></div>
  <div class="st"><div class="num tl">250k</div><p>users in 6 months</p></div>
  <div class="st"><div class="num tl">$80M</div><p>Wix, upfront</p></div>
  <div class="st"><div class="num">8</div><p>people on the team</p></div>
</div>
<div class="sub" style="top:820px">Ordinary code is everyone's now. Getting it to people is not.</div>
""", anims=[(".st:nth-child(1)", "rise", 0.05, None), (".st:nth-child(2)", "rise", 0.12, None), (".st:nth-child(3)", "rise", 0.4, None),
            (".st:nth-child(4)", "rise", 0.55, None), (".st:nth-child(5)", "rise", 0.68, None), (".sub", "rise", 0.82, None)]))

S.append(dict(id="s15", dark=False, kick="THE EXPERIENCE ECONOMY", html="""
<div class="h">What stays scarce gets <em>expensive</em>.</div>
<div class="card" style="left:96px;top:340px;width:820px;height:520px">
  <div class="mono gr" style="font-size:28px">SUPER BOWL TICKET</div>
  <div class="row2"><span class="num" style="font-size:120px">$12</span><span class="mono gr" style="font-size:26px">1967 · TOP PRICE</span></div>
  <div class="row2"><span class="num org c1" style="font-size:120px">$0</span><span class="mono org" style="font-size:26px">2026 · CHEAPEST SEAT</span></div></div>
<div class="hbars" style="left:1000px;top:380px;width:820px">
  <div class="row"><span>Bags &amp; watches</span><b class="org">−2%</b></div>
  <div class="row"><span>Hotels, voyages, dining</span><b class="tl">growing</b></div>
</div>
<div class="sub" style="left:1000px;top:700px;max-width:820px">One Bosphorus. One Antarctica. No factory makes more.</div>
<div class="src">BAIN LUXURY STUDY · VERIFY TICKET PRICES</div>
""", anims=[(".hbars .row:nth-child(1)", "riseX", 0.2, None), (".hbars .row:nth-child(2)", "riseX", 0.3, None), (".card", "rise", 0.45, None),
            (".c1", "count", 0.6, [4500, "$", "", 0]), (".sub", "rise", 0.82, None)]))

S.append(dict(id="s16", dark=True, kick="THE NEW RULES", html="""
<div class="h">Learn the rules of the <strong>new game</strong>.</div>
<div class="rules">
  <div class="r"><span class="n">1</span>Own a piece of something.</div>
  <div class="r"><span class="n">2</span>Learn to ride the horse.</div>
  <div class="r"><span class="n">3</span>Charge for results, not output.</div>
  <div class="r"><span class="n">4</span>Give what machines can't.</div>
</div>
<div class="src" style="color:#9FB3BD">ADAPTED FROM A TURKISH-LANGUAGE VIDEO · youtube.com/watch?v=RxfM8iWtZro · DRAFT v1</div>
""", anims=[(".r:nth-child(1)", "riseX", 0.12, None), (".r:nth-child(2)", "riseX", 0.3, None), (".r:nth-child(3)", "riseX", 0.42, None), (".r:nth-child(4)", "riseX", 0.6, None)]))

# ---------------------------------------------------------------- timing
T, N, D = {}, {}, {}
t = 0.0
for i, s in enumerate(S):
    n = dur[s["id"]]
    T[s["id"]] = round(t, 2)
    N[s["id"]] = n
    last = i == len(S) - 1
    D[s["id"]] = round(VO_LEAD + n + GAP + (END_HOLD if last else OVERLAP), 2)
    t += VO_LEAD + n + GAP
total = round(T[S[-1]["id"]] + D[S[-1]["id"]], 2)

# ---------------------------------------------------------------- html
sections, audios = [], []
for i, s in enumerate(S):
    sid = s["id"]
    cls = "scene clip dark" if s["dark"] else "scene clip"
    sections.append(f'<section id="{sid}" class="{cls}" data-start="{T[sid]}" data-duration="{D[sid]}" data-track-index="{i % 2}" data-track-kind="graphics">\n'
                    f'<div class="kick">{s["kick"]}</div>{s["html"].strip()}\n</section>')
    audios.append(f'<audio id="vo{sid[1:]}" class="clip" src="assets/vo-{sid[1:]}.wav" data-start="{round(T[sid] + VO_LEAD, 2)}" '
                  f'data-duration="{N[sid]}" data-track-index="{20 + i % 2}" data-volume="0.9"></audio>')

js = []
for s in S:
    sid = s["id"]
    js.append(f'tl=SC.{sid};')
    for sel, kind, frac, extra in s["anims"]:
        at = round(VO_LEAD + frac * N[sid], 2)
        full = f'#{sid} {sel}'
        if kind == "count":
            to, pre, suf, dec = extra
            js.append(f'count({json.dumps(full)},{at},1.6,{to},{json.dumps(pre)},{json.dumps(suf)},{dec});')
        elif kind in ("draw",):
            js.append(f'draw({json.dumps(full)},{at},{extra});')
        else:
            js.append(f'{kind}({json.dumps(full)},{at});')

CSS = open(root / "scripts/composition.css").read()
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1920, height=1080">
<!-- GENERATED by scripts/build_composition.py — edit the generator, not this file -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
{chr(10).join(sections)}
{chr(10).join(audios)}
</div>
<script>
window.__timelines=window.__timelines||{{}};
const master=gsap.timeline({{paused:true}});
let tl=master;
const q=s=>{{const m=s.split("@");const a=Array.from(document.querySelectorAll(m[0]));return m.length>1?[a[+m[1]]]:a}};
const T={json.dumps(T)};
const N={json.dumps(N)};
const D={json.dumps(D)};
const ids=Object.keys(T);
const SC={{}};
ids.forEach(id=>{{SC[id]=gsap.timeline()}});
const rise=(s,at)=>tl.from(q(s),{{opacity:0,y:50,duration:.8,ease:"power3.out"}},at);
const riseX=(s,at)=>tl.from(q(s),{{opacity:0,x:80,duration:.8,ease:"power3.out"}},at);
const fade=(s,at,d)=>tl.from(q(s),{{opacity:0,duration:d||1,ease:"power2.out"}},at);
const pop=(s,at)=>tl.from(q(s),{{scale:0,transformOrigin:"50% 50%",duration:.6,ease:"back.out(2)"}},at);
const grow=(s,at)=>tl.from(q(s),{{scaleY:0,transformOrigin:"50% 100%",duration:1.2,ease:"power3.out"}},at);
const growX=(s,at)=>tl.from(q(s),{{scaleX:0,transformOrigin:"0% 50%",duration:1,ease:"power2.out"}},at);
const drain=(s,at)=>tl.to(q(s),{{scaleY:.12,transformOrigin:"50% 100%",duration:4,ease:"power2.inOut"}},at);
const draw=(s,at,d)=>tl.fromTo(q(s),{{strokeDasharray:"1 2",strokeDashoffset:1.02}},{{strokeDashoffset:0,duration:d,ease:"power2.inOut"}},at);
const count=(s,at,d,to,pre,suf,dec)=>{{
  const el=document.querySelector(s);const o={{v:0}};
  const f=v=>pre+(to<0?"−":"")+Math.abs(v).toLocaleString("en-US",{{minimumFractionDigits:dec,maximumFractionDigits:dec}})+suf;
  el.textContent=f(0);
  tl.to(o,{{v:to,duration:d,ease:"power2.out",onUpdate:()=>{{el.textContent=f(o.v)}}}},at);
}};
ids.forEach((id,i)=>{{
  const t=T[id];
  if(i>0) master.fromTo("#"+id,{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:.7,ease:"power3.inOut"}},t);
  master.fromTo("#"+id+" > *",{{scale:1}},{{scale:1.03,duration:D[id],ease:"none",transformOrigin:"50% 50%"}},t);
  master.from("#"+id+" .h",{{opacity:0,y:40,duration:.8,ease:"power3.out"}},t+.5);
  master.from("#"+id+" .kick",{{opacity:0,duration:.6}},t+.3);
}});
{chr(10).join(js)}
ids.forEach(id=>{{master.add(SC[id],T[id])}});
window.__timelines["main"]=master;
</script>
</body>
</html>
"""
(root / "index.html").write_text(html)
scenes = [{"id": s["id"], "start": T[s["id"]], "label": f'{i+1:02d} · {vo[s["id"]]["label"]}'} for i, s in enumerate(S)]
(root / "scenes.json").write_text(json.dumps({"total": total, "scenes": scenes}, indent=1))
print("total", total, "s")

# ---------------------------------------------------------------- player
tpl = (root / "player.template.html").read_text()
js_scenes = "const SCENES = " + json.dumps(scenes, ensure_ascii=False, indent=1) + ";\nconst TOTAL_DURATION = " + str(total) + ";"
(root / "player.html").write_text(tpl.replace("/*__SCENES__*/", js_scenes))
print("player.html written")
