"""Generates the 10 static posts (single images and carousels) as HTML.
Each <section class="slide"> becomes one 1080x1350 PNG (see render-posts.js)."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "posts")
SITE = "../../assets/img/"
IMG = "../img/"
PHONE = "(973) 391-6392"
PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
SPK = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 0c.7 6.3 5.7 11.3 12 12-6.3.7-11.3 5.7-12 12-.7-6.3-5.7-11.3-12-12C6.3 11.3 11.3 6.3 12 0z"/></svg>'


def spark(x, y, s, op=1):
    return f'<span class="sparkle" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{op}">{SPK}</span>'


def phone(label=PHONE):
    return f'<span class="phone"><i>{PHONE_SVG}</i>{label}</span>'


def brand(theme, n=None, total=None, web=True):
    logo = f'<img src="{SITE}logo.png" alt="">' if theme in ("dark", "photo") else f'<span class="chip"><img src="{SITE}logo.png" alt=""></span>'
    right = f'<span class="count">{n} / {total}</span>' if n else ("<span>eliteprimeclean.com</span>" if web else "")
    return f'<div class="brand">{logo}{right}</div>'


def page(title, slides):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="../build/shared.css"></head><body>
{''.join(slides)}
</body></html>"""


def write(name, slides):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name + ".html"), "w") as f:
        f.write(page(name, slides))


# ---------------------------------------------------------------- 01 offer
write("01-offer-deep-clean", [f"""
<section class="slide gold">
  <div class="photo" style="background-image:url({IMG}scrub-glove.jpg);height:640px;bottom:auto;"></div>
  <div style="position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(18,18,21,.55),transparent 35%,transparent 70%,rgba(201,165,100,.9) 100%)"></div>
  {spark(940,500,80)}{spark(890,610,36,.9)}
  <div style="position:absolute;left:84px;top:84px"><span class="kicker" style="color:#fff">Limited offer</span></div>
  <div style="position:absolute;right:84px;top:70px"><span class="chip" style="background:var(--ink);border-radius:14px;padding:10px 16px;display:inline-flex"><img src="{SITE}logo.png" style="height:52px" alt=""></span></div>
  <div class="badge20" style="position:absolute;left:84px;top:410px;width:360px;height:360px;transform:rotate(-8deg)"><b style="font-size:150px">20%</b><span>OFF</span></div>
  <div class="pad" style="top:850px;padding-top:0">
    <h1 style="font-size:92px">your deep cleaning</h1>
    <p class="lead" style="margin-top:18px;color:var(--ink);font-size:36px">when you sign up for weekly or bi-weekly cleaning.</p>
    <div style="margin-top:26px;display:flex;align-items:center;gap:26px;flex-wrap:wrap">{phone()}<span class="pill">6-month minimum</span></div>
  </div>
  <div class="brand"><span style="font-weight:600">eliteprimeclean.com</span><span>House cleaning · NJ · NY · PA</span></div>
</section>"""])

# ---------------------------------------------------------------- 02 standard checklist (carousel)
def list_slide(n, total, kicker, title, items, theme="cream", note=""):
    return f"""
<section class="slide {theme}">
  <div class="big-num" style="right:-30px;top:40px;font-size:520px">{n:02d}</div>
  <div class="pad">
    <span class="kicker">{kicker}</span>
    <div class="spacer"></div>
    <h2 style="margin:0 0 60px;font-size:96px">{title}</h2>
    <ul class="check" style="gap:30px">{''.join(f'<li style="font-size:42px">{i}</li>' for i in items)}</ul>
    <div class="spacer"></div><div style="height:90px"></div>
    {f'<p class="lead" style="margin-top:40px;font-size:30px">{note}</p>' if note else ''}
  </div>
  {brand(theme, n, total)}
</section>"""

