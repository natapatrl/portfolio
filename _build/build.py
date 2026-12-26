"""Builds the static site from content.py.

Run from the repo root:  python3 _build/build.py
Folders starting with "_" are not published by GitHub Pages, so this script stays private to the repo.
"""
import re
import json
import hashlib
import os
import random
import shutil
from html import escape as e

from content import SITE, HOME, ABOUT, CONTACT, PROJECTS as ALL_PROJECTS, DESIGN_LOG

PROJECTS = [pr for pr in ALL_PROJECTS if not pr.get("hidden")]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = ("https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700"
         "&family=IBM+Plex+Sans:wght@400;500&family=Martian+Mono:wdth,wght@75..112.5,300..500"
         "&family=Tiny5&display=swap")
NAV = [("ABOUT", "about/"), ("PROJECTS", "projects/"), ("CONTACT", "contact/")]


def versioned(name):
    """assets/style.css?v=<hash>: the address changes whenever the file does, so a returning visitor's
    browser never pairs a new page with its saved copy of the old styles or script."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name), "rb") as f:
        return f"assets/{name}?v={hashlib.sha256(f.read()).hexdigest()[:8]}"


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def num(i):
    return f"{i + 1:02d}"


def email_link(p, cls=""):
    u, d = SITE["email_user"], SITE["email_domain"]
    return (f'<a class="js-email {cls}" data-u="{e(u)}" data-d="{e(d)}" href="{p}contact/">'
            f'{e(u)} [at] {e(d.replace(".", " [dot] "))}</a>')


def placeholder(label, caption=None, ratio="16/9", cls="", decorative=False):
    """Image slot. decorative=True for thumbnails inside a link or button whose text already names
    the project, so screen readers don't read the image label as part of the link name."""
    cap = f'<figcaption>{e(caption)}</figcaption>' if caption else ""
    if decorative:
        fig_attr, ph_attr = ' aria-hidden="true"', ""
    else:
        fig_attr, ph_attr = "", f' role="img" aria-label="Image coming soon: {e(label)}"'
    return (f'<figure class="frame {cls}"{fig_attr}><div class="ph" style="aspect-ratio:{ratio}"{ph_attr}>'
            f'<span>[ img: {e(label)} ]</span></div>{cap}</figure>')


def ext_link(label, href, cls="link"):
    return (f'<a class="{cls}" href="{href}" target="_blank" rel="noopener">{e(label)}'
            '<span class="sr-only"> (opens in new tab)</span></a>')


def page(rel_out, title, desc, body, active=None, p=None):
    depth = rel_out.count("/")
    p = p if p is not None else "../" * depth
    home = p or "./"
    canonical = SITE["base_url"] + rel_out.replace("index.html", "")
    nav = "".join(
        f'<a href="{p}{href}"{" class=\"active\" aria-current=\"page\"" if label == active else ""}>{label}</a>'
        for label, href in NAV)
    full_title = f"{title} | {SITE['name']}" if title else f"{SITE['name']} | Game Designer"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{p}{versioned('style.css')}">
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a class="brand" href="{home}" aria-label="Natapatr Lorsathian, home">
    {nl_logo(inline=True)}
    <span class="brand-text"><span class="brand-name">NATAPATR LORSATHIAN</span><span class="brand-role">GAME DESIGNER</span></span>
  </a>
  <nav class="site-nav" aria-label="Main">{nav}</nav>
  <div class="read" aria-hidden="true"><span class="read-label">SCROLL</span><span class="read-cells"></span><span class="read-pct">0%</span></div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="footer-links">
    {email_link(p, 'link')}
    {ext_link('LinkedIn', SITE['linkedin'])}
    {ext_link('itch.io', SITE['itch'])}
  </div>
  <p class="footer-note">&copy; {SITE['published']} {SITE['name']}</p>
