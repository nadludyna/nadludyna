"""Social preview picture (1280x640) for TOP 10 GIER. typeTrain's and ТЯГА's are drawn in their own pages.

The template holds the grid, sizes and slots. A project brings only its colour, its mark, its
name font and its own ornament. Marks and ornaments drawn by a project itself are fetched from
its repo, so the picture always uses the current ones. Writes
out/<name>.html; render.js turns those into out/<name>.png. See README.md.
"""
import base64
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = "https://raw.githubusercontent.com/nadludyna/{repo}/HEAD/{path}"
OUT = HERE / "out"

def fetch(repo, path):
    """A file from a project's repo, as it is on its default branch now."""
    url = SOURCE.format(repo=repo, path=path)
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return r.read()
    except urllib.error.URLError as e:
        raise SystemExit(f"can't fetch {url}: {e}") from e

def boost(s, k=1.6, cap=0.9):
    """Make an ornament easier to see: raise every stroke/fill opacity."""
    return re.sub(r"((?:stroke|fill)-opacity=)(['\"])([0-9.]+)\2",
                  lambda m: f"{m.group(1)}{m.group(2)}{min(cap, float(m.group(3))*k):.2f}{m.group(2)}", s)

FONTS = """
@font-face{font-family:Onest;font-weight:100 900;src:url(../fonts/onest-cyrillic.woff2) format('woff2');unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:Onest;font-weight:100 900;src:url(../fonts/onest-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:Onest;font-weight:100 900;src:url(../fonts/onest-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212}
@font-face{font-family:Rajdhani;font-weight:700;src:url(../fonts/rajdhani-700-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:Rajdhani;font-weight:700;src:url(../fonts/rajdhani-700-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212}
"""

TPL = """<!doctype html><html><head><meta charset="utf-8">
<style>{fonts}
:root{{--bg:{bg};--tile:{tile};--a:{accent};--a-rgb:{accent_rgb}}}
html,body{{margin:0}}
body{{width:1280px;height:640px;overflow:hidden;background:var(--bg);color:#f2f2f2;font-family:Onest;position:relative}}
.glow{{position:absolute;inset:0;background:
  radial-gradient(560px 400px at 92% 4%,rgba(var(--a-rgb),.14),transparent 70%),
  radial-gradient(260px 200px at 9% 8%,rgba(var(--a-rgb),.07),transparent 70%),
  radial-gradient(380px 380px at 17% 45%,rgba(var(--a-rgb),.10),transparent 70%)}}
.sky{{position:absolute;left:740px;top:34px;width:460px;height:76px;color:var(--a)}}
.sky svg{{display:block;width:100%;height:100%;overflow:visible}}
.band{{position:absolute;left:0;bottom:0;width:1280px;height:72px;color:var(--a);
  -webkit-mask:linear-gradient(90deg,transparent 0,#000 90px,#000 1190px,transparent 1280px)}}
.band svg{{overflow:visible}}

.tile{{position:absolute;left:96px;top:166px;width:240px;height:240px;border-radius:56px;background:var(--tile);
  border:1px solid rgba(255,255,255,.07);box-shadow:0 0 90px rgba(var(--a-rgb),.16);overflow:hidden;display:flex;align-items:center;justify-content:center}}
.tile>*{{display:block}}

.col{{position:absolute;left:392px;top:122px;right:60px}}
.pre{{font-size:20px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--a)}}
.name{{margin-top:10px;line-height:1;white-space:nowrap;{name_css}}}
.tag{{margin-top:20px;font-size:31px;font-weight:600;letter-spacing:-.005em}}
.tag b{{color:var(--a);font-weight:700}}
.desc{{margin-top:10px;font-size:22px;line-height:1.4;color:#c4c4ca;max-width:790px}}
.chips{{display:flex;gap:10px;margin-top:24px}}
.c{{font-size:18px;font-weight:500;color:#dedee2;padding:8px 16px 8px 14px;border-radius:999px;background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.1);white-space:nowrap;display:flex;align-items:center;gap:9px}}
.c i{{width:8px;height:8px;border-radius:50%;background:var(--d,var(--a));box-shadow:0 0 8px var(--d,var(--a))}}

.foot{{position:absolute;left:96px;bottom:96px;font-size:19px;color:#7a7a80;display:flex;gap:14px;align-items:center}}
.foot b{{color:#a6a6ac;font-weight:600}}
.foot s{{text-decoration:none;opacity:.6}}
</style></head><body>
<div class="glow"></div>
<div class="sky">{sky}</div>
{extra}
<div class="band" style="{band_style}">{band}</div>
<div class="tile">{mark}</div>
<div class="col">
  <div class="pre">{pre}</div>
  <div class="name">{name}</div>
  <div class="tag">{tag}</div>
  <div class="desc">{desc}</div>
  <div class="chips">{chips}</div>
</div>
<div class="foot">{foot}</div>
</body></html>"""