write("02-carousel-standard-checklist", [
f"""
<section class="slide dark photo-slide">
  <div class="photo" style="background-image:url({SITE}residential-hero.jpg)"></div><div class="shade"></div>
  {spark(900,110,80)}{spark(850,220,36,.8)}
  <div class="pad">
    <div class="spacer"></div>
    <span class="kicker">House cleaning</span>
    <h1 style="margin:24px 0 30px">What’s in our <em>Standard</em> clean?</h1>
    <p class="lead">The same checklist, every visit. Swipe to see it room by room.</p>
    <div style="margin-top:44px"><span class="swipe">Swipe</span></div>
    <div style="height:90px"></div>
  </div>
  {brand("photo", 1, 5)}
</section>""",
list_slide(2, 5, "Every room", "Top to bottom,<br><em>every room.</em>", [
    "Dust surfaces, shelves and décor", "Dust ceiling fans and light fixtures", "Mirrors and glass, streak-free",
    "Empty trash, replace liners", "Vacuum carpets and rugs", "Sweep, vacuum and mop all floors"]),
list_slide(3, 5, "Kitchen", "The heart of <em>the home.</em>", [
    "Sanitize countertops and backsplash", "Shine sink and faucet", "Wipe outside of all appliances",
    "Clean stovetop surface", "Inside and outside of microwave", "Sweep and mop floor"]),
list_slide(4, 5, "Bathrooms", "Spotless, <em>disinfected.</em>", [
    "Toilet inside, outside, base and behind", "Scrub and disinfect shower / tub", "Sink, faucet and countertop",
    "Polish mirror, wipe tile", "Fold towels, empty trash", "Sweep and mop floor"]),
f"""
<section class="slide gold">
  {spark(880,90,100)}{spark(820,230,44,.8)}
  <div class="pad">
    <span class="kicker">Bedrooms &amp; living + more</span>
    <h2 style="margin:26px 0 40px">Beds made. Surfaces dusted. <em>Floors done.</em></h2>
    <p class="lead" style="color:var(--ink)">Same crew, same time, same checklist, every visit. Add the oven, fridge or windows anytime.</p>
    <div class="spacer"></div>
    <p class="lead" style="color:var(--ink);font-weight:600;margin-bottom:22px">Book your recurring clean:</p>
    <div>{phone()}</div>
    <div style="height:120px"></div>
  </div>
  {brand("gold", 5, 5)}
</section>"""])

# ---------------------------------------------------------------- 03 standard vs deep (carousel)
write("03-carousel-standard-vs-deep", [
f"""
<section class="slide dark">
  <div class="cols"></div>
  {spark(880,120,90)}{spark(830,250,40,.8)}
  <div class="pad">
    <span class="kicker">Cleaning 101</span>
    <div class="spacer"></div>
    <h1>Standard <span class="thin">vs.</span><br><em>Deep</em> cleaning.</h1>
    <p class="lead" style="margin-top:34px;max-width:820px">Which one does your home need? Here’s the difference.</p>
    <div style="margin-top:44px"><span class="swipe">Swipe</span></div>
    <div style="height:110px"></div>
  </div>
  {brand("dark", 1, 4)}
</section>""",
f"""
<section class="slide cream">
  <div class="pad">
    <span class="kicker">Standard cleaning</span>
    <h2 style="margin:26px 0 20px">Keeps a clean home <em>clean.</em></h2>
    <p class="lead" style="margin-bottom:46px">Weekly or every two weeks. Best for homes that are already in good shape.</p>
    <ul class="check">
      <li>Dusting, mirrors and glass</li><li>Kitchen counters, sink and appliance fronts</li>
      <li>Bathrooms disinfected</li><li>Vacuum and mop all floors</li><li>Beds made, trash out</li>
    </ul>
  </div>
  {brand("cream", 2, 4)}
</section>""",
f"""
<section class="slide dark">
  <div class="photo" style="background-image:url({IMG}scrub-glove.jpg);top:auto;height:420px;"></div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(180deg,var(--ink),rgba(18,18,21,.2) 60%,rgba(18,18,21,.6))"></div>
  <div class="pad">
    <span class="kicker">Deep cleaning</span>
    <h2 style="margin:26px 0 20px">Everything in Standard, <em>plus the details.</em></h2>
    <p class="lead" style="margin-bottom:40px">Best for a first visit, a seasonal reset, or a home that hasn’t been cleaned professionally in a while.</p>
    <ul class="check">
      <li>Baseboards, doors and trim, by hand</li><li>Grout, soap scum and hard water</li>
      <li>Degreased stovetop and backsplash</li><li>Showerheads and fixtures descaled</li>
    </ul>
  </div>
  {brand("dark", 3, 4)}
</section>""",
f"""
<section class="slide gold">
  {spark(880,90,100)}{spark(820,230,44,.8)}
  <div class="pad">
    <span class="kicker">Our tip</span>
    <h2 style="margin:26px 0 34px">Start with a deep clean. <em>Keep it with Standard.</em></h2>
    <div class="card" style="background:var(--ink);border:0;color:#fff;display:flex;gap:40px;align-items:center">
      <div class="badge20" style="width:230px;height:230px;box-shadow:none;background:var(--gold);color:var(--ink);flex:none"><b style="font-size:96px">20%</b><span style="font-size:26px;color:var(--ink)">OFF</span></div>
      <p style="font-size:36px;line-height:1.35;font-weight:500">20% off your deep cleaning when you sign up for weekly or bi-weekly cleaning.<br><span style="color:var(--gold-l);font-size:28px">6-month minimum commitment.</span></p>
    </div>
    <div class="spacer"></div>
    <div>{phone()}</div>
    <div style="height:120px"></div>
  </div>
  {brand("gold", 4, 4)}
</section>"""])

