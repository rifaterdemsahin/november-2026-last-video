"""Scene markup + reveal cues for the composition (v2).

anims: (selector inside scene, kind, fraction of the scene's VO, extra)
  kinds: rise | riseX | pop | fade | grow | growX | drain | draw(extra=seconds)
         count(extra=[to, prefix, suffix, decimals, from?]) | to(extra={gsap vars}) | ride(extra=[path selector, seconds])
  "sel@n" picks the n-th match (0-based).
rule: which of the four rules the scene belongs to (drives the bottom tracker); 0 = none, 5 = all (recap)
"""
import random

PLANE = '<path d="M32 2 Q35 2 36 8 L37 24 L61 38 L61 44 L37 37 L36 53 L44 58 L44 62 L32 59 L20 62 L20 58 L28 53 L27 37 L3 44 L3 38 L27 24 L28 8 Q29 2 32 2 Z" fill="currentColor"/>'

def rule_banner(n, title):
    return f'<div class="rule-banner"><span class="rn">RULE {n}</span><span class="rt">{title}</span></div>'

def stars(seed, n, w, h):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(0, w)}" cy="{r.randint(0, h)}" r="{r.choice([1.5, 2, 2.5, 3])}" fill="#EAF2F5" opacity="{r.choice([.25, .4, .6, .8])}"/>' for _ in range(n))

S = []

# 01 ── HOOK: the $100 split ────────────────────────────────────────────────
S.append(dict(id="s01", dark=False, rule=0, kick="OF EVERY $100 A US COMPANY EARNS", html="""
<div class="h">Not wealthy today? You may <em>never</em> be.</div>
<div class="bill">
  <div class="bill-in">
    <div class="seg wk"><span class="who">WORKERS</span><span class="amt num c1">$65</span></div>
    <div class="seg ow"><span class="who">OWNERS</span><span class="amt num c2">$35</span></div>
  </div>
  <div class="bill-mark">$100</div>
</div>
<div class="yr y1">1947</div><div class="yr y2 org">TODAY · LOWEST EVER</div>
""", anims=[(".bill", "pop", 0.18, None), (".y1", "fade", 0.38, .6),
            (".c1", "count", 0.38, [65, "$", "", 0]), (".c2", "count", 0.38, [35, "$", "", 0]),
            (".y1", "to", 0.7, {"opacity": 0, "duration": .4}), (".y2", "fade", 0.7, .6),
            (".seg.wk", "to", 0.7, {"flexGrow": 53, "duration": 1.6, "ease": "power2.inOut"}),
            (".seg.ow", "to", 0.7, {"flexGrow": 47, "duration": 1.6, "ease": "power2.inOut"}),
            (".c1", "count", 0.7, [53, "$", "", 0, 65]), (".c2", "count", 0.7, [47, "$", "", 0, 35])]))

# 02 ── the old deal is dead + promise ──────────────────────────────────────
S.append(dict(id="s02", dark=False, rule=0, kick="THE OLD DEAL", html="""
<div class="h">Rich and poor grew together. <em>Not anymore.</em></div>
<svg width="1500" height="520" viewBox="0 0 1500 520" style="position:absolute;left:96px;top:400px">
<line x1="0" y1="500" x2="1500" y2="500" stroke="#0E1626" stroke-width="3"/>
<path class="ln a" id="s02a" pathLength="1" d="M0 420 C260 360 520 300 740 250 S1130 90 1460 20" fill="none" stroke="#08897C" stroke-width="12" stroke-linecap="round"/>
<path class="ln b" id="s02b" pathLength="1" d="M0 440 C260 380 520 320 740 270 S1130 300 1460 330" fill="none" stroke="#E5470E" stroke-width="12" stroke-linecap="round"/>
<line class="split" x1="740" y1="0" x2="740" y2="500" stroke="#5F6A7D" stroke-width="3" stroke-dasharray="10 12"/>
<text class="t3" x="760" y="490" font-family="JetBrains Mono" font-size="28" fill="#5F6A7D">THE SPLIT</text>
</svg>
<div class="emo ea" data-layout-allow-overlap>🤑</div><div class="emo eb" data-layout-allow-overlap>😟</div>
<div class="lab la tl">THE RICH</div><div class="lab lb org">EVERYONE ELSE</div>
<div class="stamp">+ AI</div>
<div class="promise"><span class="num tl">4</span><span>NEW<br>RULES</span></div>
""", anims=[(".ln.a", "draw", 0.04, 4.5), (".ln.b", "draw", 0.04, 4.5),
            (".emo.ea", "ride", 0.04, ["#s02a", 4.5]), (".emo.eb", "ride", 0.04, ["#s02b", 4.5]),
            (".split", "fade", 0.2, 1), (".t3", "fade", 0.2, 1), (".la", "fade", 0.36, .8), (".lb", "fade", 0.36, .8),
            (".stamp", "pop", 0.3, None), (".promise", "pop", 0.62, None)]))

