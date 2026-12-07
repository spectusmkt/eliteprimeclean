"""Generates the 5 animated reels (1080x1920) as HTML. render-reels.js turns each into an MP4 with music.
Each reel declares its duration and music track in REELS (bottom)."""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "reels")
SITE = "../../assets/img/"
IMG = "../img/"
PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
SPK = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 0c.7 6.3 5.7 11.3 12 12-6.3.7-11.3 5.7-12 12-.7-6.3-5.7-11.3-12-12C6.3 11.3 11.3 6.3 12 0z"/></svg>'


def sp(x, y, s, d=0, cls="twinkle", extra=""):
    return f'<span class="sparkle {cls}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;--d:{d};{extra}">{SPK}</span>'


def burst(cx, cy, d, n=10, r=420, color="#fff"):
    import math
    out = []
    for k in range(n):
        a = 2 * math.pi * k / n
        out.append(sp(cx - 30, cy - 30, 60 if k % 2 else 40, d, "burst", f"--x:{math.cos(a)*r:.0f}px;--y:{math.sin(a)*r:.0f}px;color:{color}"))
    return "".join(out)


def scene(s, e, body, cls="", first=False, last=False):
    k = "scene" + (" first" if first else "") + (" last" if last else "")
    return f'<div class="{k} {cls}" style="--s:{s};--e:{e}">{body}</div>'


def cta(s, e, line1, line2="eliteprimeclean.com"):
    return scene(s, e, f"""
  <div class="cols"></div>
  {sp(820, 480, 110, s + .2)}{sp(760, 620, 50, s + .5)}{sp(150, 1280, 70, s + .8)}
  <div class="rpad" style="top:600px;text-align:center;left:90px;right:90px">
    <img class="zoom" src="{SITE}logo.png" style="height:180px;--d:{s + .1}" alt="">
    <p class="rl up" style="--d:{s + .4};margin-top:70px;color:#fff;font-size:58px;font-weight:600">{line1}</p>
    <div class="up" style="--d:{s + .7};margin-top:70px;position:relative;display:inline-block">
      <span class="ring" style="--d:{s + 1};position:absolute;inset:0;border-radius:999px;border:4px solid var(--gold)"></span>
      <span class="phone pulse" style="--d:{s + 1};font-size:70px;padding:28px 56px 28px 28px;background:var(--gold);color:var(--ink)"><i style="width:110px;height:110px;background:var(--ink);color:var(--gold)">{PHONE_SVG}</i>(973) 391-6392</span>
    </div>
    <p class="rl up" style="--d:{s + 1};margin-top:60px;font-size:44px">{line2}</p>
  </div>""", last=True)