# ---------------------------------------------------------------- 04 review (single)
write("04-review-mariana", [f"""
<section class="slide cream">
  <div style="position:absolute;left:0;top:0;width:100%;height:470px;background:url({SITE}choose-residential.jpg) center/cover"></div>
  <div style="position:absolute;left:0;top:0;width:100%;height:470px;background:linear-gradient(180deg,rgba(248,245,239,0) 40%,var(--cream))"></div>
  <div class="pad" style="top:330px">
    <div class="card" style="padding:64px 64px 56px;box-shadow:0 30px 60px rgba(18,18,21,.12)">
      <div style="display:flex;justify-content:space-between;align-items:center"><span class="stars">★★★★★</span><span style="font-size:24px;color:var(--muted);font-weight:500">Google review</span></div>
      <p style="font-size:46px;line-height:1.35;font-weight:600;letter-spacing:-.02em;margin:34px 0 40px">“They went above and beyond, making my home look and <span style="color:var(--gold-d)">smell amazing.</span>”</p>
      <p style="font-size:30px;font-weight:600">Mariana R. L.</p>
      <p style="font-size:24px;color:var(--muted)">Home cleaning client</p>
    </div>
    <p class="lead" style="margin-top:40px;font-size:32px"><b style="color:var(--ink)">4.9★</b> from 148 Google reviews</p>
  </div>
  {brand("cream")}
</section>"""])

# ---------------------------------------------------------------- 05 commercial quote process (carousel)
steps = [("We walk the building", "Your walkthrough is free, anytime. We visit the site with you, in person."),
         ("We count what matters", "Restrooms, break rooms, desks, and we note your floor types."),
         ("You set the schedule", "Days and times around your shifts, deliveries and visitors."),
         ("Crew hours + supplies", "Your quote is built from your actual space, not a guess."),
         ("Scope in writing", "What gets cleaned and when, on paper. Same crew, same time, every visit.")]
slides = [f"""
<section class="slide dark photo-slide">
  <div class="photo" style="background-image:url({SITE}commercial-hero.jpg)"></div><div class="shade"></div>
  {spark(900,110,80)}
  <div class="pad">
    <div class="spacer"></div>
    <span class="kicker">Commercial cleaning</span>
    <h1 style="margin:24px 0 30px;font-size:100px">How we build your <em>cleaning quote.</em></h1>
    <p class="lead">5 steps. No guesswork. A written scope based on your building.</p>
    <div style="margin-top:44px"><span class="swipe">Swipe</span></div>
    <div style="height:90px"></div>
  </div>
  {brand("photo", 1, 7)}
</section>"""]
for i, (t, d) in enumerate(steps, 1):
    theme = "cream" if i % 2 else "dark"
    slides.append(f"""
<section class="slide {theme}">
  <div class="big-num" style="right:-20px;bottom:120px;font-size:640px">{i}</div>
  <div class="pad">
    <span class="kicker">Step {i} of 5</span>
    <div class="spacer"></div>
    <h2 style="font-size:118px;max-width:880px">{t}</h2>
    <p class="lead" style="margin-top:40px;max-width:800px;font-size:44px">{d}</p>
    <div class="spacer"></div><div style="height:90px"></div>
  </div>
  {brand(theme, i + 1, 7)}
</section>""")
slides.append(f"""
<section class="slide gold">
  {spark(880,90,100)}{spark(820,230,44,.8)}
  <div class="pad">
    <span class="kicker">Offices · Warehouse offices · Gyms · Venues</span>
    <h2 style="margin:30px 0 30px;font-size:96px">Free walkthrough. <em>No minimum.</em></h2>
    <p class="lead" style="color:var(--ink)">In-house crew, background-checked. Trusted by Red Bull facilities in NJ, NY and PA.</p>
    <div class="spacer"></div>
    <div>{phone()}</div>
    <div style="height:120px"></div>
  </div>
  {brand("gold", 7, 7)}
</section>""")
write("05-carousel-commercial-quote", slides)