# 02i ── creator intro (friendly) ──────────────────────────────────────────
import pathlib as _pl
_photo = next((p for p in ["assets/me.jpg", "assets/me.png"] if (_pl.Path(__file__).resolve().parent.parent / p).exists()), None)
_avatar = (f'<div class="avatar photo" style="background-image:url({_photo})"></div>' if _photo else
           '<div class="avatar"><span>RES</span></div>')
S.append(dict(id="s02i", dark=False, rule=0, kick="QUICK INTRO", html=f"""
<div class="intro-card">
  {_avatar}
  <div class="intro-text">
    <div class="hi">Hi, I'm <span class="tl">Rifat</span> <span class="wave">👋</span></div>
    <div class="fullname">Rifat Erdem Sahin · 📍 United Kingdom</div>
    <div class="worked mono">I'VE WORKED FOR</div>
    <div class="cos">
      <div class="co k1">IBM</div><div class="co k2">Microsoft</div><div class="co k3">Goldman Sachs</div>
      <div class="co k4">Accenture</div><div class="co k5">Capgemini</div><div class="co more">+ more<span class="d d1">.</span><span class="d d2">.</span><span class="d d3">.</span></div>
    </div>
    <div class="ichip c3">🛠️ Now I help people build &amp; fix AI systems</div>
  </div>
</div>
<div class="mission">So you can <strong>adapt to the new economy</strong>, and thrive in it.</div>
""", anims=[(".intro-card", "rise", 0.02, None), (".avatar", "pop", 0.06, None),
            (".wave", "to", 0.1, {"rotation": 18, "transformOrigin": "70% 80%", "duration": .25, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}),
            (".fullname", "fade", 0.12, .6), (".worked", "fade", 0.3, .5),
            (".k1", "pop", 0.32, None), (".k2", "pop", 0.36, None), (".k3", "pop", 0.4, None), (".k4", "pop", 0.44, None), (".k5", "pop", 0.48, None),
            (".more", "pop", 0.52, None),
            (".d1", "to", 0.54, {"opacity": 0.15, "duration": .3, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}),
            (".d2", "to", 0.56, {"opacity": 0.15, "duration": .3, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}),
            (".d3", "to", 0.58, {"opacity": 0.15, "duration": .3, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}),
            (".c3", "riseX", 0.65, None), (".mission", "rise", 0.75, None)]))

# 03 ── 2050 forecasts ──────────────────────────────────────────────────────
S.append(dict(id="s03", dark=False, rule=0, kick="LABOUR'S SHARE IN 2050 · FORECASTS", html="""
<div class="h">And it's <em>still falling</em>.</div>
<div class="bars" style="left:120px;top:330px;height:600px;gap:70px">
  <div class="col"><div class="v num">53%</div><div class="b" style="height:424px;background:#0E1626"></div><div class="lbl">TODAY</div></div>
  <div class="col"><div class="v num org">50%</div><div class="b" style="height:400px;background:#E5470E"></div><div class="lbl">ECONOMISTS</div></div>
  <div class="col"><div class="v num org">45%</div><div class="b" style="height:360px;background:#E5470E"></div><div class="lbl">FAST AI</div></div>
  <div class="col"><div class="v num org">40%</div><div class="b" style="height:320px;background:#E5470E"></div><div class="lbl">AI EXPERTS, FAST</div></div>
</div>
<div class="card gs" style="left:1340px;top:800px;width:484px;padding:28px 36px"><h3>Goldman Sachs</h3><p>points the same way.</p></div>
""", anims=[(".col@0", "rise", 0.02, None), (".col@1", "rise", 0.3, None), (".col@2", "rise", 0.48, None),
            (".col@3", "rise", 0.66, None), (".gs", "riseX", 0.74, None)]))

