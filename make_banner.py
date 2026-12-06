import base64, io, random
from PIL import Image

# =====================================================================
#  Pastel-lavender CUTE banner  ->  assets/banner.svg
#  Put your pastel banner image at assets/banner.png, then run:
#      python make_banner.py
# =====================================================================
SRC, OUT = "assets/banner.png", "assets/banner.svg"
NAME = "Vidhi Garg"
TAG1, TAG2 = "> Better Code,", "> Bigger Dreams"

# rounded cute font (Fredoka Bold), cut down to just the letters we need and
# embedded, so it looks the same on every phone / laptop
FONT_B64 = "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"
ADV = {" ": 0.235, ",": 0.223, ">": 0.583, "B": 0.609, "C": 0.631, "D": 0.655, "G": 0.719, "V": 0.728, "a": 0.557, "d": 0.554, "e": 0.535, "g": 0.546, "h": 0.563, "i": 0.251, "m": 0.791, "o": 0.558, "r": 0.432, "s": 0.457, "t": 0.429}

im = Image.open(SRC).convert("RGB")
W = 1600
H = int(W * im.height / im.width)
im = im.resize((W, H))
buf = io.BytesIO()
im.save(buf, "JPEG", quality=80)
IMG_B64 = base64.b64encode(buf.getvalue()).decode()
S = W / 1600
rnd = random.Random(11)

def tw(txt, fs):
    return sum(ADV[c] for c in txt) * fs

# ---------------- NAME ----------------
FS, GAP = 124 * S, 2 * S
CX, BASE = W * 0.40, H * 0.47          # <- move the name: bigger CX = right, bigger BASE = lower
total = sum(ADV[c] * FS + GAP for c in NAME) - GAP
left = CX - total / 2
x, idx, letters = left, 0, ""
for ch in NAME:
    if ch != " ":
        letters += (f'<g class="hop" style="animation-delay:{3.4 + idx * 0.09:.2f}s">'
                    f'<text class="nm" x="{x:.1f}" y="{BASE:.1f}" style="animation-delay:{0.3 + idx * 0.12:.2f}s">{ch}</text></g>')
        idx += 1
    x += ADV[ch] * FS + GAP

HEART = "M12 21C5 15 2 11 2 7.5 2 4.5 4.3 2.5 6.8 2.5 9 2.5 11 3.8 12 5.8 13 3.8 15 2.5 17.2 2.5 19.7 2.5 22 4.5 22 7.5 22 11 19 15 12 21Z"
SPARK = "M0,-10C1.5,-3 3,-1.5 10,0C3,1.5 1.5,3 0,10C-1.5,3 -3,1.5 -10,0C-3,-1.5 -1.5,-3 0,-10Z"

# big beating heart after the name
hx, hy = left + total + 22 * S, BASE - FS * 0.66
name_heart = (f'<g transform="translate({hx:.0f},{hy:.0f}) scale({1.9 * S:.2f})"><g class="pop"><path class="hb" fill="#f472b6" stroke="#fff" stroke-width="2.2" stroke-linejoin="round" d="{HEART}"/></g></g>')

# squiggle underline
sy, seg, amp = BASE + 50 * S, 26 * S, 8 * S
n = max(2, round(total / seg))
squig = f"M{left:.0f},{sy:.0f} q{seg / 2:.1f},{-amp * 2:.1f} {seg:.1f},0" + "".join(f" t{seg:.1f},0" for _ in range(n - 1))

# sparkles glued to the name
name_sparks = ""
for k, (sx, sy2, sc, col) in enumerate([
        (left - 34 * S, BASE - FS * 0.92, 1.5, "#fde68a"),
        (left + total * 0.50, BASE - FS * 1.12, 1.1, "#f9a8d4"),
        (left + total * 0.22, BASE + 78 * S, 0.9, "#c4b5fd"),
        (left + total + 70 * S, BASE - FS * 0.12, 1.3, "#fde68a")]):
    name_sparks += (f'<g transform="translate({sx:.0f},{sy2:.0f}) scale({sc * S:.2f})"><path class="sp" d="{SPARK}" fill="{col}" stroke="#fff" stroke-width="1.6" '
                    f'style="animation-delay:{k * 0.7:.1f}s"/></g>')

