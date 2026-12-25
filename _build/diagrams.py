"""Draws the diagrams (Peritoneum boss attacks and room flow, Biotech Lab route, Unpuzzled Business
foyer flow) in the site's style. Simplified from the original boards; the Biotech Lab route follows
Nat's own walkthrough. Run: python3 _build/diagrams.py <folder with @fontsource fonts> [diagram names]
Writes 1600 x 900 PNGs to _media/<project> and .webp + -sm.webp to assets/img/<project>."""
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
       f'text.s{{text-anchor:start}}.w{{fill:none;stroke:{LINE};stroke-width:4}}')


def node(x, y, w, h, title, sub="", c=LAV, solid=False, size=33):
    fill = c if solid else c + "1f"
    ts = f' style="font-size:{size}px{";fill:#0a1130" if solid else ""}"'
    ss = ' style="fill:#0a1130"' if solid else ""
    rows = title.split("|")
    n = len(rows) + bool(sub)
    top = y + h / 2 - (n - 1) * 21
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{c}" stroke-width="4"/>'
    for i, r in enumerate(rows):
        out += f'<text class="n" x="{x + w / 2}" y="{top + i * 42}"{ts}>{r}</text>'
    if sub:
        out += f'<text class="m" x="{x + w / 2}" y="{top + len(rows) * 42 + 2}"{ss}>{sub}</text>'
    return out


def wire(d, c=LINE, arrow=True):
    return f'<path class="w" d="{d}" style="stroke:{c}"' + (f' marker-end="url(#{"am" if c == MINT else "a"})"' if arrow else "") + "/>"



def svg(body):
    mk = "".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">'
                 f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (("a", LINE), ("am", MINT)))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><defs>' + mk +
            '<pattern id="g" width="50" height="50" patternUnits="userSpaceOnUse"><path d="M50 0H0V50" fill="none" stroke="#a0b9ff" stroke-opacity=".07" stroke-width="2"/></pattern></defs>'
            '<rect width="1600" height="900" fill="url(#g)"/>' + body + "</svg>")


# --- boss attacks: bar length = warning time; the eyes (its weak spot) open after the 2 strongest
SEC, ATK, EYES = 160, 150, 450
boss = '<text class="m s" x="50" y="66">BOSS ATTACKS</text>'
for i, (name, sec, opens) in enumerate((("JAB", 1, False), ("BITE", 2, True), ("DEVOUR", 4, True))):
    y, h, x = 120 + i * 245, 180, 300
    boss += f'<text class="n s" x="50" y="{y + h / 2}" style="font-size:42px">{name}</text>'
    boss += node(x, y, SEC * sec - 10, h, "WARNING", f"{sec} s", size=27)
    boss += node(x + SEC * sec, y, ATK, h, "ATTACK", c=HEAD, solid=True, size=27)
    if opens:
        boss += node(x + SEC * sec + ATK + 10, y, EYES, h, "EYES OPEN", "shoot to keep them open", MINT)

# --- room flow, same arrangement as the original board
W, RH = 400, 200
X, Y = (100, 600, 1100), (70, 350, 630)
rooms = [(0, 2, "CRASH|SITE", "start: practice", LAV), (0, 1, "RUINS 1", "teach", LAV), (1, 1, "RUINS 2", "test", LAV),
         (1, 2, "ACID 1", "teach", MINT), (2, 2, "ACID 2", "test", MINT), (2, 1, "RISING|ACID", "build-up", MINT),
         (2, 0, "BOSS|ARENA", "climax", HEAD)]
flow = "".join(node(X[a], Y[b], W, RH, t, s, c, c == HEAD) for a, b, t, s, c in rooms)
for i, (t, c) in enumerate((("safe", LAV), ("deadly acid", MINT))):
    flow += (f'<rect x="102" y="{84 + i * 56}" width="26" height="26" fill="{c}1f" stroke="{c}" stroke-width="4"/>'
             f'<text class="m s" x="148" y="{97 + i * 56}">{t}</text>')
for (a, b, *_), (c, d, *_) in zip(rooms, rooms[1:]):
    if b == d:
        flow += wire(f"M{X[a] + W} {Y[b] + RH / 2}H{X[c] - 6}")
    elif d < b:
        flow += wire(f"M{X[a] + W / 2} {Y[b]}V{Y[d] + RH + 6}")
    else:
        flow += wire(f"M{X[a] + W / 2} {Y[b] + RH}V{Y[d] - 6}")

# --- Biotech Lab route: tight spaces (lavender) open into reveals (mint). A snake, read like the Peritoneum board
def snake(cells, x0, y0, w, h, gx, gy):
    """cells: (col, row, title, sub, colour, solid) in walking order, joined by arrows."""
    out = "".join(node(x0 + c * (w + gx), y0 + r * (h + gy), w, h, t, s, col, sol) for c, r, t, s, col, sol in cells)
    for (a, b, *_), (c, d, *_) in zip(cells, cells[1:]):
        xa, ya, xc, yd = x0 + a * (w + gx), y0 + b * (h + gy), x0 + c * (w + gx), y0 + d * (h + gy)
        if b == d:
            out += wire(f"M{xa + w} {ya + h / 2}H{xc - 6}" if c > a else f"M{xa} {ya + h / 2}H{xc + w + 6}")
        else:
            out += wire(f"M{xa + w / 2} {ya + h}V{yd - 6}")
    return out


route = snake([(0, 0, "HOUSE", "start", LINE, False), (1, 0, "BEHIND|THE WALLS", "tight", LAV, False),
               (2, 0, "AIRLOCK", "tight", LAV, False), (3, 0, "LAB", "reveal", MINT, False),
               (3, 1, "CORRIDOR", "tight", LAV, False), (2, 1, "OVERGROWN|ENCLOSURE", "reveal", MINT, False),
               (1, 1, "PORTAL", "chase", LINE, False), (0, 1, "HOUSE", "find the keycard", LINE, False),
               (0, 2, "CONTROL|ROOM", "first real view", LINE, False), (1, 2, "TUNNEL", "tight", LAV, False),
               (2, 2, "CLEARING", "final reveal", MINT, True)], 40, 50, 335, 220, 60, 70)

# --- Unpuzzled Business foyer: each puzzle step teaches 1 thing and points to the next
foyer = ('<text class="m s" x="50" y="80">FOYER / TUTORIAL AREA</text>'
         + snake([(0, 0, "PAPER NOTE", "learn to interact", LAV, False), (1, 0, "AMULET", "learn to crouch", LAV, False),
                  (2, 0, "GHOST SIGHT", "reveals the clue", MINT, False), (2, 1, "VASE", "hides the key", LAV, False),
                  (1, 1, "KEY", "found under the vase", LAV, False), (0, 1, "DOOR", "to the living room", HEAD, True)],
                 50, 170, 440, 270, 90, 100))

ALL = (("peritoneum", "boss-attacks", boss), ("peritoneum", "room-flow", flow),
       ("biotech-lab", "route", route), ("unpuzzled-business", "foyer-flow", foyer))
ONLY = sys.argv[2:]

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1600, "height": 900})
    for proj, name, body in ALL:
        if ONLY and name not in ONLY:
            continue
        pg.set_content(f"<style>{CSS}</style>{svg(body)}")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(200)
        png = ROOT / "_media" / proj / f"{name}.png"
        pg.screenshot(path=str(png))
        im = Image.open(png).convert("RGB")
        out = ROOT / "assets/img" / proj
        im.save(out / f"{name}.webp", quality=88, method=6)
        im.resize((480, 270), Image.LANCZOS).save(out / f"{name}-sm.webp", quality=85, method=6)
    b.close()