# 04 ── Block ───────────────────────────────────────────────────────────────
S.append(dict(id="s04", dark=False, rule=0, kick="BLOCK (CASH APP)", html="""
<div class="h">Fewer people. <strong>More profit.</strong></div>
<div class="card k1" style="left:96px;top:340px;width:820px;height:440px;border-color:#E5470E">
  <div class="mono org" style="font-size:28px">STAFF</div>
  <div class="num org c1" style="font-size:200px;margin-top:30px">0%</div>
  <p>~10,000 → under 6,000</p></div>
<div class="card k2" style="left:1000px;top:340px;width:820px;height:440px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">GROSS PROFIT</div>
  <div class="num tl c2" style="font-size:200px;margin-top:30px">0%</div>
  <p>same period</p></div>
<div class="chip" style="left:96px;top:840px">Some analysts: this is plain cost-cutting, not AI.</div>
""", anims=[(".k1", "rise", 0.12, None), (".c1", "count", 0.2, [-40, "", "%", 0]),
            (".k2", "rise", 0.42, None), (".c2", "count", 0.46, [24, "+", "%", 0]), (".chip", "rise", 0.6, None)]))

# 05 ── cheapest option ─────────────────────────────────────────────────────
S.append(dict(id="s05", dark=True, rule=0, kick="HOW YOUR SALARY IS SET", html="""
<div class="h" style="max-width:1700px">Your pay = the <strong>cheapest option</strong> that could do your job.</div>
<svg width="1728" height="430" viewBox="0 0 1728 430" style="position:absolute;left:96px;top:520px">
<line x1="0" y1="410" x2="1728" y2="410" stroke="#9FB3BD" stroke-width="3"/>
<path class="ln" pathLength="1" d="M0 40 L300 40 L300 110 L620 110 L620 190 L940 190 L940 260 L1260 260 L1260 320 L1700 320" fill="none" stroke="#E5470E" stroke-width="12" stroke-linejoin="round"/>
<text x="0" y="20" font-family="JetBrains Mono" font-size="28" fill="#9FB3BD">YOUR BARGAINING POWER</text>
<text x="1700" y="380" text-anchor="end" font-family="JetBrains Mono" font-size="28" fill="#9FB3BD">EVERY YEAR →</text>
</svg>
<div class="sub notenough" style="top:960px;color:#EAF2F5;font-weight:700">On its own, labour is no longer enough.</div>
""", anims=[(".ln", "draw", 0.3, 4), (".notenough", "rise", 0.8, None)]))

# 06 ── RULE 1 · CoolIT ─────────────────────────────────────────────────────
S.append(dict(id="s06", dark=False, rule=1, kick="COOLIT SYSTEMS · CANADA", media={"kind": "frame", "rect": [96, 330, 560, 600]}, html=rule_banner(1, "Own a piece of the work.") + """
<svg width="220" height="220" viewBox="-230 -230 460 460" style="position:absolute;left:1590px;top:740px">
<circle r="200" fill="#0E1626"/>
<path class="slice" d="M0 0 L200 0 A200 200 0 0 1 61.8 190.2 Z" fill="#08897C"/>

</svg>
<div class="card e1" style="left:700px;top:360px;width:520px;height:300px"><div class="mono gr" style="font-size:28px">SOLD TO ECOLAB</div><div class="num" style="font-size:110px;margin-top:24px">$4.75B</div></div>
<div class="card e2" style="left:1280px;top:360px;width:544px;height:300px;border-color:#08897C"><div class="mono tl" style="font-size:28px">AVG PER EMPLOYEE</div><div class="num tl c1" style="font-size:110px;margin-top:24px">$0k</div></div>
<div class="sub s1" style="left:700px;top:720px;max-width:1120px">Same job. The difference? <b class="tl">They owned a slice.</b></div>
""", anims=[(".slice", "to", 0.3, {"x": 26, "y": 18, "duration": .8, "ease": "back.out(2)"}), (".e1", "rise", 0.5, None),
            (".e2", "rise", 0.68, None), (".c1", "count", 0.7, [240, "$", "k", 0]), (".s1", "rise", 0.86, None)]))

