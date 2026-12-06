"""
Builds two cute pastel SVG cards straight from the GitHub API:
    assets/card-stats.svg   and   assets/card-langs.svg
Runs inside GitHub Actions (see .github/workflows/cards.yml), so it never
depends on a free third-party stats server being online.

Local test:   set GH_TOKEN=...   then   python scripts/gen_cards.py
No token?     it writes friendly placeholder cards instead.
"""
import json, os, urllib.request
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER", "Vidhigarg19")
TOKEN = os.environ.get("GH_TOKEN", "")
FAKE = os.environ.get("FAKE_DATA") == "1"       # only for design testing

FONT_B64 = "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"
HEART = "M12 21C5 15 2 11 2 7.5 2 4.5 4.3 2.5 6.8 2.5 9 2.5 11 3.8 12 5.8 13 3.8 15 2.5 17.2 2.5 19.7 2.5 22 4.5 22 7.5 22 11 19 15 12 21Z"
SPARK = "M0,-10C1.5,-3 3,-1.5 10,0C3,1.5 1.5,3 0,10C-1.5,3 -3,1.5 -10,0C-3,-1.5 -1.5,-3 0,-10Z"
PALETTE = ["#c4b5fd", "#f9a8d4", "#a7f3d0", "#fde68a", "#93c5fd", "#fdba74", "#d8b4fe"]