# ---------------- TERMINAL WINDOW (top-right) ----------------
bx, by, bw = W * 0.755, H * 0.075, W * 0.215
bh = max(H * 0.27, 150 * S)
tx = bx + 26 * S
y1, y2 = by + bh * 0.54, by + bh * 0.84
FSB = 28 * S
L1, L2 = tw(TAG1, FSB), tw(TAG2, FSB)
cur_h = 26 * S
box = (f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="{18 * S:.0f}" fill="#fff" fill-opacity=".58" stroke="#b79cf0" stroke-width="{2.4 * S:.1f}"/>'
       f'<circle cx="{bx + 22 * S:.0f}" cy="{by + 21 * S:.0f}" r="{5.5 * S:.1f}" fill="#f9a8d4"/>'
       f'<circle cx="{bx + 40 * S:.0f}" cy="{by + 21 * S:.0f}" r="{5.5 * S:.1f}" fill="#fde68a"/>'
       f'<circle cx="{bx + 58 * S:.0f}" cy="{by + 21 * S:.0f}" r="{5.5 * S:.1f}" fill="#a7f3d0"/>')

# ---------------- AMBIENT CUTE STUFF ----------------
def cloud(cx, cy, sc, dur, delay):
    e = lambda dx, dy, rx, ry: f'<ellipse cx="{cx + dx * sc:.0f}" cy="{cy + dy * sc:.0f}" rx="{rx * sc:.0f}" ry="{ry * sc:.0f}"/>'
    return (f'<g class="cl" style="animation-duration:{dur}s;animation-delay:-{delay}s" fill="#fff" fill-opacity=".5">'
            + e(0, 0, 70, 22) + e(-50, 8, 45, 16) + e(55, 8, 50, 17) + e(10, -14, 40, 18) + '</g>')
clouds = cloud(0, H * 0.13, S, 80, 20) + cloud(0, H * 0.27, 0.8 * S, 110, 70) + cloud(0, H * 0.06, 0.6 * S, 140, 40)

bokeh = ""
for _ in range(7):
    bokeh += (f'<circle class="bk" cx="{rnd.randint(40, W - 40)}" cy="{rnd.randint(int(H * .1), int(H * .85))}" r="{rnd.randint(14, 42) * S:.0f}" '
              f'fill="#fff" fill-opacity="{rnd.choice([.16, .2, .26])}" style="animation-duration:{rnd.randint(6, 10)}s;animation-delay:-{rnd.randint(0, 8)}s"/>')

stars, k = "", 0
while k < 22:
    sx, sy3 = rnd.randint(20, W - 20), rnd.randint(10, int(H * 0.62))
    if sx > bx - 24 * S and sy3 < by + bh + 24 * S:
        continue
    sc = rnd.choice([.5, .7, .9, 1.1]) * S
    col = rnd.choice(["#ffffff", "#ffffff", "#fde68a", "#f9a8d4", "#c4b5fd"])
    stars += (f'<g transform="translate({sx},{sy3}) scale({sc:.2f})"><path class="sp" d="{SPARK}" fill="{col}" stroke="#d8c8ff" stroke-width="1" '
              f'style="animation-delay:-{rnd.uniform(0, 3):.1f}s;animation-duration:{rnd.choice([2.4, 3, 3.6])}s"/></g>')
    k += 1

petals = ""
for _ in range(14):
    px = rnd.randint(0, W)
    petals += (f'<ellipse class="pt" cx="{px}" cy="-12" rx="{rnd.choice([5, 6, 7]) * S:.1f}" ry="{rnd.choice([3, 3.5]) * S:.1f}" fill="{rnd.choice(["#fbcfe8", "#f9a8d4", "#e9d5ff", "#ffffff"])}" '
               f'style="--dx:{rnd.randint(-120, 160)}px;animation-duration:{rnd.randint(9, 15)}s;animation-delay:-{rnd.randint(0, 14)}s"/>')

hearts = ""
for _ in range(8):
    hs = rnd.choice([.55, .7, .85]) * S
    hearts += (f'<g transform="translate({rnd.randint(30, W - 60)},{int(H * 0.93)}) scale({hs:.2f})"><path class="rs" d="{HEART}" '
               f'fill="{rnd.choice(["#f9a8d4", "#f472b6", "#c4b5fd", "#ffffff"])}" '
               f'style="--dx:{rnd.randint(-40, 40)}px;animation-duration:{rnd.randint(7, 11)}s;animation-delay:-{rnd.randint(0, 10)}s"/></g>')