def chips(items):
    out = []
    for t, d in items:
        st = ' style="--d:%s"' % d if d else ""
        out.append('<span class="c"%s><i></i>%s</span>' % (st, t))
    return "".join(out)

def foot(stack, *rest):
    return f"<b>{stack}</b>" + "".join(f"<s>·</s><span>{r}</span>" for r in rest)

def uri(svg):
    return "url('data:image/svg+xml," + urllib.parse.quote(svg) + "')"

# ---------------------------------------------------------------- TOP 10 GIER
# The site's own ornament: HP hearts, bats and the moon up top; on the ground line the
# grass under glass, the skeleton with a gamepad, the GG grave and the mimic. The ground
# pieces are taken as they are from the site's index.html.
G = "#00ff88"
HEART = "M1 0h2v1h1V0h2v1h1v2H6v1H5v1H4v1H3V5H2V4H1V3H0V1h1z"
BAT = "M0 4c2-2 4-2 5 0 .5-1.5 1.5-2 2.5-2s2 .5 2.5 2c1-2 3-2 5 0-2 0-3 1-3.5 2.5C10.5 5.5 9.5 5 7.5 6.5 5.5 5 4.5 5.5 3.5 6.5 3 5 2 4 0 4z"
T10_SKY = f"""<svg viewBox="0 0 460 76" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
  <g stroke-width="1.4" stroke-opacity=".75" stroke-linejoin="miter">
    <path transform="translate(322 18) scale(3.4)" vector-effect="non-scaling-stroke" fill="currentColor" fill-opacity=".5" d="{HEART}"/>
    <path transform="translate(352 18) scale(3.4)" vector-effect="non-scaling-stroke" fill="currentColor" fill-opacity=".5" d="{HEART}"/>
    <path transform="translate(382 18) scale(3.4)" vector-effect="non-scaling-stroke" d="{HEART}"/></g>
  <path d="M322 52h84" stroke-opacity=".3" stroke-width="1.6"/>
  <g fill="currentColor" stroke="none">
    <path transform="translate(60 34) scale(2.6)" fill-opacity=".55" d="{BAT}"/>
    <path transform="translate(176 14) scale(1.9)" fill-opacity=".45" d="{BAT}"/>
    <path transform="translate(236 50) scale(1.4)" fill-opacity=".38" d="{BAT}"/>
    <rect x="20" y="14" width="2.6" height="2.6" fill-opacity=".45"/><rect x="132" y="58" width="2.6" height="2.6" fill-opacity=".4"/>
    <rect x="280" y="10" width="2.6" height="2.6" fill-opacity=".45"/><rect x="448" y="58" width="2.6" height="2.6" fill-opacity=".35"/></g>
  <path d="M140 20v8M136 24h8M446 8v7M442.5 11.5h7" stroke-opacity=".5" stroke-width="1.4"/></svg>"""