# ---------------------------------------------------------------- 06 commercial ad (single)
write("06-commercial-walkthrough", [f"""
<section class="slide dark photo-slide">
  <div class="photo" style="background-image:url({SITE}commercial-wide.jpg);background-position:60% 30%"></div><div class="shade"></div>
  <div class="cols"></div>
  {spark(890,100,90)}{spark(840,220,40,.8)}
  <div class="pad">
    <span class="tag">Free walkthrough</span>
    <div class="spacer"></div>
    <h1 style="font-size:100px">Offices that look ready <span class="thin">before your people arrive.</span></h1>
    <div style="display:flex;flex-wrap:wrap;gap:14px;margin:36px 0 40px">
      <span class="pill">No minimum</span><span class="pill">In-house crew</span><span class="pill">NJ · NY · PA</span>
    </div>
    <div>{phone()}</div>
    <div style="height:110px"></div>
  </div>
  {brand("photo")}
</section>"""])

# ---------------------------------------------------------------- 07 switch cleaners (carousel)
signs = [("No-shows and missed nights.", "You find out the next morning, when your team does."),
         ("A different face every week.", "Nobody knows your building, your alarm or your standards."),
         ("A checklist nobody follows.", "The same spots get skipped, again and again."),
         ("You’re the one checking the work.", "Inspecting the cleaners became part of your job."),
         ("Calls that go unanswered.", "When something’s wrong, you can’t reach anyone.")]
slides = [f"""
<section class="slide dark">
  <div class="cols"></div>
  {spark(880,120,90)}
  <div class="pad">
    <span class="kicker">For office managers</span>
    <div class="spacer"></div>
    <h1 style="font-size:104px"><em>5 signs</em> it’s time to switch cleaning companies.</h1>
    <div style="margin-top:50px"><span class="swipe">Swipe</span></div>
    <div style="height:110px"></div>
  </div>
  {brand("dark", 1, 7)}
</section>"""]
for i, (t, d) in enumerate(signs, 1):
    slides.append(f"""
<section class="slide cream">
  <div class="big-num" style="right:-10px;top:30px;font-size:560px">{i}</div>
  <div class="pad">
    <span class="kicker">Sign {i} of 5</span>
    <div class="spacer"></div>
    <h2 style="font-size:116px;max-width:900px">{t}</h2>
    <p class="lead" style="margin-top:40px;max-width:820px;font-size:44px">{d}</p>
    <div class="spacer"></div><div style="height:90px"></div>
  </div>
  {brand("cream", i + 1, 7)}
</section>""")
slides.append(f"""
<section class="slide dark">
  {spark(880,90,100)}
  <div class="pad">
    <span class="kicker">With Elite Prime Clean</span>
    <h2 style="margin:26px 0 46px">The fix: a crew that <em>shows up.</em></h2>
    <ul class="check">
      <li>Our own in-house crew, no subcontractors</li><li>Same crew, same time, every visit</li>
      <li>Your scope in writing</li><li>An owner who checks the work on site</li>
    </ul>
    <div class="spacer"></div>
    <div>{phone()}</div>
    <div style="height:120px"></div>
  </div>
  {brand("dark", 7, 7)}
</section>""")
write("07-carousel-switch-cleaners", slides)

# ---------------------------------------------------------------- 08 before / after (single)
write("08-before-after-renovation", [f"""
<section class="slide dark">
  <div class="pad" style="padding-bottom:0">
    <span class="kicker">Post-renovation cleanup</span>
    <h2 style="margin:22px 0 0;font-size:80px">Real job. <em>Real result.</em></h2>
  </div>
  <div style="position:absolute;left:60px;right:60px;top:330px;height:600px;border-radius:26px;overflow:hidden;background:url({SITE}ba-bathroom.jpg) center/cover;box-shadow:0 30px 60px rgba(0,0,0,.5)"></div>
  <div class="pad" style="top:970px;padding-top:0">
    <p style="font-size:34px;line-height:1.4;color:#e9e6df;font-weight:500">“There was sawdust all over the floors and they managed to get it <span style="color:var(--gold)">ALL out in one day.</span>”</p>
    <p style="font-size:24px;color:var(--soft);margin-top:14px">★★★★★ Patrick K., Google review</p>
  </div>
  {brand("dark")}
</section>"""])