# 07 ── pattern interrupt ───────────────────────────────────────────────────
S.append(dict(id="s07", dark=False, rule=1, kick="QUICK BREATH", html="""
<div class="h breath">Too many numbers? <strong>Remember one.</strong></div>
<div class="hbars" style="left:96px;top:330px;width:1500px;gap:34px">
  <div class="row r1"><span>Output per hour · since late 2022</span><div class="hb" style="width:419px;background:#0E1626"></div><b>+10.6%</b></div>
  <div class="row r2"><span>Company profits</span><div class="hb" style="width:1500px;background:#08897C"></div><b class="tl">+38%</b></div>
  <div class="row r3"><span>Median pay, after inflation</span><div class="hb" style="width:79px;background:#E5470E"></div><b class="org">+2%</b></div>
</div>
""", anims=[(".r1", "rise", 0.3, None), (".r1 .hb", "growX", 0.32, None), (".r2", "rise", 0.62, None), (".r2 .hb", "growX", 0.64, None),
            (".r3", "rise", 0.8, None), (".r3 .hb", "growX", 0.82, None)]))

# 08 ── who owns + open loop ────────────────────────────────────────────────
S.append(dict(id="s08", dark=False, rule=1, kick="WHO OWNS THE STOCK · USA", html="""
<div class="h">The AI dividend went to <em>owners</em>.</div>
<div class="own-bar">
  <div class="ob top"><span class="num">88%</span><span class="ol">TOP 10%</span></div>
  <div class="ob mid"></div>
  <div class="ob bot"><span class="ol">BOTTOM HALF · 0.6%</span></div>
</div>
<div class="card loop" style="left:1180px;top:640px;width:644px;height:300px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">OWN NOTHING?</div>
  <h3 style="margin-top:24px">You still have one lever.</h3><p>→ Rule 2</p></div>
""", anims=[(".own-bar .top", "growX", 0.08, None), (".own-bar .mid", "growX", 0.2, None), (".own-bar .bot", "fade", 0.36, .8),
            (".loop", "riseX", 0.62, None)]))

# 09 ── RULE 2 · pilot the machine ──────────────────────────────────────────
S.append(dict(id="s09", dark=True, rule=2, kick="AI IS AN ENGINE", media={"kind": "bg"}, html='<div class="bgshade"></div>' + rule_banner(2, "Learn to pilot the machine.") + f"""
<svg width="1728" height="560" viewBox="0 0 1728 560" style="position:absolute;left:96px;top:380px">
<path class="ln w" pathLength="1" d="M60 300 C160 120 300 120 300 260 S160 420 260 420 S480 300 420 200 S300 60 520 120 S700 420 600 440 S480 300 640 260" fill="none" stroke="#E5470E" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 18"/>
<path class="ln s" id="s09route" pathLength="1" d="M60 300 C500 300 1100 300 1540 300" fill="none" stroke="#0BB5A4" stroke-width="10" stroke-linecap="round"/>
<circle class="dest" cx="1600" cy="300" r="28" fill="none" stroke="#0BB5A4" stroke-width="8"/>
<circle cx="60" cy="300" r="14" fill="#EAF2F5"/>
<text class="tw" x="660" y="470" font-family="JetBrains Mono" font-size="30" fill="#E5470E">NO PILOT: FLIES IN CIRCLES</text>
<text class="ts" x="1600" y="380" text-anchor="end" font-family="JetBrains Mono" font-size="30" fill="#0BB5A4">PILOT: ARRIVES AT LIGHT SPEED</text>
</svg>
<svg class="plane" width="80" height="80" viewBox="0 0 64 64" style="position:absolute;left:0;top:0;color:#0BB5A4">{PLANE}</svg>
""", anims=[(".ln.w", "draw", 0.62, 3), (".tw", "fade", 0.8, 1), (".ln.s", "draw", 0.4, 2.5),
            (".plane", "ride", 0.4, ["#s09route", 2.5, 90]), (".dest", "pop", 0.55, None), (".ts", "fade", 0.56, 1)]))