# ------------------------------------------------------------------ data
def get(url, data=None):
    req = urllib.request.Request(url, data=data, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "cute-cards",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect():
    if FAKE:
        return dict(contrib=191, commits=150, prs=6, repos=11, stars=17, followers=3,
                    langs=[("TypeScript", 46), ("Python", 31), ("Jupyter Notebook", 12), ("JavaScript", 6), ("CSS", 3), ("HTML", 2)])
    if not TOKEN:
        return None
    user = get(f"https://api.github.com/users/{USER}")
    repos, page = [], 1
    while True:
        chunk = get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&page={page}")
        repos += chunk
        if len(chunk) < 100:
            break
        page += 1
    mine = [r for r in repos if not r["fork"]]
    langs = {}
    for r in mine:
        try:
            for k, v in get(r["languages_url"]).items():
                langs[k] = langs.get(k, 0) + v
        except Exception:
            pass
    out = dict(repos=user["public_repos"], followers=user["followers"],
               stars=sum(r["stargazers_count"] for r in mine),
               contrib=None, commits=None, prs=None,
               langs=sorted(langs.items(), key=lambda kv: -kv[1]))
    try:   # contribution numbers need GraphQL
        q = ('{ user(login:"%s") { pullRequests { totalCount } contributionsCollection { totalCommitContributions '
             'contributionCalendar { totalContributions } } } }' % USER)
        g = get("https://api.github.com/graphql", json.dumps({"query": q}).encode())["data"]["user"]
        out["prs"] = g["pullRequests"]["totalCount"]
        out["commits"] = g["contributionsCollection"]["totalCommitContributions"]
        out["contrib"] = g["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    except Exception as e:
        print("graphql skipped:", e)
    return out


# ------------------------------------------------------------------ drawing
CSS = """
@font-face{font-family:'FredokaCute';src:url(data:font/woff2;base64,%s) format('woff2');font-weight:700}
text{font-family:'FredokaCute','Fredoka','Comic Sans MS','Trebuchet MS',sans-serif;font-weight:700}
.ti{font-size:22px;fill:#5b3fa0} .nu{font-size:26px;fill:#6a46cf} .lb{font-size:12.5px;fill:#8b78b8}
.lg{font-size:14px;fill:#5b3fa0} .pc{font-size:13px;fill:#8b78b8}
.sp{transform-box:fill-box;transform-origin:center;animation:tw 2.8s infinite ease-in-out}
@keyframes tw{0%%,100%%{opacity:.35;transform:scale(.6) rotate(0)}50%%{opacity:1;transform:scale(1.15) rotate(25deg)}}
.hb{transform-box:fill-box;transform-origin:center;animation:bt 1.4s infinite ease-in-out}
@keyframes bt{0%%,100%%{transform:scale(1)}15%%{transform:scale(1.22)}30%%{transform:scale(1)}45%%{transform:scale(1.14)}60%%{transform:scale(1)}}
.in{animation:up .7s ease-out both}
@keyframes up{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.bar{transform-box:fill-box;transform-origin:left;animation:grow 1.2s .2s ease-out both}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
""" % FONT_B64


def frame(w, h, body, title):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
<style>{CSS}</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7f1ff"/><stop offset="1" stop-color="#fdeef6"/></linearGradient></defs>
<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="22" fill="url(#bg)" stroke="#d9c8f7" stroke-width="3"/>
<g transform="translate(34,36) scale(.95)"><path class="sp" d="{SPARK}" fill="#fde68a" stroke="#fff" stroke-width="1.6"/></g>
<text class="ti" x="54" y="43">{escape(title)}</text>
<g transform="translate({w - 40},31) scale(.95)"><path class="hb" d="{HEART}" fill="#f472b6" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></g>
{body}
</svg>"""


def fmt(v):
    return "..." if v is None else f"{v:,}"


def stats_card(d):
    tiles = [("Contributions", "contrib", "#c4b5fd"), ("Commits", "commits", "#f9a8d4"), ("Pull requests", "prs", "#a7f3d0"),
             ("Public repos", "repos", "#fde68a"), ("Stars earned", "stars", "#93c5fd"), ("Followers", "followers", "#fdba74")]
    body = ""
    for i, (label, key, col) in enumerate(tiles):
        cx, cy = 28 + (i % 3) * 154, 68 + (i // 3) * 62
        v = None if d is None else d.get(key)
        body += (f'<g class="in" style="animation-delay:{i * 0.08:.2f}s">'
                 f'<rect x="{cx}" y="{cy}" width="142" height="54" rx="16" fill="#fff" fill-opacity=".75" stroke="{col}" stroke-width="2.5"/>'
                 f'<text class="nu" x="{cx + 14}" y="{cy + 30}">{fmt(v)}</text>'
                 f'<text class="lb" x="{cx + 14}" y="{cy + 46}">{label}</text></g>')
    return frame(495, 200, body, "My GitHub Stats")


def langs_card(d):
    W, H = 700, 200
    langs = (d or {}).get("langs") or []
    body = ""
    if not langs:
        body = ('<rect x="34" y="70" width="632" height="18" rx="9" fill="#e9ddfb"/>'
                '<text class="lg" x="34" y="125">Updating soon... this card refreshes automatically every day.</text>')
        return frame(W, H, body, "Most Used Languages")
    tot = sum(v for _, v in langs)
    top = langs[:6]
    rest = tot - sum(v for _, v in top)
    items = [(n, v / tot * 100) for n, v in top] + ([("Other", rest / tot * 100)] if rest > 0.5 else [])
    x, bar = 34, ""
    for i, (n, pc) in enumerate(items):
        w = 632 * pc / 100
        bar += f'<rect x="{x:.1f}" y="66" width="{w + 0.6:.1f}" height="20" fill="{PALETTE[i % 7]}"/>'
        x += w
    body = (f'<clipPath id="cb"><rect x="34" y="66" width="632" height="20" rx="10"/></clipPath>'
            f'<rect x="34" y="66" width="632" height="20" rx="10" fill="#fff" fill-opacity=".7"/>'
            f'<g clip-path="url(#cb)"><g class="bar">{bar}</g></g>')
    for i, (n, pc) in enumerate(items):
        cx, cy = 34 + (i % 3) * 210, 118 + (i // 3) * 34
        body += (f'<g class="in" style="animation-delay:{0.3 + i * 0.08:.2f}s"><circle cx="{cx + 8}" cy="{cy}" r="8" fill="{PALETTE[i % 7]}" stroke="#fff" stroke-width="2"/>'
                 f'<text class="lg" x="{cx + 24}" y="{cy + 5}">{escape(n)}</text>'
                 f'<text class="pc" x="{cx + 24}" y="{cy + 20}">{pc:.1f}%</text></g>')
    return frame(W, H, body, "Most Used Languages")


if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    try:
        data = collect()
    except Exception as e:
        print("could not fetch data:", e)
        data = None
    open("assets/card-stats.svg", "w", encoding="utf-8").write(stats_card(data))
    open("assets/card-langs.svg", "w", encoding="utf-8").write(langs_card(data))
    print("cards written", "(real data)" if data else "(placeholder)")