css = """
@font-face{font-family:'FredokaCute';src:url(data:font/woff2;base64,@FONT@) format('woff2');font-weight:700}
.nm,.tb{font-family:'FredokaCute','Fredoka','Comic Sans MS','Trebuchet MS',sans-serif;font-weight:700}

/* ---------- name: jelly drop-in, then a little hop-wave ---------- */
.nm{font-size:@FS@px;fill:url(#ng);stroke:#fff;stroke-width:@SW@;stroke-linejoin:round;paint-order:stroke fill;
  transform-box:fill-box;transform-origin:50% 100%;animation:drop 1.1s cubic-bezier(.3,.8,.35,1) both}
@keyframes drop{0%{opacity:0;transform:translateY(-110px) scale(.9,1.1)}
  50%{opacity:1;transform:translateY(0) scale(1.14,.8)}
  68%{transform:translateY(-16px) scale(.96,1.07)}
  84%{transform:translateY(0) scale(1.05,.95)}
  100%{opacity:1;transform:translateY(0) scale(1)}}
.hop{transform-box:fill-box;transform-origin:50% 100%;animation:hop 6s infinite}
@keyframes hop{0%,72%{transform:none}
  77%{transform:translateY(@HOP@px) scale(.95,1.1)}
  83%{transform:translateY(0) scale(1.1,.86)}
  88%{transform:scale(.97,1.04)}
  92%,100%{transform:none}}
.pop{transform-box:fill-box;transform-origin:center;animation:pop .7s 2.5s cubic-bezier(.3,1.6,.5,1) both}
@keyframes pop{from{opacity:0;transform:scale(0)}to{opacity:1;transform:scale(1)}}
.hb{transform-box:fill-box;transform-origin:center;animation:beat 1.3s 3.2s infinite ease-in-out}
@keyframes beat{0%,100%{transform:scale(1)}15%{transform:scale(1.22)}30%{transform:scale(1)}45%{transform:scale(1.14)}60%{transform:scale(1)}}
.sq{fill:none;stroke:url(#sg);stroke-width:@SQW@;stroke-linecap:round;stroke-linejoin:round;
  stroke-dasharray:1;stroke-dashoffset:0;animation:draw 1.6s 2.2s ease-out both}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}

/* ---------- ambient cute stuff ---------- */
.sp{transform-box:fill-box;transform-origin:center;animation:twk 3s infinite ease-in-out}
@keyframes twk{0%,100%{opacity:.35;transform:scale(.6) rotate(0)}50%{opacity:1;transform:scale(1.15) rotate(25deg)}}
.cl{animation:drift linear infinite}
@keyframes drift{from{transform:translateX(-360px)}to{transform:translateX(@WCL@px)}}
.bk{animation:flt ease-in-out infinite alternate}
@keyframes flt{from{transform:translateY(-12px)}to{transform:translateY(14px)}}
.pt{animation:fall linear infinite}
@keyframes fall{0%{opacity:0;transform:translate(0,0) rotate(0)}10%,88%{opacity:.9}100%{opacity:0;transform:translate(var(--dx),@HFALL@px) rotate(540deg)}}
.rs{transform-box:fill-box;transform-origin:center;animation:rise ease-in infinite}
@keyframes rise{0%{opacity:0;transform:translate(0,0) scale(.6)}15%{opacity:.9}100%{opacity:0;transform:translate(var(--dx),@HRISE@px) scale(1.1)}}

/* ---------- terminal window: type, hold, erase, repeat ---------- */
.tb{font-size:@FSB@px;fill:#5b3fa0}
.pr{fill:#ec6ab0}
.c1{animation:t1 9s infinite steps(@N1@,end)}
.c2{animation:t2 9s infinite steps(@N2@,end)}
@keyframes t1{0%{width:0}20%,90%{width:@W1@px}96%,100%{width:0}}
@keyframes t2{0%,24%{width:0}46%,90%{width:@W2@px}96%,100%{width:0}}
.k{fill:#ec6ab0}
.k1{animation:kx1 9s infinite steps(@N1@,end),ko1 9s infinite}
.k2{animation:kx2 9s infinite steps(@N2@,end),ko2 9s infinite}
@keyframes kx1{0%{transform:translateX(0)}20%,100%{transform:translateX(@L1@px)}}
@keyframes ko1{0%,20%{opacity:1}20.1%,100%{opacity:0}}
@keyframes kx2{0%,24%{transform:translateX(0)}46%,100%{transform:translateX(@L2@px)}}
@keyframes ko2{0%,23.9%{opacity:0}24%,46%{opacity:1}46.1%,90%{opacity:.9}90.1%,100%{opacity:0}}
.ht{animation:hr 9s infinite}
@keyframes hr{0%,46%{opacity:0}50%,90%{opacity:1}93%,100%{opacity:0}}
"""
for key, val in {
    "@FONT@": FONT_B64, "@FS@": f"{FS:.0f}", "@SW@": f"{8 * S:.1f}", "@HOP@": f"{-26 * S:.0f}",
    "@SQW@": f"{6 * S:.1f}", "@WCL@": f"{W + 360}", "@HFALL@": f"{H + 40}", "@HRISE@": f"{-H * 0.62:.0f}",
    "@FSB@": f"{FSB:.1f}", "@N1@": str(len(TAG1)), "@N2@": str(len(TAG2)),
    "@W1@": f"{L1 + 4:.0f}", "@W2@": f"{L2 + 4:.0f}", "@L1@": f"{L1:.0f}", "@L2@": f"{L2:.0f}",
}.items():
    css = css.replace(key, val)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>{css}</style>