# 10 ── the market pays pilots ──────────────────────────────────────────────
S.append(dict(id="s10", dark=False, rule=2, kick="THE JOB MARKET SAYS IT", html="""
<div class="h">The market already <strong>pays pilots</strong>.</div>
<div class="card m1" style="left:96px;top:340px;width:540px;height:400px;border-color:#08897C"><div class="mono tl" style="font-size:28px">SENIOR POSTINGS</div><div class="num tl" style="font-size:150px;margin-top:40px">+19%</div></div>
<div class="card m2" style="left:690px;top:340px;width:540px;height:400px;border-color:#E5470E"><div class="mono org" style="font-size:28px">ENTRY-LEVEL POSTINGS</div><div class="num org" style="font-size:150px;margin-top:40px">−4%</div></div>
<div class="card m3" style="left:1284px;top:340px;width:540px;height:400px;border-color:#E5470E"><div class="mono org" style="font-size:28px">JUNIORS AT AI FIRMS</div><div class="num org" style="font-size:150px;margin-top:40px">≈−9%</div></div>
<div class="sub m4" style="top:800px;max-width:1700px">Blindly trusting AI on the wrong task: <b class="org">19 points</b> less likely to be right.</div>
""", anims=[(".m1", "rise", 0.1, None), (".m2", "rise", 0.24, None), (".m3", "rise", 0.42, None), (".m4", "rise", 0.74, None)]))

# 11 ── who trains the next pilot ───────────────────────────────────────────
S.append(dict(id="s11", dark=False, rule=2, kick="THE PIPELINE PROBLEM", html="""
<div class="h">Who trains the <em>next pilot</em>?</div>
<svg width="420" height="520" viewBox="0 0 420 520" style="position:absolute;left:96px;top:380px">
<path d="M60 40 L60 480 Q60 500 80 500 L340 500 Q360 500 360 480 L360 40" fill="none" stroke="#0E1626" stroke-width="10"/>
<rect class="water" x="70" y="140" width="280" height="350" fill="#08897C" opacity=".85"/>
<text x="210" y="30" text-anchor="middle" font-family="JetBrains Mono" font-size="28" fill="#5F6A7D">TALENT WELL</text>
</svg>
<div class="card w1" style="left:640px;top:380px;width:560px;height:340px;border-color:#08897C"><div class="mono tl" style="font-size:28px">IBM · GRAD HIRING</div><div class="num tl" style="font-size:150px;margin-top:40px">3×</div></div>
<div class="card w2" style="left:1264px;top:380px;width:560px;height:340px;border-color:#08897C"><div class="mono tl" style="font-size:28px">SHOPIFY · INTERNS</div><div class="num tl" style="font-size:84px;margin-top:70px">100→1,000</div></div>
<div class="sub w3" style="left:640px;top:780px">Stop training juniors, and the well runs dry.</div>
""", anims=[(".water", "drain", 0.22, None), (".w1", "rise", 0.56, None), (".w2", "rise", 0.68, None), (".w3", "rise", 0.86, None)]))

