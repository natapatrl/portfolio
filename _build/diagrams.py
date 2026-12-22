"""Draws the Peritoneum diagrams (boss state machine, room flow) in the site's style.
Redrawn from the original FigJam boards. Run: python3 _build/diagrams.py <folder with @fontsource fonts>
Writes 1600 x 900 PNGs to _media/peritoneum and .webp + -sm.webp to assets/img/peritoneum."""
import base64, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = pathlib.Path(sys.argv[1])
MINT, LAV, HEAD, MUTED, LINE = "#9ef5d6", "#d9bdf0", "#e8ecff", "#aab4dc", "#7f8cc4"


def face(fam, pkg, w):
    d = base64.b64encode((FONTS / pkg / "files" / f"{pkg}-latin-{w}-normal.woff2").read_bytes()).decode()
    return f'@font-face{{font-family:"{fam}";font-weight:{w};src:url(data:font/woff2;base64,{d})}}'


CSS = (face("G", "space-grotesk", 600) + face("M", "martian-mono", 400)
       + 'body{margin:0;background:#0a1130}text{text-anchor:middle;dominant-baseline:central}'
       f'.n{{font:600 33px G;letter-spacing:.06em;fill:{HEAD}}}.m{{font:400 24px M;fill:{MUTED}}}'
       f'.s{{text-anchor:start}}.w{{fill:none;stroke:{LINE};stroke-width:4}}')


def node(x, y, w, h, title, sub="", c=LAV, solid=False):
    fill = c if solid else c + "1f"
    ts = ' style="fill:#0a1130"' if solid else ""
    rows = title.split("|")
    n = len(rows) + bool(sub)
    top = y + h / 2 - (n - 1) * 21
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{c}" stroke-width="4"/>'
    for i, r in enumerate(rows):
        out += f'<text class="n" x="{x + w / 2}" y="{top + i * 42}"{ts}>{r}</text>'
    if sub:
        out += f'<text class="m" x="{x + w / 2}" y="{top + len(rows) * 42 + 2}"{ts}>{sub}</text>'
    return out


def wire(d, c=LINE, arrow=True):
    return f'<path class="w" d="{d}" style="stroke:{c}"' + (f' marker-end="url(#{"am" if c == MINT else "a"})"' if arrow else "") + "/>"


def label(x, y, t, cls="m", c=None):
    return f'<text class="{cls}" x="{x}" y="{y}"' + (f' style="fill:{c}"' if c else "") + f">{t}</text>"


def svg(body):
    mk = "".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">'
                 f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (("a", LINE), ("am", MINT)))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><defs>' + mk +
            '<pattern id="g" width="50" height="50" patternUnits="userSpaceOnUse"><path d="M50 0H0V50" fill="none" stroke="#a0b9ff" stroke-opacity=".07" stroke-width="2"/></pattern></defs>'
            '<rect width="1600" height="900" fill="url(#g)"/>' + body + "</svg>")