<defs>
  <linearGradient id="ng" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a98bf5"/><stop offset="1" stop-color="#6a46cf"/></linearGradient>
  <linearGradient id="sg" gradientUnits="userSpaceOnUse" x1="{left:.0f}" y1="0" x2="{left + total:.0f}" y2="0"><stop offset="0" stop-color="#f9a8d4"/><stop offset=".5" stop-color="#c4b5fd"/><stop offset="1" stop-color="#f472b6"/></linearGradient>
  <filter id="sh" x="-10%" y="-30%" width="120%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="4" flood-color="#7c3aed" flood-opacity=".35"/></filter>
  <clipPath id="cp1"><rect class="c1" x="{tx:.1f}" y="{y1 - FSB:.1f}" width="{L1 + 4:.0f}" height="{FSB * 1.4:.1f}"/></clipPath>
  <clipPath id="cp2"><rect class="c2" x="{tx:.1f}" y="{y2 - FSB:.1f}" width="{L2 + 4:.0f}" height="{FSB * 1.4:.1f}"/></clipPath>
</defs>

<image href="data:image/jpeg;base64,{IMG_B64}" width="{W}" height="{H}"/>
{clouds}
{bokeh}
{stars}
{petals}

<g filter="url(#sh)">{letters}</g>
<path class="sq" pathLength="1" d="{squig}"/>
{name_heart}
{name_sparks}
{hearts}

{box}
<g clip-path="url(#cp1)"><text class="tb" x="{tx:.1f}" y="{y1:.1f}"><tspan class="pr">&gt;</tspan> Better Code,</text></g>
<g clip-path="url(#cp2)"><text class="tb" x="{tx:.1f}" y="{y2:.1f}"><tspan class="pr">&gt;</tspan> Bigger Dreams</text></g>
<rect class="k k1" x="{tx:.1f}" y="{y1 - cur_h * 0.8:.1f}" width="{4 * S:.1f}" height="{cur_h:.1f}" rx="{2 * S:.1f}"/>
<rect class="k k2" x="{tx:.1f}" y="{y2 - cur_h * 0.8:.1f}" width="{4 * S:.1f}" height="{cur_h:.1f}" rx="{2 * S:.1f}"/>
<path class="ht" fill="#f472b6" transform="translate({tx + L2 + 12 * S:.1f},{y2 - 21 * S:.1f}) scale({0.9 * S:.2f})" d="{HEART}"/>
</svg>"""

open(OUT, "w", encoding="utf-8").write(svg)
print("done:", len(svg) // 1024, "KB  (agar 1500 KB se zyada ho to quality=80 ko 65 kar do)")