def page(name, dur, scenes):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{name}</title>
<link rel="stylesheet" href="../build/shared.css"><link rel="stylesheet" href="../build/reels.css"></head>
<body><div class="reel" data-duration="{dur}">{''.join(scenes)}</div></body></html>"""


REELS = {}


def reel(name, dur, music, start, scenes):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name + ".html"), "w") as f:
        f.write(page(name, dur, scenes))
    REELS[name] = {"duration": dur, "music": music, "music_start": start}


# ------------------------------------------------------------------ R1 offer
reel("r1-offer-deep-clean", 16, "Carefree.mp3", 0, [
    scene(0, 4.2, f"""
  <div class="photo kb" style="background-image:url({IMG}scrub-glove.jpg);--d:0;--len:4.5"></div>
  <div class="shade"></div>
  <div class="rpad" style="top:900px">
    <p class="rk up" style="--d:.2">House cleaning</p>
    <p class="rh up" style="--d:.5;margin-top:30px">Planning a <em>deep clean?</em></p>
    <p class="rl up" style="--d:1.2;margin-top:40px;color:#fff">Read this first.</p>
  </div>""", first=True),
    scene(4, 9.4, f"""
  <div class="gold" style="position:absolute;inset:0"></div>
  {burst(540, 720, 4.5)}
  <div class="badge20 pop" style="--d:4.3;position:absolute;left:290px;top:420px;width:500px;height:500px"><b style="font-size:210px">20%</b><span style="font-size:50px">OFF</span></div>
  <div class="rpad" style="top:1080px;text-align:center;left:90px;right:90px">
    <p class="rh up" style="--d:5.1;font-size:118px">your <em style="color:var(--ink);text-decoration:underline;text-decoration-color:#fff;text-decoration-thickness:10px;text-underline-offset:18px">deep cleaning</em></p>
  </div>
  {sp(820, 300, 90, 5)}{sp(160, 1400, 60, 5.4)}""", cls="gold"),
    scene(9.2, 12.8, f"""
  <div class="cols"></div>
  <div class="rpad" style="top:700px">
    <p class="rk up" style="--d:9.4">How it works</p>
    <p class="rh up" style="--d:9.6;font-size:104px;margin-top:40px">when you sign up for <em>weekly or bi-weekly</em> cleaning.</p>
    <div class="up" style="--d:10.6;margin-top:60px"><span class="pill" style="font-size:44px;padding:16px 34px">6-month minimum commitment</span></div>
  </div>"""),
    cta(12.6, 16, "Call to claim your 20% off"),
])

# ------------------------------------------------------------------ R2 before / after wipe
def ba(s, e, before, after, title, sub):
    return scene(s, e, f"""
  <div class="cols"></div>
  <div class="rpad" style="top:230px"><p class="rk up" style="--d:{s + .1}">{sub}</p><p class="rh up" style="--d:{s + .3};font-size:96px;margin-top:20px">{title}</p></div>
  <div class="frame zoom" style="--d:{s + .2};left:70px;right:70px;top:620px;height:1000px">
    <img src="{IMG}{before}" alt="">
    <span class="label b">BEFORE</span>
    <div class="wipe" style="--d:{s + 1.3};position:absolute;inset:0"><img src="{IMG}{after}" alt=""><span class="label a">AFTER</span></div>
    <span class="sq-bar squeegee" style="--d:{s + 1.3}"></span>
  </div>
  {sp(900, 560, 80, s + 3)}{sp(110, 1580, 60, s + 3.3)}""")


reel("r2-before-after", 17, "Life_of_Riley.mp3", 0, [
    scene(0, 2.8, f"""
  <div class="cols"></div>
  {sp(800, 520, 120, .2)}{sp(720, 690, 50, .5)}
  <div class="rpad" style="top:760px">
    <p class="rk up" style="--d:.1">Elite Prime Clean</p>
    <p class="rh up" style="--d:.3;margin-top:30px;font-size:150px">Before <em>&amp;</em> after.</p>
    <p class="rl up" style="--d:.9;margin-top:40px">Real jobs. Real results.</p>
  </div>""", first=True),
    ba(2.6, 8.2, "ba-wood-before.jpg", "ba-wood-after.jpg", "Hardwood floor", "Deep cleaning"),
    ba(8, 13.8, "ba-bath-before.jpg", "ba-bath-after.jpg", "Bathroom", "Post-renovation"),
    cta(13.6, 17, "Your home is next."),
])

# ------------------------------------------------------------------ R3 standard vs deep
def item(txt, d, gold=False):
    c = "var(--gold)" if gold else "rgba(255,255,255,.12)"
    return f'<div class="left" style="--d:{d};display:flex;align-items:center;gap:30px;margin-top:34px"><span class="tick" style="--d:{d + .15};width:66px;height:66px;flex:none;border-radius:50%;background:{c};color:var(--ink);display:grid;place-items:center;font-size:38px;font-weight:700">✓</span><span style="font-size:50px;font-weight:500;color:#fff">{txt}</span></div>'


reel("r3-standard-vs-deep", 17, "Easy_Lemon.mp3", 0, [
    scene(0, 3.2, f"""
  <div class="cols"></div>
  {sp(820, 500, 110, .2)}
  <div class="rpad" style="top:700px">
    <p class="rk up" style="--d:.1">Cleaning 101</p>
    <p class="rh up" style="--d:.3;margin-top:30px;font-size:150px">Standard<br><span style="font-weight:300">vs.</span> <em>Deep.</em></p>
    <p class="rl up" style="--d:1;margin-top:40px">Which one do you need?</p>
  </div>""", first=True),
    scene(3, 7.6, f"""
  <div class="rpad" style="top:520px">
    <p class="rk up" style="--d:3.1">Standard cleaning</p>
    <p class="rh up" style="--d:3.3;font-size:100px;margin-top:24px">Keeps a clean home <em>clean.</em></p>
    <p class="rl up" style="--d:3.7;margin-top:24px">Weekly or every two weeks.</p>
    <div style="margin-top:30px">{item("Dusting, mirrors and glass", 4.1)}{item("Kitchen and bathrooms", 4.5)}{item("Vacuum and mop all floors", 4.9)}{item("Beds made, trash out", 5.3)}</div>
  </div>"""),
    scene(7.4, 12.6, f"""
  <div class="photo" style="background-image:url({IMG}scrub-glove.jpg);top:auto;height:420px;opacity:.55"></div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(180deg,var(--ink),transparent)"></div>
  <div class="rpad" style="top:420px">
    <p class="rk up" style="--d:7.5">Deep cleaning</p>
    <p class="rh up" style="--d:7.7;font-size:100px;margin-top:24px">Everything in Standard, <em>plus:</em></p>
    <div style="margin-top:30px">{item("Baseboards and trim, by hand", 8.3, True)}{item("Grout and soap scum", 8.7, True)}{item("Degreased stovetop", 9.1, True)}{item("Descaled fixtures", 9.5, True)}</div>
  </div>"""),
    scene(12.4, 14.4, f"""
  <div class="gold" style="position:absolute;inset:0"></div>
  {burst(540, 760, 12.6, 8, 360)}
  <div class="badge20 pop" style="--d:12.5;position:absolute;left:340px;top:460px;width:400px;height:400px"><b style="font-size:160px">20%</b><span>OFF</span></div>
  <div class="rpad" style="top:1000px;text-align:center;left:90px;right:90px">
    <p class="rh up" style="--d:12.9;font-size:88px">your deep cleaning</p>
    <p class="rl up" style="--d:13.2;margin-top:24px;color:var(--ink);font-size:44px">with a weekly or bi-weekly plan · 6-month minimum</p>
  </div>""", cls="gold"),
    cta(14.2, 17, "Book your clean today"),
])

# ------------------------------------------------------------------ R4 commercial
def word(s, e, img, txt, pos="center", kb="kb"):
    return scene(s, e, f"""
  <div class="photo {kb}" style="background-image:url({img});background-position:{pos};--d:{s};--len:{e - s + .5}"></div>
  <div class="shade"></div>
  <div class="rpad" style="top:1080px"><p class="rh up" style="--d:{s + .2};font-size:150px">{txt}</p></div>""")


reel("r4-commercial", 17, "Wallpaper.mp3", 0, [
    scene(0, 2.4, f"""
  <div class="photo kb" style="background-image:url({SITE}commercial-hero.jpg);--d:0;--len:3"></div><div class="shade"></div>
  <div class="rpad" style="top:930px">
    <p class="rk up" style="--d:.1">Commercial cleaning · NJ · NY · PA</p>
    <p class="rh up" style="--d:.3;margin-top:30px;font-size:120px">We clean the spaces <em>your people use.</em></p>
  </div>""", first=True),
    word(2.2, 3.9, f"{SITE}choose-commercial.jpg", "Offices<em>.</em>"),
    word(3.7, 5.4, f"{SITE}commercial-wide.jpg", "Warehouse <em>offices.</em>", "60% 30%", "kb2"),
    word(5.2, 6.9, f"{IMG}lobby-mop.jpg", "Gyms <em>&amp; venues.</em>"),
    scene(6.7, 11.2, f"""
  <div class="cols"></div>
  <div class="rpad" style="top:420px">
    <p class="rk up" style="--d:6.8">Why teams switch to us</p>
    <div style="margin-top:40px">{item("Our own in-house crew", 7.2, True)}{item("Background-checked", 7.6, True)}{item("Same crew, same time", 8.0, True)}{item("Scope in writing", 8.4, True)}{item("Owner checks the work", 8.8, True)}</div>
    <p class="rl up" style="--d:9.5;margin-top:60px;color:#fff">Trusted by <b style="color:var(--gold)">Red Bull facilities</b> in NJ, NY &amp; PA.</p>
  </div>"""),
    scene(11, 14.2, f"""
  <div class="gold" style="position:absolute;inset:0"></div>
  {burst(540, 820, 11.3, 8, 380)}
  <div class="rpad" style="top:600px;text-align:center;left:90px;right:90px">
    <p class="rk up" style="--d:11.1">Book today</p>
    <p class="rh up" style="--d:11.3;margin-top:30px;font-size:140px">Free <em>walkthrough.</em></p>
    <p class="rh up" style="--d:11.8;margin-top:20px;font-size:110px">No minimum.</p>
  </div>""", cls="gold"),
    cta(14, 17, "Let’s walk your building"),
])

# ------------------------------------------------------------------ R5 reviews
def quote(s, e, txt, who, what):
    return scene(s, e, f"""
  <div class="cols"></div>
  <div class="rpad" style="top:520px">
    <span class="stars up" style="--d:{s + .1};font-size:70px">★★★★★</span>
    <p class="up" style="--d:{s + .3};margin-top:40px;font-size:74px;line-height:1.28;font-weight:600;letter-spacing:-.02em;color:#fff">“{txt}”</p>
    <p class="up" style="--d:{s + .9};margin-top:50px;font-size:44px;font-weight:600;color:#fff">{who}</p>
    <p class="rl up" style="--d:{s + 1};font-size:36px">{what}</p>
  </div>""")


reel("r5-reviews", 17, "Inspired.mp3", 0, [
    scene(0, 3.4, f"""
  <div class="cols"></div>
  {sp(800, 420, 110, .4)}{sp(200, 1350, 70, .8)}
  <div class="rpad" style="top:560px;text-align:center;left:90px;right:90px">
    <p class="rk up" style="--d:.1">What clients say</p>
    <p class="zoom" style="--d:.3;font-size:340px;font-weight:800;letter-spacing:-.06em;line-height:1;color:#fff;margin-top:30px">4.9</p>
    <p class="stars up" style="--d:.8;font-size:90px">★★★★★</p>
    <p class="rl up" style="--d:1.1;margin-top:30px">from 148 Google reviews</p>
  </div>""", first=True),
    quote(3.2, 6.8, "Highly professional, punctual, reliable, and attentive to <span style=\"color:var(--gold)\">every detail.</span>", "Márcia B.", "Google review"),
    quote(6.6, 10.2, "There was sawdust all over the floors and they got it <span style=\"color:var(--gold)\">ALL out in one day.</span>", "Patrick K.", "Deep clean before moving in"),
    quote(10, 13.8, "Elite Prime Clean and the owner, Geovana, are <span style=\"color:var(--gold)\">in a rare tier.</span>", "Jake Lee", "Managed 230+ vacation rentals"),
    cta(13.6, 17, "Join our happy clients"),
])

with open(os.path.join(OUT, "reels.json"), "w") as f:
    json.dump(REELS, f, indent=2)
print("reels written to", OUT)