# ---------------------------------------------------------------- 09 airbnb (carousel)
write("09-carousel-airbnb-hosts", [
f"""
<section class="slide dark photo-slide">
  <div class="photo" style="background-image:url({SITE}choose-residential.jpg)"></div><div class="shade"></div>
  {spark(900,110,80)}
  <div class="pad">
    <div class="spacer"></div>
    <span class="kicker">Airbnb &amp; vacation rentals</span>
    <h1 style="margin:24px 0 30px;font-size:100px">Your next 5-star review starts at <em>turnover.</em></h1>
    <div style="margin-top:20px"><span class="swipe">Swipe</span></div>
    <div style="height:100px"></div>
  </div>
  {brand("photo", 1, 4)}
</section>""",
f"""
<section class="slide cream">
  <div class="pad">
    <span class="kicker">Turnover cleaning</span>
    <h2 style="margin:26px 0 50px">Between check-out and <em>check-in.</em></h2>
    <ul class="check">
      <li>Our own in-house crew, never app workers</li><li>The same checklist every turnover</li>
      <li>Beds made, bathrooms spotless, kitchen reset</li><li>Products included or not: you choose</li>
      <li>We speak English, Español, Português</li>
    </ul>
  </div>
  {brand("cream", 2, 4)}
</section>""",
f"""
<section class="slide dark">
  <div class="pad">
    <span class="kicker">From a property manager</span>
    <div class="spacer"></div><div class="stars" style="margin-bottom:30px">★★★★★</div>
    <p style="font-size:60px;line-height:1.3;font-weight:600;color:#fff;letter-spacing:-.02em">“I’ve worked with more than 60 cleaning companies across 7 states. Elite Prime Clean and the owner, Geovana, are <span style="color:var(--gold)">in a rare tier.</span>”</p>
    <p style="font-size:30px;font-weight:600;color:#fff;margin-top:44px">Jake Lee</p>
    <p style="font-size:26px;color:var(--soft)">Google review · 230+ vacation rentals managed</p>
    <div class="spacer"></div><div style="height:90px"></div>
  </div>
  {brand("dark", 3, 4)}
</section>""",
f"""
<section class="slide gold">
  {spark(880,90,100)}{spark(820,230,44,.8)}
  <div class="pad">
    <span class="kicker">Hosts &amp; property managers</span>
    <h2 style="margin:26px 0 30px">One call to set up <em>your properties.</em></h2>
    <p class="lead" style="color:var(--ink)">Northern NJ · New York · Lehigh Valley, PA</p>
    <div class="spacer"></div>
    <div>{phone()}</div>
    <div style="height:120px"></div>
  </div>
  {brand("gold", 4, 4)}
</section>"""])

# ---------------------------------------------------------------- 10 meet the owner (single)
write("10-meet-geovana", [f"""
<section class="slide dark">
  <div class="cols"></div>
  <div style="position:absolute;left:84px;top:150px;width:440px;height:550px;border-radius:26px;overflow:hidden;box-shadow:0 0 0 2px rgba(201,165,100,.6),24px 24px 0 -2px rgba(201,165,100,.25)"><img src="{SITE}geovana-avatar.svg" style="width:100%;height:100%;object-fit:cover" alt=""></div>
  <div style="position:absolute;left:580px;right:84px;top:150px">
    <span class="kicker">Meet the owner</span>
    <p class="signature" style="font-size:118px;line-height:1;margin:26px 0 10px">Geovana</p>
    <p style="font-size:30px;color:var(--soft)">Owner · Elite Prime Clean<br>Serving NJ, NY &amp; PA since 2009</p>
  </div>
  <div class="pad" style="top:760px;padding-top:0">
    <p style="font-size:52px;line-height:1.25;font-weight:600;color:#fff;letter-spacing:-.02em"><span style="color:var(--gold);font-size:90px;line-height:0;vertical-align:-30px">“</span>I want to make sure they see me and know that I’m there.”</p>
    <div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:40px">
      <span class="pill">Woman-owned</span><span class="pill">In-house crew</span><span class="pill">English · Español · Português</span>
    </div>
  </div>
  {brand("dark")}
</section>"""])