# --- boss state machine: three attack lanes, one shared recoil, everything loops back to Idle
J, B, D = 205, 405, 605      # lane centers
H = 116
boss = "".join([
    node(50, B - 75, 190, 150, "IDLE", "3 s"),
    wire(f"M145 {B - 75}V{J}H505"), wire(f"M240 {B}H505"), wire(f"M145 {B + 75}V{D}H505"),
    label(325, J - 28, "under 3 jabs"), label(372, B - 28, "3 jabs"), label(325, D - 28, "8 hunger"),
    node(510, J - H / 2, 220, H, "WIND-UP", "1 s"), node(810, J - H / 2, 220, H, "JAB", "+1 hunger"),
    node(510, B - H / 2, 220, H, "WIND-UP", "2 s"), node(810, B - H / 2, 220, H, "BITE", "+1 hunger"),
    node(510, D - H / 2, 220, H, "WIND-UP", "4 s + flash"), node(810, D - H / 2, 220, H, "DEVOUR", "hunger to 0"),
    *[wire(f"M730 {y}H805") for y in (J, B, D)],
    wire(f"M920 {J + H / 2}V{J + H / 2 + 34}H620V{J + H / 2 + 5}"), label(770, J + H / 2 + 14, "2nd jab"),
    wire(f"M1030 {B}H1105"), wire(f"M1030 {D}H1105"),
    node(1110, B - H / 2, 190, D - B + H, "RECOIL", "", MINT),
    wire(f"M1300 {(B + D) / 2}H1375", MINT), label(1336, (B + D) / 2 - 30, "hit", c=MINT),
    node(1380, B - H / 2, 180, D - B + H, "LONGER|RECOIL", "", MINT),
    # the way back
    wire(f"M1470 {B - H / 2}V70H95V{B - 80}"), wire(f"M1205 {B - H / 2}V72", arrow=False), wire(f"M1030 {J}H1120V72", arrow=False),
    label(1218, 255, "no hit", "m s"), label(600, 102, "back to idle"),
    # attack order
    label(50, 742, "ATTACK ORDER", "m s"),
])
x = 50
# (name, width, color, gap after): the boss idles between groups, 2 jabs come back to back
for name, w, c, gap in (("JAB", 96, LAV, 8), ("JAB", 96, LAV, 26), ("JAB", 96, LAV, 26), ("BITE", 156, MINT, 26)) * 2 + (("DEVOUR", 1560 - 1110, MINT, 0),):
    boss += (f'<rect x="{x}" y="776" width="{w}" height="74" fill="{c}1f" stroke="{c}" stroke-width="4"/>'
             f'<text class="n" x="{x + w / 2}" y="814" style="font-size:28px">{name}</text>')
    x += w + gap
boss += (f'<rect x="910" y="731" width="22" height="22" fill="{LAV}1f" stroke="{LAV}" stroke-width="4"/>' + label(948, 742, "can't be damaged", "m s")
         + f'<rect x="1288" y="731" width="22" height="22" fill="{MINT}1f" stroke="{MINT}" stroke-width="4"/>' + label(1326, 742, "can be damaged", "m s"))

# --- room flow, same arrangement as the original board
W, RH = 400, 200
X, Y = (100, 600, 1100), (70, 350, 630)
rooms = [(0, 2, "SPAWN|ROOM", "practice", LAV), (0, 1, "RUINS|TUTORIAL", "teach", LAV), (1, 1, "RUINS|PUZZLE", "test", LAV),
         (1, 2, "ACID|TUTORIAL", "teach", MINT), (2, 2, "ACID|PUZZLE", "test", MINT), (2, 1, "RISING|ACID", "speed", MINT),
         (2, 0, "BOSS|ARENA", "action", HEAD)]
flow = "".join(node(X[a], Y[b], W, RH, t, s, c, c == HEAD) for a, b, t, s, c in rooms)
for (a, b, *_), (c, d, *_) in zip(rooms, rooms[1:]):
    if b == d:
        flow += wire(f"M{X[a] + W} {Y[b] + RH / 2}H{X[c] - 6}")
    elif d < b:
        flow += wire(f"M{X[a] + W / 2} {Y[b]}V{Y[d] + RH + 6}")
    else:
        flow += wire(f"M{X[a] + W / 2} {Y[b] + RH}V{Y[d] - 6}")

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1600, "height": 900})
    for name, body in (("boss-fsm", boss), ("room-flow", flow)):
        pg.set_content(f"<style>{CSS}</style>{svg(body)}")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(200)
        png = ROOT / "_media/peritoneum" / f"{name}.png"
        pg.screenshot(path=str(png))
        im = Image.open(png).convert("RGB")
        out = ROOT / "assets/img/peritoneum"
        im.save(out / f"{name}.webp", quality=88, method=6)
        im.resize((480, 270), Image.LANCZOS).save(out / f"{name}-sm.webp", quality=85, method=6)
    b.close()
