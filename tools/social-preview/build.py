"""Social preview pictures (1280x640) for typeTrain, ТЯГА and TOP 10 GIER.

One template for all three: the same grid, sizes and slots. Each project brings only its
colour, its mark, its name font and its own ornament. Marks and ornaments drawn by a project
itself are fetched from its repo, so the pictures always use the current ones. Writes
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
@font-face{font-family:SG;src:url(../fonts/SpaceGrotesk.woff2);font-weight:300 700}
@font-face{font-family:GM;src:url(../fonts/GeistMono-Medium.woff2);font-weight:500}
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
.nt{{display:inline-block}}
.tag{{margin-top:20px;font-size:31px;font-weight:600;letter-spacing:-.005em}}
.call{{display:flex;justify-content:space-between;margin:-4px 0 18px;font-family:GM;font-size:25px;font-weight:500;text-transform:uppercase;color:#d9d9de}}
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
  <div class="{fit}"><div class="name">{name}</div>
  <div class="tag">{tag}</div></div>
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

def call(text):
    """A motto as a platform call: capitals spread to the width of the name over it; *word* is the bright one."""
    out, bright = [], False
    for ch in text:
        if ch == "*":
            bright = not bright
        elif ch == " ":
            out.append("<span>&nbsp;</span>")
        else:
            out.append(f"<b>{ch}</b>" if bright else f"<span>{ch}</span>")
    return '<div class="call">' + "".join(out) + "</div>"

def foot(stack, *rest):
    return f"<b>{stack}</b>" + "".join(f"<s>·</s><span>{r}</span>" for r in rest)

def uri(svg):
    return "url('data:image/svg+xml," + urllib.parse.quote(svg) + "')"

# ---------------------------------------------------------------- typeTrain
# A little night scene in the manner of TOP 10 GIER's ornament: thin lines, a few jokes.
# Sky: Backspace falling like a star, a flock of carets; the crescent moon in the corner.
# Ground: the coffee, the train (the engine pulling the keycaps J and F) on its way
# towards Scroll Lock under cobwebs (nobody ever pressed it) and a keycap gravestone
# with F: press F to pay respects.
TT_SKY = """<svg viewBox="0 0 460 76" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
  <g transform="translate(70 40) rotate(-18)">
    <path d="M24 -1l46 -1M24 6l34 0M24 13l22 1" stroke-opacity=".3" stroke-width="1.4"/>
    <path d="M0 6l7-7h17v14H7z" stroke-opacity=".8" stroke-width="1.8" fill="currentColor" fill-opacity=".1"/>
    <path d="M11.5 2.5l6 7M17.5 2.5l-6 7" stroke-opacity=".8" stroke-width="1.6"/></g>
  <g transform="translate(220 -4)">
    <path d="M96 34l7-7 7 7" stroke-opacity=".7" stroke-width="1.8"/>
    <path d="M120 22l5.5-5.5 5.5 5.5" stroke-opacity=".55" stroke-width="1.6"/>
    <path d="M138 38l4.5-4.5 4.5 4.5" stroke-opacity=".42" stroke-width="1.4"/></g>
  <g fill="currentColor" stroke="none"><rect x="20" y="12" width="2.6" height="2.6" fill-opacity=".45"/><rect x="196" y="52" width="2.6" height="2.6" fill-opacity=".4"/>
    <rect x="248" y="10" width="2.6" height="2.6" fill-opacity=".45"/><rect x="440" y="56" width="2.6" height="2.6" fill-opacity=".35"/><rect x="398" y="12" width="2.6" height="2.6" fill-opacity=".4"/></g>
  <path d="M220 32v8M216 36h8M448 18v7M444.5 21.5h7" stroke-opacity=".5" stroke-width="1.4"/></svg>"""

# the crescent moon, in the top left corner of the picture, over the icon
TT_EXTRA = """<svg style="position:absolute;left:96px;top:34px;overflow:visible;color:var(--a)" width="130" height="96" viewBox="0 0 130 96" fill="none" stroke="currentColor" stroke-linecap="round">
  <defs><mask id="moon2"><rect x="0" y="0" width="130" height="96" fill="#fff"/><circle cx="46" cy="24" r="19" fill="#000"/></mask></defs>
  <circle cx="34" cy="34" r="24" mask="url(#moon2)" fill="currentColor" fill-opacity=".14" stroke-opacity=".75" stroke-width="2"/>
  <path d="M0 72h84M30 80h70" stroke-opacity=".26" stroke-width="1.5"/>
  <g fill="currentColor" stroke="none"><rect x="88" y="14" width="2.6" height="2.6" fill-opacity=".45"/><rect x="118" y="46" width="2.6" height="2.6" fill-opacity=".35"/></g>
  <path d="M74 36v7M70.5 39.5h7" stroke-opacity=".45" stroke-width="1.4"/></svg>"""

def tt_item(view, body, style):
    return (f'<svg viewBox="{view}" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" '
            f'style="position:absolute;bottom:21px;height:56px;width:auto;overflow:visible;{style}">{body}</svg>')

# the train itself, in the ornament's thin lines: the engine with a key for its cab, pulling two keycaps
TRAIN = tt_item("0 0 80 30", """
  <path d="M-12 22h8M-9 26h6" stroke-opacity=".25" stroke-width="1.2"/>
  <g stroke-opacity=".68" stroke-width="1.5">
    <rect x="2" y="11.5" width="18" height="13.5" rx="3.6" fill="currentColor" fill-opacity=".07"/>
    <rect x="24" y="11.5" width="18" height="13.5" rx="3.6" fill="currentColor" fill-opacity=".07"/>
    <path d="M20 21h4M42 21h4"/>
    <rect x="46" y="6.5" width="14" height="18.5" rx="3.6" fill="currentColor" fill-opacity=".12"/>
    <path d="M60 14.5h10.5a3.5 3.5 0 0 1 3.5 3.5v7H60" fill="currentColor" fill-opacity=".07"/>
    <path d="M65 14.5V9.5h4.5v5M63.8 9.5h7M74 21.5l4 3.5h-4"/>
    <circle cx="7" cy="27.3" r="2.2"/><circle cx="15" cy="27.3" r="2.2"/><circle cx="29" cy="27.3" r="2.2"/><circle cx="37" cy="27.3" r="2.2"/>
    <circle cx="51" cy="27.3" r="2.2"/><circle cx="60" cy="27.3" r="2.2"/><circle cx="69" cy="27.3" r="2.2"/></g>
  <path d="M50 19.5h6" stroke-opacity=".85" stroke-width="1.8"/>
  <g stroke-opacity=".4" stroke-width="1.2"><circle cx="65" cy="4.6" r="2"/><circle cx="59.6" cy="2" r="1.3"/></g>
  <g font-family="GM" font-size="8.5" font-weight="500" fill="currentColor" fill-opacity=".85" stroke="none"><text x="8.4" y="21.4">J</text><text x="30.4" y="21.4">F</text></g>""",
  "left:440px")

MUG = tt_item("0 0 30 30", """
  <path d="M10.5 9.5c-1.6-2 1.6-3.2 0-5.4M15 9.5c-1.6-2 1.6-3.2 0-5.4" stroke-opacity=".4" stroke-width="1.3"/>
  <g stroke-opacity=".68" stroke-width="1.5">
    <path d="M6 12.5h15v11.5a5 5 0 0 1-5 5h-5a5 5 0 0 1-5-5z" fill="currentColor" fill-opacity=".07"/>
    <path d="M21 15.5h2.4a3.6 3.6 0 0 1 0 7.2H21"/></g>
  <rect x="10.2" y="17.2" width="6.6" height="6" rx="1.6" stroke-opacity=".4" stroke-width="1.1"/>
  <path d="M3 29.2h24" stroke-opacity=".3" stroke-width="1.2"/>""",
  "left:76px")

SCROLL = tt_item("0 0 48 30", """
  <g stroke-opacity=".66" stroke-width="1.5">
    <rect x="5" y="9" width="30" height="20.5" rx="5" fill="currentColor" fill-opacity=".07"/>
    <rect x="8" y="10.6" width="24" height="14.4" rx="3.4" stroke-opacity=".42"/></g>
  <g font-family="GM" font-size="5.6" font-weight="500" fill="currentColor" fill-opacity=".75" stroke="none"><text x="11" y="17">scroll</text><text x="11" y="22.6">lock</text></g>
  <g stroke-opacity=".5" stroke-width=".8">
    <path d="M35.6 29.4L35.6 17.9M35.6 29.4L41.0 19.2M35.6 29.4L45.1 23.0M35.6 29.4L47.0 28.2"/><path d="M35.6 25.8Q36.3 26.4 37.3 26.2Q37.7 27.1 38.6 27.4Q38.5 28.3 39.2 29.0M35.6 22.6Q37.0 23.7 38.8 23.4Q39.5 25.1 41.2 25.6Q41.1 27.4 42.4 28.7M35.6 19.4Q37.7 21.1 40.3 20.6Q41.4 23.0 43.9 23.8Q43.7 26.5 45.5 28.4" stroke-opacity=".38"/></g>
  <path d="M38.9 22.1l-1.2-.9M43.3 22.1l1.2-.9M38.9 24.1l-1.2.9M43.3 24.1l1.2.9" stroke-opacity=".6" stroke-width=".8"/>
  <circle cx="41.1" cy="23.3" r="1.6" fill="currentColor" fill-opacity=".7" stroke="none"/>""",
  "right:470px")

GRAVE = tt_item("0 0 34 30", """
  <g stroke-opacity=".68" stroke-width="1.5">
    <path d="M7 30V12.5a5.5 5.5 0 0 1 5.5-5.5h9a5.5 5.5 0 0 1 5.5 5.5V30" fill="currentColor" fill-opacity=".08"/>
    <path d="M10 28V13.6a3.4 3.4 0 0 1 3.4-3.4h7.2a3.4 3.4 0 0 1 3.4 3.4V28" stroke-opacity=".42"/>
    <path d="M14.4 14.6h5.6M14.4 14.6v8.6M14.4 18.6h4.4"/></g>
  <path d="M14.6 25.4h4.6" stroke-opacity=".8" stroke-width="1.8"/>
  <path d="M3.5 30l1-3 1 3M28.5 30l1-2.5 1 2.5" stroke-opacity=".45" stroke-width="1.2"/>
  <path d="M25 30c0-2 .6-3.4 1.8-4.4" stroke-opacity=".45" stroke-width="1.1"/><circle cx="27.4" cy="24.8" r="1.3" fill="currentColor" fill-opacity=".55" stroke="none"/>""",
  "right:104px;transform:rotate(4deg);transform-origin:50% 100%")

TT_BAND = TRAIN + MUG + SCROLL + GRAVE
_ground = ("<svg xmlns='http://www.w3.org/2000/svg' width='132' height='44' viewBox='0 0 132 44'><g fill='none' stroke='#e9c85e' stroke-linecap='round' stroke-width='1.5'>"
           "<path d='M0 30h132' stroke-opacity='.5'/><path d='M6 35.5h20M31 35.5h9M45 35.5h27M77 35.5h14M96 35.5h22' stroke-opacity='.22'/>"
           "<path d='M2 40.5h13M20 40.5h24M50 40.5h8M64 40.5h19M90 40.5h30' stroke-opacity='.11'/></g></svg>")
TT_BAND_STYLE = f"background:{uri(_ground)} left -20px bottom 0/198px 66px repeat-x"

# typeTrain's own mark, the steam engine whose cab is a key, from its favicon: without the dark tile, which the template draws
TT_MARK = re.sub(r'<rect width="64" height="64"[^>]*/>', "", fetch("typetrain", "web/public/favicon.svg").decode("utf-8")).replace("<svg ", '<svg width="240" height="240" ', 1)

# ---------------------------------------------------------------- ТЯГА
# ТЯГА's own sky and water, from its index.html (the header's sky, --water-dark),
# with the sun moved to the corner and two more clouds where it was.
O = "#ff6b2c"
TY_SKY = boost(f"""<svg viewBox="0 0 340 56"><g fill="none" stroke="{O}" stroke-linecap="round" stroke-linejoin="round"><path d="M14 44h56a10 10 0 0 0-4-19 14 14 0 0 0-26-5 11 11 0 0 0-20 6 9 9 0 0 0-6 18z" stroke-opacity=".34" stroke-width="1.5"/><path d="M178 22h36a7 7 0 0 0-3-13 9 9 0 0 0-17-3 7 7 0 0 0-13 4 6 6 0 0 0-3 12z" stroke-opacity=".28" stroke-width="1.4"/><path d="M80 52h18" stroke-opacity=".22" stroke-width="1.3"/><path transform="translate(240 4) scale(.8)" d="M14 44h56a10 10 0 0 0-4-19 14 14 0 0 0-26-5 11 11 0 0 0-20 6 9 9 0 0 0-6 18z" stroke-opacity=".34" stroke-width="1.8"/><path transform="translate(128 -2)" d="M178 22h36a7 7 0 0 0-3-13 9 9 0 0 0-17-3 7 7 0 0 0-13 4 6 6 0 0 0-3 12z" stroke-opacity=".28" stroke-width="1.4"/><path d="M262 48h24M270 52h12" stroke-opacity=".22" stroke-width="1.3"/><g stroke-opacity=".43" stroke-width="1.6" transform="translate(92 4)"><path d="M14 26c6-6 12-6 15 0c3-6 9-6 15 0"/><path d="M52 14c4-4 8-4 10 0c2-4 6-4 10 0"/><path d="M2 40c3-3 6-3 8 0c2-3 5-3 8 0"/></g></g><g fill="{O}" fill-opacity=".36"><circle cx="90" cy="10" r="1.3"/><circle cx="150" cy="4" r="1.1"/><circle cx="238" cy="14" r="1"/><circle cx="330" cy="6" r="1.1"/><circle cx="6" cy="12" r="1"/></g></svg>""")

reeds = f"<svg xmlns='http://www.w3.org/2000/svg' width='54' height='44' viewBox='0 0 54 44'><g fill='none' stroke='{O}' stroke-linecap='round' stroke-linejoin='round'><g stroke-opacity='0.42' stroke-width='1.7'><path d='M8 42V19M15 42V10M22 42V21M31 42V13M39 42V25'/><rect x='12' y='1' width='6' height='12' rx='3' fill='{O}' fill-opacity='0.32'/><rect x='28' y='4' width='6' height='11' rx='3' fill='{O}' fill-opacity='0.32'/></g><path d='M15 42c-5-5-10-7-14-8M31 42c4-6 9-9 15-10' stroke-opacity='0.28' stroke-width='1.4'/></g></svg>"
float_ = f"<svg xmlns='http://www.w3.org/2000/svg' width='34' height='44' viewBox='0 0 34 44'><g fill='none' stroke='{O}' stroke-linecap='round' stroke-linejoin='round' stroke-width='1.6'><path d='M17 9V2' stroke-opacity='0.50'/><circle cx='17' cy='2' r='1.6' fill='{O}' fill-opacity='0.70' stroke='none'/><path d='M10 16a7 7 0 0 0 14 0z' stroke-opacity='0.45'/><path d='M10 16a7 7 0 0 1 14 0z' fill='{O}' fill-opacity='0.60' stroke-opacity='0.45'/><path d='M3 24c6 3 22 3 28 0' stroke-opacity='0.25'/></g></svg>"
fish = f"<svg xmlns='http://www.w3.org/2000/svg' width='220' height='44' viewBox='0 0 220 44'><g fill='{O}'><path d='M24 30c7-7 18-7 25 0-7 7-18 7-25 0zm-9-6 9 6-9 6z' fill-opacity='0.26'/><path d='M160 35c5-5 13-5 18 0-5 5-13 5-18 0zm-7-4 7 4-7 4z' fill-opacity='0.22'/><path d='M104 40c3-3 8-3 11 0-3 3-8 3-11 0zm-4-2.5 4 2.5-4 2.5z' fill-opacity='0.16'/></g><g fill='none' stroke='{O}' stroke-linecap='round' stroke-linejoin='round' stroke-opacity='0.30' stroke-width='1.2'><circle cx='55' cy='25' r='2'/><circle cx='60' cy='21' r='1.5'/><circle cx='63' cy='18' r='1'/></g></svg>"
waves = f"<svg xmlns='http://www.w3.org/2000/svg' width='132' height='44' viewBox='0 0 132 44'><g fill='none' stroke='{O}' stroke-linecap='round' stroke-linejoin='round' stroke-width='1.6'><path d='M0 16c22-8 44-8 66 0s44 8 66 0' stroke-opacity='0.30'/><path d='M-33 27c22-6 44-6 66 0s44 6 66 0 44-6 66 0' stroke-opacity='0.17'/><path d='M0 37c22-4 44-4 66 0s44 4 66 0' stroke-opacity='0.09'/></g></svg>"
k = 1.55; H = 44 * k
reeds, float_, fish, waves = (boost(x) for x in (reeds, float_, fish, waves))
TY_BAND_STYLE = "background:" + ",".join([
    f"{uri(reeds)} left 96px bottom 0/{54*k}px {H}px no-repeat",
    f"{uri(float_)} right 96px bottom 0/{34*k}px {H}px no-repeat",
    f"{uri(fish)} center bottom 0/{220*k}px {H}px no-repeat",
    f"{uri(fish)} left 300px bottom 0/{220*k*.8}px {H*.8}px no-repeat",
    f"{uri(waves)} left -20px bottom 0/{132*k}px {H}px repeat-x"])

# ТЯГА's sun, in the top left corner over the icon (where the other two have their moons), larger and brighter
TY_EXTRA = """<svg style="position:absolute;left:96px;top:30px;overflow:visible;color:var(--a)" width="130" height="100" viewBox="0 0 130 100" fill="none" stroke="currentColor" stroke-linecap="round">
  <circle cx="36" cy="38" r="17" fill="currentColor" fill-opacity=".24" stroke-opacity="1" stroke-width="2.6"/>
  <path d="M36 13v-9M36 63v9M11 38H2M61 38h9M18.3 20.3l-6.4-6.4M53.7 20.3l6.4-6.4M18.3 55.7l-6.4 6.4M53.7 55.7l6.4 6.4" stroke-opacity=".95" stroke-width="2.6"/>
  <path d="M0 84h84M30 92h70" stroke-opacity=".38" stroke-width="1.6"/>
  <g fill="currentColor" stroke="none"><circle cx="92" cy="16" r="1.5" fill-opacity=".5"/><circle cx="120" cy="50" r="1.3" fill-opacity=".4"/></g></svg>"""

icon = fetch("tyaga", "winres/icon.svg").decode("utf-8")
TY_MARK = re.sub(r"<!--.*?-->", "", icon, flags=re.S).replace('<svg ', '<svg width="240" height="240" ', 1)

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

# the full moon with its craters, in the top left corner over the icon (typeTrain has its crescent there)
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
  "typetrain": dict(bg="#0e0e10", tile="#18181b", accent="#e9c85e", accent_rgb="233,200,94",
    name_css="font-family:SG;font-size:112px;font-weight:700;letter-spacing:-.035em",
    name='type<span style="color:var(--a)">Train</span>', pre="touch-typing trainer",
    tag=call("all *fingers* aboard!"), fit="nt",
    desc="Adaptive, on real words only. It notices which letters slow you down and builds the next words around them.",
    chips=chips([("Basics", None), ("Learn", None), ("Reinforce", None), ("EN · PL · RU", None)]),
    foot=foot("Go · Svelte · PostgreSQL", "nadludyna.github.io/typetrain"),
    sky=TT_SKY, extra=TT_EXTRA, band=TT_BAND, band_style=TT_BAND_STYLE, mark=TT_MARK),
  "tyaga": dict(bg="#131313", tile="#161616", accent=O, accent_rgb="255,107,44",
    name_css="font-size:112px;font-weight:800;letter-spacing:.05em",
    name="ТЯГА", pre="Reel it in.",
    tag='Paste a YouTube link, <b>get a file.</b>',
    desc="One small portable program for Windows. Nothing to install, nothing left behind. The downloading is done by yt-dlp.",
    chips=chips([("MP4, best quality", None), ("M4A / MP3 + real covers", None), ("playlists", None), ("no sponsors", None)]),
    foot=foot("Go · Windows 10 · 11", "github.com/nadludyna/tyaga"),
    sky=TY_SKY, extra=TY_EXTRA, band="", band_style=TY_BAND_STYLE, mark=TY_MARK),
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
    # fit="nt" makes the name and its tag one block as wide as the name, for a tag spread to that width (call)
    (OUT / f"{n}.html").write_text(TPL.format(fonts=FONTS, **{"fit": "", **p}), encoding="utf-8")
    print("built", f"out/{n}.html")