# 12 ── RULE 3 · outcomes ───────────────────────────────────────────────────
S.append(dict(id="s12", dark=False, rule=3, kick="WHAT THE CUSTOMER PAYS FOR", html=rule_banner(3, "Sell outcomes, not hours or code.") + """
<div class="cmp old" data-layout-allow-overlap>
  <div class="mono gr" style="font-size:28px">OLD PRICING</div>
  <div class="x">per seat</div><div class="x">per hour</div><div class="x">per line of code</div>
  <div class="g9"><span class="num org">9%</span> of buyers still call it fair</div>
</div>
<div class="receipt" style="left:640px;top:360px;width:1184px">
  <div class="mono tl" style="font-size:28px;margin-bottom:20px">NEW PRICING · PER RESOLVED CASE</div>
  <div class="line l1"><span>Salesforce agent · resolved</span><b class="tl">$2.00</b></div>
  <div class="line l2"><span>Salesforce agent · handed to a human</span><b class="org">$0.00</b></div>
  <div class="line l3"><span>Intercom Fin</span><b class="tl">$0.99</b></div>
  <div class="line l4"><span>HubSpot · Zendesk</span><b class="tl">same model</b></div>
</div>
""", anims=[(".cmp.old", "rise", 0.12, None), (".cmp .x", "fade", 0.2, .6), (".l1", "riseX", 0.28, None), (".l2", "riseX", 0.4, None),
            (".l3", "riseX", 0.56, None), (".l4", "riseX", 0.68, None), (".g9", "rise", 0.8, None)]))

# 13 ── Lovable ─────────────────────────────────────────────────────────────
S.append(dict(id="s13", dark=False, rule=3, kick="BUILDING IS NEARLY FREE", media={"kind": "frame", "fit": "contain", "rect": [96, 380, 900, 506]}, html="""
<div class="h">The product is cheap. <em>The customer</em> is expensive.</div>
<div class="broll" style="left:96px;top:380px;width:900px;height:506px"><span>B-ROLL · Lovable screen recording</span></div>
<div class="card v1" style="left:1060px;top:380px;width:764px;height:150px;padding:28px 40px"><div class="mono gr" style="font-size:28px">NEW PROJECTS / WEEK</div><div class="num" style="font-size:72px;margin-top:6px">1.2M</div></div>
<div class="card v2" style="left:1060px;top:558px;width:764px;height:150px;padding:28px 40px"><div class="mono gr" style="font-size:28px">APP LAUNCHES</div><div class="num" style="font-size:72px;margin-top:6px">2×</div></div>
<div class="card v3" style="left:1060px;top:736px;width:764px;height:150px;padding:28px 40px;border-color:#E5470E"><div class="mono org" style="font-size:28px">DOWNLOADS</div><div class="num org" style="font-size:72px;margin-top:6px">+2%</div></div>
""", anims=[(".broll", "fade", 0.05, .8), (".v1", "riseX", 0.22, None), (".v2", "riseX", 0.42, None), (".v3", "riseX", 0.56, None)]))

# 14 ── Base44 ──────────────────────────────────────────────────────────────
S.append(dict(id="s14", dark=True, rule=3, kick="BASE44 · BUILT IN PUBLIC", media={"kind": "frame", "fit": "contain", "rect": [96, 330, 800, 450]}, html="""
<div class="h">Distribution <strong>beat</strong> the product.</div>
<div class="broll dark" style="left:96px;top:330px;width:800px;height:450px"><span>B-ROLL · build-in-public posts (LinkedIn / X)</span></div>
<div class="stats2">
  <div class="st"><div class="num">1</div><p>founder</p></div>
  <div class="st"><div class="num">$0</div><p>outside money</p></div>
  <div class="st"><div class="num tl">250k</div><p>users in 6 months</p></div>
  <div class="st"><div class="num tl">$80M</div><p>from Wix, upfront</p></div>
  <div class="st"><div class="num">8</div><p>people on the team</p></div>
</div>
""", anims=[(".broll", "fade", 0.3, .8), (".st@0", "riseX", 0.06, None), (".st@1", "riseX", 0.12, None),
            (".st@2", "riseX", 0.6, None), (".st@3", "riseX", 0.74, None), (".st@4", "riseX", 0.9, None)]))