# the full moon with its craters, in the top left corner over the icon
T10_EXTRA = """<svg style="position:absolute;left:96px;top:34px;overflow:visible;color:var(--a)" width="130" height="96" viewBox="0 0 130 96" fill="none" stroke="currentColor" stroke-linecap="round">
  <circle cx="34" cy="34" r="24" fill="currentColor" fill-opacity=".08" stroke-opacity=".72" stroke-width="2"/>
  <g stroke-opacity=".42" stroke-width="1.6"><circle cx="26" cy="27" r="5"/><circle cx="43" cy="42" r="3.4"/><circle cx="29" cy="45" r="2"/></g>
  <path d="M0 72h84M30 80h70" stroke-opacity=".26" stroke-width="1.5"/>
  <g fill="currentColor" stroke="none"><rect x="88" y="14" width="2.6" height="2.6" fill-opacity=".45"/><rect x="118" y="46" width="2.6" height="2.6" fill-opacity=".35"/></g>
  <path d="M74 36v7M70.5 39.5h7" stroke-opacity=".45" stroke-width="1.4"/></svg>"""

items = re.findall(r'<svg class="orn-item.*?</svg>', fetch("top10gier", "index.html").decode("utf-8"), re.S)
pos = {"orn-grass": "left:84px", "orn-skeleton": "left:520px", "orn-grave": "right:420px;transform:rotate(-5deg);transform-origin:50% 100%",
       "orn-mimic": "right:110px"}
t10_items = []
for s in items:
    c = re.search(r'class="orn-item (orn-\w+)"', s).group(1)
    s = boost(s, 1.5)
    t10_items.append(s.replace("<svg class=", f'<svg style="position:absolute;bottom:21px;height:56px;width:auto;{pos[c]}" class=', 1))
ground = boost("<svg xmlns='http://www.w3.org/2000/svg' width='132' height='44' viewBox='0 0 132 44'><g fill='none' stroke='#00ff88' stroke-linecap='square' stroke-linejoin='miter' stroke-width='1.5'><path d='M0 30h132' stroke-opacity='.32'/><path d='M20 30v3h14v3h24v-3h14v-3' stroke-opacity='.16'/><path d='M90 35h22M4 39h12M64 40h20M118 40h8' stroke-opacity='.08'/></g></svg>")
T10_BAND_STYLE = f"background:{uri(ground)} left -20px bottom 0/198px 66px repeat-x"
ten = base64.b64encode(fetch("top10gier", "grafika/samodzielna_grafika/based_logo.png")).decode()
T10_MARK = f'<img src="data:image/png;base64,{ten}" width="206" height="206" style="mix-blend-mode:screen">'

PROJECTS = {
  "top10gier": dict(bg="#0d0d0d", tile="#141414", accent=G, accent_rgb="0,255,136",
    name_css="font-family:Rajdhani;font-size:128px;font-weight:700;letter-spacing:.02em;margin-top:2px;margin-bottom:-8px;background:linear-gradient(90deg,#fff,#8a8a8a);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent",
    name="TOP 10 GIER", pre="Hall of fame",
    tag='My ten favorite games, <b>sorted into tiers.</b>',
    desc="Reviews entirely IMHO. Reality has a bad plot, a terrible grind, and it's <span style='white-space:nowrap'>pay-to-win</span>, so I chose another way.",
    chips=chips([("Emerald", "#50c878"), ("Diamond", "#00eaff"), ("Gold", "#ffd700"), ("site in Polish", None)]),
    foot=foot("HTML · CSS · vanilla JS", "github.com/nadludyna/top10gier"),
    sky=T10_SKY, extra=T10_EXTRA, band="".join(t10_items), band_style=T10_BAND_STYLE, mark=T10_MARK),
}

OUT.mkdir(exist_ok=True)
for n, p in PROJECTS.items():
    (OUT / f"{n}.html").write_text(TPL.format(fonts=FONTS, **p), encoding="utf-8")
    print("built", f"out/{n}.html")