</footer>
<script src="{p}{versioned('site.js')}"></script>
</body>
</html>
"""
    write(rel_out, html)


TAG_STYLE = {
    # tag: (css class, 5x5 pixel icon rows)
    "Gameplay Design": ("t-gameplay", [".X...", "XXX..", ".X.X.", "...X.", "....."]),   # d-pad + button
    "Level Design": ("t-level", ["....X", "...XX", "..XXX", ".XXXX", "XXXXX"]),          # stairs
    "UX/UI Design": ("t-ux", ["X....", "XX...", "XXX..", "XX...", "..X.."]),             # cursor
}


def tag_chips(tags, full=False, label=None, link=None):
    """Discipline chips. With a label they become a labelled list (home profile window); with
    link (the path to the site root) each chip opens the Projects page filtered to it (#level).
    Inside project links they stay plain spans."""
    item = "li" if label else "span"
    out = ""
    for t in tags:
        cls, icon = TAG_STYLE.get(t, ("", []))
        px = "".join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for y, r in enumerate(icon) for x, ch in enumerate(r) if ch == "X")
        svg = f'<svg viewBox="0 0 5 5" aria-hidden="true" shape-rendering="crispEdges">{px}</svg>' if px else ""
        short = e(t.replace(" Design", ""))
        text = f'<span>{short}<span class="long"> Design</span></span>' if full else short   # phones drop "Design"
        if link is not None:
            out += (f'<{item}><a class="chip chip-link {cls}" href="{link}projects/#{cls[2:]}" '
                    f'aria-label="{e(t)} projects">{svg}{text}</a></{item}>')
        else:
            out += f'<{item} class="chip {cls}">{svg}{text}</{item}>'
    if label:
        return f'<ul class="chips" aria-label="{e(label)}">{out}</ul>'
    return f'<span class="chips">{out}</span>'


def stat(pr, key):
    return dict(pr["stats"]).get(key, "")


def spec_strip(pr):
    """Year / team / engine as a compact HUD readout instead of a sentence."""
    team = stat(pr, "Team size").split(" (")[0]     # compact row: "5", the page shows "5 (4 at the jam)"
    # short engine names: the full ones (shown on the project pages) don't fit this column
    engine = (stat(pr, "Engine").replace("Unreal Editor for Fortnite (UEFN)", "UEFN")
              .replace("Unreal Engine", "Unreal"))
    cells = [("YEAR", pr["year"]), ("TEAM", team), ("ENGINE", engine)]
    return ('<span class="m-spec">' + "".join(
        f'<span><b>{e(k)}</b>{e(v)}</span>' for k, v in cells) + "</span>")


def cover_clip(pr, p):
    """Muted loop on top of a cover. Nothing downloads until site.js plays it (hover or keyboard focus)."""
    if not pr.get("cover_clip"):
        return ""
    return (f'<video class="cover-clip" src="{p}assets/{e(pr["cover_clip"])}" muted loop playsinline preload="none" '
            f'tabindex="-1" aria-hidden="true"></video>')


def cover_thumb(pr, p):
    """Small cover for project lists and cards: the small copy of the trailer poster or main picture."""
    img = pr["trailer"]["poster"] if pr.get("trailer") else pr.get("hero", {}).get("img")
    if not img:
        return placeholder(pr['hero_ph'], None, '16/9', decorative=True)
    src = img.rsplit(".", 1)[0] + "-sm.webp"
    return (f'<figure class="frame" aria-hidden="true"><div class="ph has-media"><img src="{p}assets/{e(src)}" alt="" '
            f'width="480" height="270" loading="lazy" decoding="async">{cover_clip(pr, p)}</div></figure>')


def mission_list(p, projects):
    rows = ""
    for i, pr in projects:
        title = pr["title"]
        rows += f"""
  <a class="mission" href="{p}projects/{pr['slug']}/" data-tags="{e(' '.join(TAG_STYLE[t][0] for t in pr['tags']))}">
    <span class="m-id" aria-hidden="true">{num(i)}</span>
    <span class="m-thumb">{cover_thumb(pr, p)}</span>
    <span class="m-name"><span class="m-title">{e(title)}<span class="slash" aria-hidden="true">/</span></span><span class="m-genre">{e(pr['genre'])}</span>{tag_chips(pr['tags'])}</span>
    {spec_strip(pr)}
  </a>"""
    return f'<nav class="missions" aria-label="Projects">{rows}\n</nav>'


def pick_cards(p, slugs):
    """Compact cards for the home page picks (the Projects page has the full rows)."""
    cards = ""
    for slug in slugs:
        i, pr = next((i, pr) for i, pr in enumerate(PROJECTS) if pr["slug"] == slug)
        cards += f"""
  <a class="card" href="{p}projects/{slug}/">
    {cover_thumb(pr, p)}
    <span class="card-head"><span class="m-title">{e(pr['title'])}<span class="slash" aria-hidden="true">/</span></span><span class="card-id" aria-hidden="true">{num(i)}</span></span>
    <span class="m-genre">{e(pr['genre'])}</span>{tag_chips(pr['tags'])}
  </a>"""
    return f'<div class="cards">{cards}\n</div>'


def filter_bar():
    opts = [("all", "All", len(PROJECTS))] + [
        (cls, t.replace(" Design", ""), sum(t in pr["tags"] for pr in PROJECTS)) for t, (cls, _) in TAG_STYLE.items()]
    btns = "".join(
        f'<button type="button" class="filter{" " + cls if cls != "all" else ""}" data-filter="{cls}" '
        f'aria-pressed="{"true" if cls == "all" else "false"}">{e(label)}<span class="count">{n:02d}</span></button>'
        for cls, label, n in opts)
    return (f'<div class="filters" role="group" aria-label="Filter projects by discipline">'
            f'<span class="filters-label" aria-hidden="true">FILTER /</span>{btns}'
            f'<span class="filter-status" aria-live="polite"></span></div>')


BADGE_ICON = {
    "award": ["XXXXX", "XXXXX", ".XXX.", "..X..", ".XXX."],   # trophy
    "status": [".....", ".XXX.", ".XXX.", ".XXX.", "....."],  # status light
}


def badges(items):
    out = ""
    for kind, label in items:
        px = "".join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for y, r in enumerate(BADGE_ICON[kind])
                     for x, ch in enumerate(r) if ch == "X")
        out += (f'<span class="badge b-{kind}"><svg viewBox="0 0 5 5" aria-hidden="true" '
                f'shape-rendering="crispEdges">{px}</svg>{e(label)}</span>')
    return f'<div class="badges">{out}</div>'


def doc_head(no, title, sub=None, tag="h1", cls=""):
    """Datasheet heading: dim number and title share a baseline; the sub-line sits on its own row
    under the title, so it never pushes the title out of line."""
    no_html = f'<span class="doc-no" aria-hidden="true">{e(no)}</span>' if no else ""
    sub_html = f'<p class="doc-sub">{e(sub)}</p>' if sub else ""
    return (f'<header class="doc-head {cls}">{no_html}<{tag} class="doc-title">{e(title)}</{tag}>{sub_html}</header>')


def page_head(no, title, sub=None):
    return doc_head(no, title, sub, cls="compact")


def section_head(n, label, tag="h2"):
    return f'<{tag} class="sec"><span class="sec-no" aria-hidden="true">{e(n)}</span>{e(label)}</{tag}>'


def window(title, inner, tag=None, attrs="", cls="", heading=None):
    """Content window: sharp frame, mint corner brackets, title bar with decorative lights.
    A tag (e.g. NEW) sits with the title on the left, away from the lights, so it doesn't
    read as a clickable control."""
    tg = f'<span class="window-tag">{e(tag)}</span>' if tag else ""
    t = heading or "span"   # e.g. "h2" where the window title is the section's heading
    return (f'<div class="window {cls}"{attrs}><div class="window-bar"><{t} class="window-title">{e(title)}{tg}</{t}>'
            f'<span class="window-lights" aria-hidden="true"><i></i><i></i><i></i></span></div>'
            f'<div class="window-body">{inner}\n    </div></div>')


def build_home():
    p = ""
    f = PROJECTS[0]
    links = ext_link(*f["links"][0])                                          # Steam only on home
    tools = "".join(f'<li class="chip t-tool">{e(t)}</li>' for t in HOME["tools"])
    # Dialogue box: the name sits in the top edge and the bio is the spoken line. The portrait is a small
    # screen where site.js plays a tiny block game with Nat as the block (decorative).
    profile = f"""<div class="pf"><div class="pt-screen" data-portrait aria-hidden="true"><canvas></canvas></div>
      <div class="pf-right">
        <div class="pf-say">
          <div class="pf-tag"><h1 class="hero-intro">{e(HOME['player'])}<span class="sr-only">, game designer</span><span class="cursor" aria-hidden="true">_</span></h1></div>
          <p class="hero-bio">{e(HOME['bio'])}</p>
        </div>
        <div class="pf-row">
          <div><p class="hud-label" aria-hidden="true">{e(HOME['class_label'])}</p><div class="class-chips">{tag_chips(HOME['classes'], full=True, label="Disciplines", link=p)}</div></div>
          <div><p class="hud-label" aria-hidden="true">{e(HOME['loadout_label'])}</p><ul class="chips tools" aria-label="Tools I work in">{tools}</ul></div>
        </div>
      </div></div>"""
    body = f"""
<section class="hero wrap">
  {window(HOME['profile_title'], profile, cls="pf-win")}
</section>

<a class="scroll-cue" href="#quest" tabindex="-1" aria-hidden="true"><span>SCROLL</span><svg viewBox="0 0 5 3" shape-rendering="crispEdges"><rect x="0" y="0" width="1" height="1"/><rect x="4" y="0" width="1" height="1"/><rect x="1" y="1" width="1" height="1"/><rect x="3" y="1" width="1" height="1"/><rect x="2" y="2" width="1" height="1"/></svg></a>

<section class="wrap featured" id="latest" aria-label="Latest project">
  {window(HOME['latest_title'], f"""
    <div class="featured-grid">
      <a class="featured-media" href="{p}projects/{f['slug']}/" tabindex="-1" aria-hidden="true">{feat_media(f, p)}</a>
      <div class="featured-body">
        {doc_head(None, f['title'], None, tag="h2", cls="featured-head")}
        {badges(f.get('badges', []))}
        <p class="feat-tag">{e(f.get('tagline', f['blurb']))}</p>
        <div class="links">{links}<a class="link internal" href="{p}projects/{f['slug']}/">Full breakdown</a></div>
      </div>
    </div>""", tag=HOME["latest_tag"])}
</section>

<section class="quest" id="quest" aria-label="Design quest" data-rip>
  <span class="quest-seam" aria-hidden="true"></span>
  <div class="quest-band">
    <p class="quest-label">{e(HOME['quest_label'])}</p>
    <p class="quest-title">{e(HOME['quest'])}</p>
    <p class="quest-reward">{e(HOME['reward'])}</p>
  </div>
</section>

<section class="wrap more" aria-labelledby="more-title">
  <h2 class="sec" id="more-title"><span class="sec-no" aria-hidden="true">/ PICKS</span>More projects</h2>
  {pick_cards(p, HOME['picks'])}
  <div class="links more-all"><a class="link internal" href="{p}projects/">All {len(PROJECTS)} projects</a></div>
</section>
"""
    page("index.html", None, SITE["description"], body, p=p)


def build_about():
    # Full transcript as plain HTML (what visitors without JavaScript see); site.js replaces it
    # with the interactive version using the JSON script below.
    # Link answers: {"link": text, "to": "latest"} -> first project in PROJECTS; "contact" -> Contact.
    latest = PROJECTS[0]["slug"]
    host = SITE["base_url"].split("://", 1)[1]
    targets = {"latest": f"projects/{latest}", "contact": "contact"}
    def resolve(a):
        if isinstance(a, dict):
            path = targets[a["to"]]
            return {"link": a["link"], "href": f"../{path}/", "url": host + path}
        return a
    topics = [dict(t, a=[resolve(a) for a in t["a"]]) for t in ABOUT["topics"]]

    def nat_bubble(a):
        if isinstance(a, dict):
            return (f'<div class="bubble them link-msg"><a href="{a["href"]}">'
                    f'<span class="lm-text">{e(a["link"])}</span>'
                    f'<span class="lm-url">{e(a["url"])}</span></a></div>')
        return f'<div class="bubble them"><p>{e(a)}</p></div>'

    fallback = "".join(nat_bubble(t) for t in ABOUT["intro"])
    for t in topics:
        fallback += f'<div class="bubble me"><p>{e(t["q"])}</p></div>'
        fallback += "".join(nat_bubble(a) for a in t["a"])
    data = json.dumps({"intro": ABOUT["intro"], "topics": topics,
                       "final": ABOUT["final"], "finalHref": "../projects/"}).replace("</", "<\\/")
    body = f"""
<section class="wrap section-page">
  {page_head('01', ABOUT['title'])}
  <div class="window chat-window"><div class="window-bar"><span class="window-title">MESSAGES</span><span class="window-lights" aria-hidden="true"><i></i><i></i><i></i></span></div>
  <div class="chat" data-chat>
    <div class="chat-head">
      <span class="avatar" aria-hidden="true">N</span>
      <div><p class="chat-name">Nat</p><p class="chat-status">online</p></div>
    </div>
    <div class="chat-log" aria-live="polite">{fallback}</div>
    <div class="chat-options" role="group" aria-label="Reply options"><a class="chat-opt final" href="../projects/">{e(ABOUT['final'])}</a></div>
  </div></div>
  <script type="application/json" id="chat-data">{data}</script>
</section>
"""
    page("about/index.html", "About", "About Nat - a versatile game designer who enjoys UX/UI and level design the most.",
         body, active="ABOUT")


def build_projects():
    body = f"""
<section class="wrap">
  {page_head('02', 'Game projects')}
  {window("PROJECT INDEX", filter_bar() + mission_list('../', list(enumerate(PROJECTS))), cls="list-window")}
</section>
"""
    page("projects/index.html", "Projects", "Game design projects by Natapatr (Nat) Lorsathian.", body,
         active="PROJECTS")


def tidy(t):
    """Escape, then keep a number that ends a phrase on the same line as the word before it
    ("level 2", "World 1"), so it never starts a line on its own."""
    return re.sub(r"(\S) (\d+[+%]?)(?=[\s,.;:)]|$)", "\\1&nbsp;\\2", e(t))


def pdr(problem, decision, result, marked=False):
    """marked: True when the image has numbered markers. Then every decision bullet is numbered
    (1, 2, 3...) instead of "+", and markers on the image reuse those numbers, so the text reads
    as the image's legend (an image may show only some of the numbers)."""
    rows = [("01", "PROBLEM", problem, ""), ("02", "DECISION", decision, " dec"), ("03", "RESULT", result, "")]
    def body(t, legend=False):   # a string is one paragraph; a list becomes "+" bullets
        if isinstance(t, (list, tuple)):
            items = "".join(
                f'<li class="m" data-m="{i + 1}">{tidy(x)}</li>' if legend and marked else f"<li>{tidy(x)}</li>"
                for i, x in enumerate(t))
            return f'<ul class="plus-list pdr-list">{items}</ul>'
        return tidy(t)
    return '<dl class="pdr">' + "".join(
        f'<div class="{c.strip()}"><dt><b>{n}</b>{lbl}</dt><dd>{body(t, c == " dec")}</dd></div>'
        for n, lbl, t, c in rows) + "</dl>"


def media_el(base, file, alt):
    """One still or clip. Clips are muted loops: site.js plays the one on screen and pauses the
    rest; with reduced motion they stay paused with controls. The poster is the same name in .webp."""
    stem = file.rsplit(".", 1)[0]
    if file.endswith(".mp4"):
        return (f'<video class="hl-media" src="{base}{e(file)}" poster="{base}{e(stem)}.webp" muted loop playsinline '
                f'preload="none" aria-label="{e(alt)}"></video>')
    return f'<img class="hl-media" src="{base}{e(file)}" alt="{e(alt)}" width="1200" height="900" loading="lazy" decoding="async">'


def note_frames(nt):
    """A note's frames on the picture: (x, y, text) = one default frame centered at x %, y %;
    (x, y, w, h, text) = a frame w % by h % of the picture; ([frames], text) = several frames."""
    if len(nt) == 2 and isinstance(nt[0], list):
        return nt[0]
    return [tuple(nt[:-1])]


def frame_html(f, m, num=""):
    """One see-through frame, centered on what it marks; sized to cover it when w / h are given."""
    if not f:
        return ""
    size = f";width:{f[2]}%;height:{f[3]}%" if len(f) == 4 else ""
    cls = "mk mk-n" if num else "mk"
    inner = f"<i>{num}</i>" if num else ""
    return f'<span class="{cls}" data-m="{m}" style="left:{f[0]}%;top:{f[1]}%{size}" aria-hidden="true">{inner}</span>'


def sw_label(t):
    """Switch button text. "STEP 3" shows as "3" on phones so a 5-option row stays on one line."""
    w = t.split(" ")
    if len(w) == 2 and w[0] == "STEP" and w[1].isdigit():
        return f'<span class="sw-w">{e(w[0])} </span>{e(w[1])}'
    return e(t)


def hl_figure(label, caption, fig, base=""):
    """Highlight picture: a fixed 16:9 frame, then a bar with the switch (2-3 options) and the
    caption, then the notes for the pane on show. Same size and place on every tab.
    fig = {"switch": (labels), "media": [(file, alt, notes), ...] one per label}
    notes: up to 3 per pane; (x %, y %, text) puts a numbered marker on the picture,
    a plain string is a line without a marker. Opens on the last pane (the final version)."""
    media = fig.get("media") or []
    sw = fig.get("switch") or ()
    n = max(len(media), len(sw), 1)
    show = fig.get("open", n - 1)     # pane shown first: the final version, or step 1 of a sequence
    def notes_of(i):
        return media[i][2] if i < len(media) and media[i] and len(media[i]) > 2 else []
    def steps_of(i):
        m = media[i] if i < len(media) else None
        return m["steps"] if isinstance(m, dict) else None
    def pane(idx):
        on = " on" if idx == show else ""
        st = steps_of(idx)
        if st:      # a sequence: one picture per step, picked from the numbered step list under it
            boxes = "".join(
                f'<div class="hl-box hl-stepbox{" on" if k == 0 else ""}" data-step="{k + 1}">{media_el(base, f, alt)}'
                + "".join(frame_html(f, k + 1, k + 1) for f in (xy if isinstance(xy, list) else [xy] if xy else []))
                + "</div>" for k, (f, alt, _, xy) in enumerate(st))
            return f'<div class="ph ba-pane has-media{on}" data-pane="{idx}">{boxes}</div>'
        if idx < len(media) and media[idx]:
            k = 0; marks = ""
            for nt in notes_of(idx):
                if isinstance(nt, (list, tuple)):
                    k += 1
                    marks += "".join(frame_html(f, k) for f in note_frames(nt))
            return (f'<div class="ph ba-pane has-media{on}" data-pane="{idx}"><div class="hl-box">'
                    f'{media_el(base, media[idx][0], media[idx][1])}{marks}</div></div>')
        return (f'<div class="ph ba-pane{on}" data-pane="{idx}" role="img" aria-label="Image coming soon: {e(label)}">'
                f'<span>[ img: {e(label)} ]</span></div>')
    def notes(idx):
        on = " on" if idx == show else ""
        st = steps_of(idx)
        if st:
            items = "".join(
                f'<li class="m" data-m="{k + 1}"><button type="button" class="hl-step" data-step="{k + 1}" '
                f'aria-pressed="{"true" if k == 0 else "false"}"><span class="sn" aria-hidden="true">{k + 1}</span>'
                f'<span><span class="sr-only">Step {k + 1}: </span>{tidy(txt)}</span></button></li>'
                for k, (_, _, txt, _) in enumerate(st))
            return f'<ol class="hl-notes hl-steps{on}" data-pane="{idx}" aria-label="Steps, each shows its picture">{items}</ol>'
        k = 0; items = ""
        for nt in notes_of(idx):
            if isinstance(nt, (list, tuple)):
                k += 1
                items += f'<li class="m" data-m="{k}">{tidy(nt[-1])}</li>'
            else:
                items += f"<li>{tidy(nt)}</li>"
        on = " on" if idx == show else ""
        return f'<ul class="hl-notes{on}" data-pane="{idx}">{items}</ul>' if items else ""
    panes = "".join(pane(i) for i in range(n))
    note_html = "".join(notes(i) for i in range(n))
    if len(sw) > 1:
        btns = "".join(f'<button type="button" aria-pressed="{"true" if i == show else "false"}" data-show="{i}">{sw_label(t)}</button>'
                       for i, t in enumerate(sw))
        names = (", ".join(t.lower() for t in sw[:-1]) + " or " + sw[-1].lower()) if len(sw) > 2 else f"{sw[0].lower()} or {sw[1].lower()}"
        switch, attr = f'<span class="ba-switch" role="group" aria-label="Show {e(names)}">{btns}</span>', " data-ba"
    else:
        switch, attr = "", ""
    return (f'<figure class="frame hl-fig"{attr}><div class="hl-stage">{panes}</div>'
            f'<figcaption><span class="hl-bar">{switch}<span class="hl-cap">{e(caption)}</span></span>{note_html}</figcaption></figure>')


def thumb_src(fig):
    """Small still for the Overview menu: the last pane (the final version), or fig["thumb"] when set."""
    if not fig.get("media"):
        return None
    if fig.get("thumb"):
        return fig["thumb"].rsplit(".", 1)[0] + "-sm.webp"
    last = [m for m in fig["media"] if m][-1]
    if isinstance(last, dict):
        last = last["steps"][-1]
    return last[0].rsplit(".", 1)[0] + "-sm.webp"


def trailer(tr, caption, base):
    """Click-to-load YouTube player: a 3 KB poster and play button until pressed, then the real
    player (privacy-enhanced domain). Without JS it is a plain link to the video."""
    vid = e(tr["youtube"])
    return (f'<figure class="frame hero-ph hero-video"><a class="yt" href="https://youtu.be/{vid}" data-yt="{vid}" '
            f'rel="noopener"><img src="{base}{e(tr["poster"])}" alt="" width="1600" height="900" decoding="async">'
            f'<span class="yt-play" aria-hidden="true"><svg viewBox="0 0 5 5" shape-rendering="crispEdges"><path d="M1 0h1v1h1v1h1v1H3v1H2v1H1z"/></svg></span>'
            f'<span class="sr-only">Play the {e(tr["label"].lower())} (YouTube)</span></a>'
            f'<figcaption>{e(caption)}</figcaption></figure>')


def hero_media(pr, p):
    """Main picture in PROJECT FILE: trailer, still, or a labeled placeholder."""
    if pr.get("trailer"):
        return trailer(pr["trailer"], "FIG. 00 / " + pr["trailer"]["label"], p + "assets/")
    cap = "FIG. 00 / " + pr["title"]
    if pr.get("hero"):
        h = pr["hero"]
        if h.get("clip"):
            return (f'<figure class="frame hero-ph hero-clip"><div class="ph has-media">{media_el(p + "assets/", h["clip"], h["clip_alt"])}</div>'
                    f'<figcaption>{e(cap)}</figcaption></figure>')
        return (f'<figure class="frame hero-ph"><div class="ph has-media"><img src="{p}assets/{e(h["img"])}" alt="{e(h["alt"])}" '
                f'width="1600" height="900" decoding="async"></div><figcaption>{e(cap)}</figcaption></figure>')
    return placeholder(pr["hero_ph"], cap, "16/9", "hero-ph")


def feat_media(f, p):
    """Home page Latest window: the trailer poster when there is one."""
    if f.get("trailer"):
        return (f'<figure class="frame"><div class="ph has-media"><img src="{p}assets/{e(f["trailer"]["poster"])}" alt="" '
                f'width="1600" height="900" decoding="async">{cover_clip(f, p)}</div><figcaption>FIG. 01 / {e(f["title"])}</figcaption></figure>')
    return placeholder(f['hero_ph'], 'FIG. 01 / ' + f['title'])


def cap_title(t):
    """Tab title in caption case, keeping acronyms such as UI / UX / AI upper-case."""
    keep = {"UI", "UX", "AI", "HUD", "3D", "2D"}
    small = {"and", "or", "of", "the", "a", "an", "to", "in", "on", "for", "vs"}
    words = t.split()
    return " ".join(w if w in keep else (w.lower() if i and w.lower() in small else w.capitalize())
                    for i, w in enumerate(words))


def design_log(pr):
    """Tabbed DESIGN LOG window: Overview (contributions + highlight menu), one tab per highlight
    (image beside problem / decision / result), Retrospective. Above 900px all panes share one grid
    cell, so the window keeps the same size on every tab; on smaller screens each tab sizes itself."""
    log = DESIGN_LOG.get(pr["slug"], {"highlights": []})
    hls = log["highlights"]
    contrib = "".join(f"<li>{e(t)}</li>" for t in pr["history"])
    hls = [tuple(h) for h in hls]
    def teaser(h):      # optional short menu line, else the (first) problem
        t = h[5] if len(h) > 5 else h[2]
        return t[0] if isinstance(t, (list, tuple)) else t
    base = f"../../assets/img/{pr['slug']}/"
    def thumb(h, img):
        src = thumb_src(h[6]) if len(h) > 6 else None
        if not src:
            return placeholder(img, decorative=True)
        return f'<img src="{base}{src}" alt="" width="480" height="270" loading="lazy" decoding="async">'
    menu = "".join(
        f'<button type="button" class="dl-open" data-go="{k + 1}"><span class="dl-thumb">{thumb(h, img)}</span>'
        f'<span class="dl-mtext"><span class="dl-mno">{k + 1:02d}</span><span class="dl-mtitle">{e(t)}</span>'
        f'<span class="dl-mteaser">{e(teaser(h))}</span></span><span class="dl-go" aria-hidden="true">OPEN &rarr;</span></button>'
        for k, h in enumerate(hls) for t, img in [h[:2]])
    menu_html = f'<div><h3 class="dl-h">HIGHLIGHTS</h3><div class="dl-menu">{menu}</div></div>' if hls else ""
    tabs = [("OVERVIEW", f'''<div class="dl-overview">{menu_html}<div class="dl-history"><h3 class="dl-h">{e(pr['history_title'].upper())}</h3>
      <ul class="plus-list">{contrib}</ul></div></div>''')]
    for k, (t, img, prob, dec, res, *rest) in enumerate(hls):
        fig = rest[1] if len(rest) > 1 else {}
        marked = bool(fig.get("marks"))
        tabs.append((f"{k + 1:02d} {t}", f'<div class="hl-grid">{hl_figure(img, f"FIG. {k + 1:02d} / {cap_title(t)}", fig, base)}'
                     f'<div>{pdr(prob, dec, res, False)}</div></div>'))
    # the lesson always uses the same label + text style as the highlight tabs, with or without a picture;
    # a project without a written lesson has no Retrospective tab
    if log.get("retrospective"):
        retro = f'<dl class="pdr"><div><dt><b>01</b>LESSON</dt><dd>{tidy(log["retrospective"])}</dd></div></dl>'
        if log.get("retro_fig"):
            retro = (f'<div class="hl-grid">{hl_figure("Retrospective", f"FIG. {len(hls) + 1:02d} / Retrospective", log["retro_fig"], base)}'
                     f'<div>{retro}</div></div>')
        tabs.append(("RETROSPECTIVE", retro))
    n = len(tabs)
    tl = "".join(
        f'<button type="button" class="dl-tab" role="tab" id="dl-t{i}" aria-controls="dl-p{i}" '
        f'aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">'
        f'<span class="dl-pip{" seen" if i == 0 else ""}" aria-hidden="true"></span>{e(t)}</button>'
        for i, (t, _) in enumerate(tabs))
    panes = "".join(
        f'<div class="dl-pane{" on" if i == 0 else ""}" role="tabpanel" id="dl-p{i}" aria-labelledby="dl-t{i}" tabindex="0">'
        f'<div class="dl-content">{c}</div>'
        f'<div class="dl-step"><button type="button" class="dl-prev"{" disabled" if i == 0 else ""}><span aria-hidden="true">&larr; </span>Prev</button>'
        f'<span class="dl-count">{i + 1:02d} / {n:02d}</span>'
        f'<button type="button" class="dl-next"{" disabled" if i == n - 1 else ""}>Next<span aria-hidden="true"> &rarr;</span></button></div></div>'
        for i, (_, c) in enumerate(tabs))
    return (f'<div class="window dl" data-log><div class="window-bar"><h2 class="window-title">DESIGN LOG</h2>'
            f'<span class="window-lights" aria-hidden="true"><i></i><i></i><i></i></span></div>'
            f'<div class="dl-tabs" role="tablist" aria-label="Design log">{tl}</div><div class="dl-panes">{panes}</div></div>')


def build_project(i, pr):
    p = "../../"
    rows = "".join(f'<div class="row"><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in pr["stats"])
    role_rows = f'<div class="row"><dt>Roles</dt><dd>{e(pr["roles"].replace(" | ", " / "))}</dd></div>'
    spec = f"""<dl class="readout">
      <div class="grp">SPECS</div>{rows}
      <div class="grp">ROLE</div>{role_rows}
    </dl>"""
    links = "".join(ext_link(lbl, href) for lbl, href in pr["links"])
    links = f'<div class="links">{links}</div>' if links else ""
    trophy = "".join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for y, r in enumerate(BADGE_ICON["award"])
                     for x, ch in enumerate(r) if ch == "X")
    trophy = f'<svg viewBox="0 0 5 5" aria-hidden="true" shape-rendering="crispEdges">{trophy}</svg>'
    awards = "".join(f"<li>{trophy}{e(a)}</li>" for a in pr.get("awards", []))
    awards = f'<div class="file-awards"><h3 class="grp">AWARDS</h3><ul>{awards}</ul></div>' if awards else ""
    overview = "".join(f"<p>{e(t)}</p>" for t in pr["overview"])
    history = "".join(f"<li>{e(t)}</li>" for t in pr["history"])
    n = 2
    sections = ""
    for k, (heading, paras, ph) in enumerate(pr["sections"]):
        n += 1
        text = "".join(f"<p>{e(t)}</p>" for t in paras)
        sections += f"""
  <section class="split{" flip" if k % 2 else ""}">
    <div>{section_head(f"{n}.0", heading)}<div class="prose">{text}</div></div>
    {placeholder(ph, f"FIG. {num(k + 1)} / {heading}")}
  </section>"""
    gallery = ""
    if pr["gallery_ph"]:
        gallery = '<div class="gallery">' + "".join(
            placeholder(g, f"FIG. {num(len(pr['sections']) + j + 1)} / {g}") for j, g in enumerate(pr["gallery_ph"])) + "</div>"
    prev_pr = PROJECTS[i - 1]
    next_pr = PROJECTS[(i + 1) % len(PROJECTS)]
    body = f"""
<article class="wrap project">
  <nav class="proj-nav" aria-label="Project navigation">
    <a class="back link internal" href="{p}projects/"><span class="pn-full">All projects</span><span class="pn-short">Projects</span></a>
    <span class="proj-step">
      <a class="link internal prev" href="{p}projects/{prev_pr['slug']}/" aria-label="Previous project: {e(prev_pr['title'])}"><span class="pn-full">{num(i - 1 if i else len(PROJECTS) - 1)} / {e(prev_pr['title'])}</span><span class="pn-short">Prev</span></a>
      <span class="proj-count" aria-hidden="true">{num(i)}<b>/</b>{len(PROJECTS):02d}</span>
      <a class="link internal" href="{p}projects/{next_pr['slug']}/" aria-label="Next project: {e(next_pr['title'])}"><span class="pn-full">{num((i + 1) % len(PROJECTS))} / {e(next_pr['title'])}</span><span class="pn-short">Next</span></a>
    </span>
  </nav>
  {doc_head(num(i), pr['title'], f"{pr['subtitle']} / {pr['year']} / {pr['kind']}", cls="page-head")}
  {window("PROJECT FILE", f"""
    <div class="file-grid">
      <div class="file-main">
        {hero_media(pr, p)}
        <p class="file-pitch">{e(pr['blurb'])}</p>
        {f'<p class="file-plays">{e(pr["plays"])}</p>' if pr.get('plays') else ''}
      </div>
      <div class="file-side">
        {spec}
        {awards}
        {links}
      </div>
    </div>""", cls="file-window", heading="h2")}
  {design_log(pr)}
</article>
"""
    page(f"projects/{pr['slug']}/index.html", pr["title"],
         f"{pr['title']} - {pr['blurb']}", body, active="PROJECTS")


def build_contact():
    lines = "".join(f"<p>{e(t)}</p>" for t in CONTACT["lines"])
    body = f"""
<section class="wrap section-page">
  {page_head('03', 'Contact me')}
  {window("COMMS", f"""
    <div class="contact-grid"><div>
    {section_head('/ RESUME', CONTACT['heading'])}
    <div class="note prose">{lines}</div>
    </div><div>
    {section_head('/ CHANNELS', 'Reach me at')}
    <dl class="readout contact">
      <div class="row"><dt>Email</dt><dd>{email_link('../')}</dd></div>
      <div class="row"><dt>LinkedIn</dt><dd>{ext_link(SITE['linkedin_label'], SITE['linkedin'], '')}</dd></div>
      <div class="row"><dt>itch.io</dt><dd>{ext_link('twonah.itch.io', SITE['itch'], '')}</dd></div>
    </dl>
    </div></div>""", cls="contact-window")}
</section>
"""
    page("contact/index.html", "Contact", "Contact Nat for game design roles and a tailored resume.", body,
         active="CONTACT")


def build_404():
    body = """
<section class="wrap section-page">
  <h1 class="sec"><span class="sec-no" aria-hidden="true">/ 404</span>Level not found</h1>
  <div class="prose"><p>This room doesn't exist (yet). Respawn at the start?</p></div>
  <div class="links"><a class="link internal" href="/portfolio/">Back to home</a></div>
</section>
"""
    page("404.html", "Not found", "Page not found.", body, p="/portfolio/")


# NL logo, in px at its top-bar size (44 x 36), so straight edges land on whole pixels. Thick strokes are 10
# wide, thin ones 3; the N's solid ends and the L's foot are all 6 tall, so the foot doesn't outweigh the N.
# Every gap is 4: grooves, between the letters, and around the eyes. The N's right groove stops at y = 30,
# level with the top of the L's foot.
LOGO_W, LOGO_H = 44, 36
LOGO_ROUND = 0.5   # corner radius: just enough to take the edge off
LOGO_N = [(0, 0), (10, 0), (10, 30), (14, 30), (14, 0), (17, 0), (17, 36), (7, 36), (7, 6), (3, 6), (3, 36), (0, 36)]
LOGO_L = [(21, 0), (24, 0), (24, 30), (44, 30), (44, 36), (21, 36)]
LOGO_EYES = [(28, 18), (36, 18)]   # each 4 x 8


def round_poly(pts, r):
    """SVG path for a polygon with every corner, outer and inner, rounded by r."""
    out, n = [], len(pts)
    for i, (cx, cy) in enumerate(pts):
        def toward(q, d):
            length = ((q[0] - cx) ** 2 + (q[1] - cy) ** 2) ** 0.5
            return f"{round(cx + (q[0] - cx) / length * d, 3):g} {round(cy + (q[1] - cy) / length * d, 3):g}"
        prev, nxt = pts[i - 1], pts[(i + 1) % n]
        out.append(f'{"L" if i else "M"}{toward(prev, r)}C{toward(prev, r * .45)} {toward(nxt, r * .45)} {toward(nxt, r)}')
    return "".join(out) + "Z"


def nl_logo(inline=False):
    """NL logo (2026-12-22). Both letters are one mint colour; the face is the dark space above the L's
    foot, drawn only as two eyes. It needs a dark background. inline=True is the top-bar copy: hidden
    from screen readers (the link has a label) and its eyes blink on hover (.nl-eye in style.css)."""
    attrs = ' class="brand-mark" aria-hidden="true" focusable="false"' if inline else ""
    gid = "nl-g" if inline else "g"
    eyes = "".join(f'<rect class="nl-eye" x="{x}" y="{y}" width="4" height="8" rx="{LOGO_ROUND}"/>'
                   for x, y in LOGO_EYES)
    return (f'<svg xmlns="http://www.w3.org/2000/svg"{attrs} viewBox="0 0 {LOGO_W} {LOGO_H}" width="{LOGO_W}" '
            f'height="{LOGO_H}"><defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="0" '
            f'x2="{LOGO_W}" y2="{LOGO_H}"><stop offset="0" stop-color="#e8fff8"/><stop offset=".55" stop-color="#a6f6da"/>'
            f'<stop offset="1" stop-color="#5fd9b3"/></linearGradient></defs><g fill="url(#{gid})">'
            f'<path d="{round_poly(LOGO_N, LOGO_ROUND)}{round_poly(LOGO_L, LOGO_ROUND)}"/>{eyes}</g></svg>')


def nl_favicon():
    """Tab icon: the L and the eyes on their own dark tile, so it works on light and dark tabs.
    16 x 16 hard pixels; rounded corners would blur at that size."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="64" height="64" shape-rendering="crispEdges">'
            '<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="16" y2="16">'
            '<stop offset="0" stop-color="#e8fff8"/><stop offset=".55" stop-color="#a6f6da"/>'
            '<stop offset="1" stop-color="#5fd9b3"/></linearGradient></defs><path d="M0 0h16v16H0z" fill="#0b1438"/>'
            '<path d="M0 0h2v13h14v3H0zM6 7h2v4H6zM10 7h2v4h-2z" fill="url(#g)"/></svg>')


def tear_edge(seed, cell, depth, width=480, loose=5, fill="#000"):
    """A band edge 'ripped' into pixels: solid along the top, then a stepped contour of whole cells
    (each column 0..depth-1 cells deep, changing by at most one step), with a few loose cells
    breaking away below. Draw it under a solid band; flip it for the other side."""
    rnd = random.Random(seed)
    cols = width // cell
    rects, h = [], 1
    for x in range(cols):
        h = max(0, min(depth - 1, h + rnd.choice((-1, 0, 0, 1))))
        if h:
            rects.append(f'<rect x="{x * cell}" y="0" width="{cell}" height="{h * cell}"/>')
    for _ in range(loose):
        x = rnd.randrange(cols)
        rects.append(f'<rect x="{x * cell}" y="{(depth - 1) * cell}" width="{cell}" height="{cell}"/>')
    hgt = depth * cell
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{hgt}" viewBox="0 0 {width} {hgt}" '
            f'shape-rendering="crispEdges" fill="{fill}">{"".join(rects)}</svg>'), hgt


# Pixel size (px), max depth (cells), loose cells per tile, tile width (px) of the quest band rip.
QUEST_EDGE = {"cell": 24, "depth": 2, "loose": 3, "width": 960}


def build_assets():
    # Design-quest band edges: different seeds top and bottom so the rip doesn't look mirrored.
    for side, seed in (("top", 11), ("bottom", 23)):
        svg, _ = tear_edge(seed, QUEST_EDGE["cell"], QUEST_EDGE["depth"], QUEST_EDGE["width"], QUEST_EDGE["loose"])
        write(f"assets/quest-edge-{side}.svg", svg)
    write("assets/logo.svg", nl_logo())
    write("assets/favicon.svg", nl_favicon())
    here = os.path.dirname(__file__)
    for name in ("style.css", "site.js"):
        with open(os.path.join(here, name), encoding="utf-8") as f:
            write(f"assets/{name}", f.read())


def build_sitemap():
    urls = ["", "about/", "projects/", "contact/"] + [f"projects/{pr['slug']}/" for pr in PROJECTS]
    items = "".join(f"<url><loc>{SITE['base_url']}{u}</loc></url>" for u in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n'
                         f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>\n')


if __name__ == "__main__":
    build_assets()
    for pr in ALL_PROJECTS:      # take down pages of hidden projects
        if pr.get("hidden"):
            shutil.rmtree(os.path.join(ROOT, "projects", pr["slug"]), ignore_errors=True)
    build_home()
    build_about()
    build_projects()
    for i, pr in enumerate(PROJECTS):
        build_project(i, pr)
    build_contact()
    build_404()
    build_sitemap()
    print("Built", 6 + len(PROJECTS), "pages")