# 15 ── RULE 4 · meaningful ─────────────────────────────────────────────────
S.append(dict(id="s15", dark=True, rule=4, kick="THE UNKNOWN IS BIGGER THAN THE KNOWN", media={"kind": "bg"}, html='<div class="bgshade light"></div>' + rule_banner(4, "Chase meaningful things.") + f"""
<svg class="sky" width="1920" height="760" viewBox="0 0 1920 760" style="position:absolute;left:0;top:320px">
{stars(15, 140, 1920, 760)}
<circle class="known" cx="360" cy="430" r="150" fill="rgba(11,181,164,.18)" stroke="#0BB5A4" stroke-width="4"/>
<text x="360" y="440" text-anchor="middle" font-family="JetBrains Mono" font-size="30" fill="#0BB5A4">THE KNOWN</text>
<text class="unk" x="1300" y="140" font-family="JetBrains Mono" font-size="30" fill="#9FB3BD">THE UNKNOWN</text>
<path class="ln route" id="s15route" pathLength="1" d="M480 360 C800 200 1200 520 1780 200" fill="none" stroke="#0BB5A4" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 22"/>
</svg>
<svg class="plane" width="84" height="84" viewBox="0 0 64 64" style="position:absolute;left:0;top:0;color:#EAF2F5">{PLANE}</svg>
<div class="chip brave" style="left:1000px;top:964px;background:transparent">Piloting takes courage. Pilots fly where the map ends.</div>
""", anims=[(".known", "pop", 0.12, None), (".unk", "fade", 0.24, 1), (".route", "draw", 0.4, 6),
            (".plane", "ride", 0.4, ["#s15route", 6, 90]), (".brave", "rise", 0.82, None)]))

# 16 ── recap + question ────────────────────────────────────────────────────
S.append(dict(id="s16", dark=True, rule=5, kick="THE FOUR NEW RULES", html="""
<div class="h center">Which rule is <strong>yours</strong> this year?</div>
<div class="rules center">
  <div class="r"><span class="n">1</span>Own a piece of the work.</div>
  <div class="r"><span class="n">2</span>Learn to pilot the machine.</div>
  <div class="r"><span class="n">3</span>Sell outcomes, not hours.</div>
  <div class="r"><span class="n">4</span>Chase meaningful things.</div>
</div>
<div class="sub comments" style="left:0;width:1920px;max-width:none;text-align:center;top:900px">💬 Tell me in the comments.</div>
""", anims=[(".r@0", "rise", 0.04, None), (".r@1", "rise", 0.1, None), (".r@2", "rise", 0.16, None), (".r@3", "rise", 0.22, None),
            (".comments", "rise", 0.8, None)]))

# 17 ── CTA end card (centred) ───────────────────────────────────────────────
S.append(dict(id="s17", dark=True, rule=0, kick="JOIN THE COCKPIT", html=f"""
<div class="cta">
  <div class="cta-kicker mono">FREE FOR STUDENTS</div>
  <div class="cta-title">Delivery Pilot<br><span class="tl">on Skool</span></div>
  <div class="cta-sub">Train as a delivery pilot with us.</div>
  <div class="cta-row">
    <div class="cta-pill">🎓 Eventbrite meetups</div>
    <div class="cta-pill">🧑‍✈️ Skool community</div>
  </div>
  <div class="cta-link mono">skool.com/delivery-pilot-8938</div>
</div>
<svg width="1920" height="200" viewBox="0 0 1920 200" style="position:absolute;left:0;top:860px">
<path class="ln route" id="s17route" pathLength="1" d="M-60 150 C500 40 1400 40 1980 120" fill="none" stroke="#0BB5A4" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 18"/>
</svg>
<svg class="plane" width="72" height="72" viewBox="0 0 64 64" style="position:absolute;left:0;top:0;color:#EAF2F5">{PLANE}</svg>
<div class="sub bye" style="left:0;width:1920px;max-width:none;text-align:center;top:1000px;color:#EAF2F5;font-weight:700">See you in the cockpit.</div>
""", anims=[(".cta", "pop", 0.02, None), (".cta-title", "rise", 0.1, None), (".cta-pill@0", "rise", 0.45, None), (".cta-pill@1", "rise", 0.62, None),
            (".cta-link", "fade", 0.75, .6), (".route", "draw", 0.82, 3), (".plane", "ride", 0.82, ["#s17route", 3, 90]), (".bye", "rise", 0.86, None)]))