# ---------------------------------------------------------------- 11 christmas (single, post Dec 25)
import math, random
random.seed(25)
snow = "".join(spark(random.randint(20, 1040), random.randint(20, 1300), random.choice([14, 18, 22, 28, 36]), round(random.uniform(.25, .8), 2)) for _ in range(46))
ring = "".join(spark(540 + 330 * math.cos(2 * math.pi * k / 28) - (22 if k % 2 else 14), 520 + 330 * math.sin(2 * math.pi * k / 28) - (22 if k % 2 else 14), 44 if k % 2 else 28) for k in range(28))
write("11-christmas", [f"""
<section class="slide dark">
  <div class="cols"></div>
  {snow}
  <div style="position:absolute;left:190px;top:170px;width:700px;height:700px;border-radius:50%;border:2px solid rgba(201,165,100,.35);box-shadow:0 0 120px rgba(201,165,100,.18) inset"></div>
  {ring}
  <div style="position:absolute;left:0;right:0;top:330px;text-align:center">
    <p class="kicker" style="justify-content:center;color:var(--gold-l)">Season’s greetings</p>
    <p class="signature" style="font-size:150px;line-height:1;margin-top:20px">Merry<br>Christmas</p>
    <p style="font-size:25px;color:var(--soft);margin-top:12px;letter-spacing:.06em">Feliz Navidad · Feliz Natal</p>
  </div>
  <div style="position:absolute;left:90px;right:90px;top:930px;text-align:center">
    <p style="font-size:38px;line-height:1.45;color:#fff;font-weight:500">Thank you for letting us into your homes and businesses this year.<br>From our family to yours.</p>
    <p style="font-size:30px;color:var(--gold-l);margin-top:26px;font-weight:500">Geovana &amp; the Elite Prime Clean team</p>
  </div>
  {brand("dark")}
</section>"""])

# ---------------------------------------------------------------- 12 new year (single, post Dec 31)
random.seed(31)
def _free():
    while True:
        x, y = random.randint(10, 1060), random.randint(10, 1320)
        if (120 < y < 400 and 60 < x < 1020) or (860 < y < 1240 and 80 < x < 1000):
            continue
        return x, y
_pts = [_free() for _ in range(70)]
conf = "".join(
    f'<span style="position:absolute;left:{_pts[i][0]}px;top:{_pts[i][1]}px;width:{w}px;height:{h}px;background:{random.choice(["#121215","#fff","#9a7a3f","#fff8e6"])};opacity:{random.uniform(.35,.85):.2f};transform:rotate({random.randint(0,180)}deg);border-radius:3px"></span>'
    for i, (w, h) in enumerate([(random.choice([10, 14, 18]), random.choice([24, 30, 36])) for _ in range(70)]))
sparks = "".join(spark(*_free()[:2], random.choice([22, 30, 44, 60]), round(random.uniform(.5, 1), 2)) for _ in range(14)).replace('class="sparkle"', 'class="sparkle" data-c="1"')
write("12-new-year", [f"""
<section class="slide gold">
  {conf}
  <div style="position:absolute;inset:0;color:#fff">{sparks}</div>
  <div style="position:absolute;left:0;right:0;top:150px;text-align:center">
    <p class="kicker" style="justify-content:center">Cheers to a fresh start</p>
    <p class="signature" style="font-size:150px;line-height:1;margin-top:30px;color:var(--ink)">Happy New Year</p>
  </div>
  <div style="position:absolute;left:0;right:0;top:470px;text-align:center;font-size:400px;font-weight:800;letter-spacing:-.06em;line-height:.9;color:var(--ink)">20<span style="color:#fff">27</span></div>
  <div style="position:absolute;left:110px;right:110px;top:900px;text-align:center">
    <p style="font-size:48px;font-weight:700;letter-spacing:-.02em;line-height:1.25">New year. Fresh start.<br><span style="color:#fff">Clean slate.</span></p>
    <p style="font-size:34px;line-height:1.45;margin-top:22px;font-weight:500">Thank you for an amazing 2026. We can’t wait to keep your spaces shining.</p>
    <p style="font-size:28px;margin-top:20px;opacity:.8">Feliz Año Nuevo · Feliz Ano Novo</p>
  </div>
  {brand("gold")}
</section>"""])

print("posts written to", OUT)