# ── word cues (v3): reveal on the spoken word. selector → cue, or a list of cues for repeated selectors (in order).
WORD_CUES = {
 "s01": {".bill": "w:proof", ".y1": ["w:1947", "w:today#2"], ".c1": ["w:hundred", "w:today#2"], ".c2": ["w:hundred", "w:today#2"],
         ".y2": "w:today#2", ".seg.wk": "w:today#2", ".seg.ow": "w:today#2"},
 "s02": {".split": "w:dead", ".t3": "w:dead", ".stamp": "w:ai", ".la": "w:together", ".lb": "w:together", ".promise": "w:four"},
 "s02i": {".avatar": "w:im", ".wave": "w:im", ".fullname": "w:united", ".worked": "w:worked", ".k1": "w:ibm", ".k2": "w:microsoft", ".k3": "w:goldman",
          ".k4": "w:accenture", ".k5": "w:capgemini", ".more": "w:more", ".d1": "w:more", ".d2": "w:more", ".d3": "w:more", ".c3": "w:build", ".mission": "w:adapt"},
 "s03": {".col@0": "w:2050", ".col@1": "w:fifty", ".col@2": "w:forty", ".col@3": "w:forty#2", ".gs": "w:goldman"},
 "s04": {".k1": "w:block", ".c1": "w:cut", ".k2": "w:gross", ".c2": "w:up", ".chip": "w:analysts"},
 "s05": {".ln": "w:every", ".notenough": "w:own"},
 "s06": {".slice": "w:stake", ".e1": "w:ecolab", ".e2": "w:average", ".c1": "w:walked", ".s1": "w:same"},
 "s07": {".r1": "w:since", ".r1 .hb": "w:produced", ".r2": "w:company", ".r2 .hb": "w:rose", ".r3": "w:median", ".r3 .hb": "w:two"},
 "s08": {".own-bar .top": "w:top", ".own-bar .mid": "w:eighty", ".own-bar .bot": "w:bottom", ".loop": "w:nothing"},
 "s09": {".ln.s": "w:knows", ".plane": "w:knows", ".dest": "w:arrive", ".ts": "w:arrive", ".ln.w": "w:doesnt", ".tw": "w:circles"},
 "s10": {".m1": "w:senior", ".m2": "w:entry", ".m3": "w:harvard", ".m4": "w:blindly"},
 "s11": {".water": "w:machines", ".w1": "w:ibm", ".w2": "w:shopify", ".w3": "w:stop"},
 "s12": {".cmp.old": "w:not", ".cmp .x": "w:hours", ".l1": "w:salesforce", ".l2": "w:nothing", ".l3": "w:intercom", ".l4": "w:hubspot"},
 "s13": {".broll": "w:lovable", ".v1": "w:million", ".v2": "w:app", ".v3": "w:downloads"},
 "s14": {".st@0": "w:founder", ".st@1": "w:outside", ".broll": "w:public", ".st@2": "w:quarter", ".st@3": "w:wix", ".st@4": "w:team"},
 "s15": {".known": "w:known", ".unk": "w:unknown", ".route": "w:reaching", ".plane": "w:reaching", ".brave": "w:courage"},
 "s16": {".r@0": "w:own", ".r@1": "w:learn", ".r@2": "w:sell", ".r@3": "w:chase", ".comments": "w:tell"},
 "s17": {".cta-title": "w:join", ".cta-pill@0": "w:eventbrite", ".cta-pill@1": "w:community", ".cta-link": "w:community", ".route": "w:see", ".plane": "w:see", ".bye": "w:see"},
}

for _sc in S:
    _map = WORD_CUES.get(_sc["id"], {})
    _seen = {}
    _new = []
    for sel, kind, cue, extra in _sc["anims"]:
        c = _map.get(sel)
        if isinstance(c, list):
            i = _seen.get(sel, 0)
            _seen[sel] = i + 1
            c = c[i] if i < len(c) else None
        _new.append((sel, kind, c or cue, extra))
    _sc["anims"] = _new
