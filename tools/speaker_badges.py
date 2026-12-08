"""Stamp a slide number and the speaker's avatar on the bottom right of every slide.

Edit SPEAKERS, then run: python3 tools/speaker_badges.py
Safe to rerun: old badges are removed first.
"""
import base64, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DECK = ROOT / "dist/revstar-workshop/index.html"

# Slide ranges, inclusive. "both" shows both faces.
SPEAKERS = [
    (2, 2, "both"),
    (3, 18, "maxime"),    # framework
    (19, 44, "marceau"),  # context layer
    (45, 54, "maxime"),   # loop
    (55, 79, "maxime"),   # outbound
    (80, 92, "marceau"),  # inbound
    (93, 100, "both"),    # teardown
]

def avatar(name, ring):
    style = f"width:56px;height:56px;border-radius:50%;border:3px solid {ring};box-sizing:border-box;flex-shrink:0;"
    photo = ROOT / f"tools/avatar-{name}.jpg"
    if photo.exists():
        src = "data:image/jpeg;base64," + base64.b64encode(photo.read_bytes()).decode()
        return f'<img src="{src}" alt="{name.title()}" style="{style}object-fit:cover;">'
    initials = {"marceau": "MB", "maxime": "MB"}[name]
    return (f'<div aria-label="{name.title()}" style="{style}background:rgb(11,131,250);color:#fff;'
            f'font:600 20px/50px Inter,Arial,sans-serif;text-align:center;">{initials}</div>')

def badge(n, who, dark):
    ink, ring = ("rgba(255,255,255,.72)", "rgb(4,7,14)") if dark else ("rgba(4,7,14,.6)", "rgb(249,250,251)")
    names = ["maxime", "marceau"] if who == "both" else [who]
    faces = "".join(
        f'<div style="margin-left:{-14 if i else 0}px;">{avatar(x, ring)}</div>' for i, x in enumerate(names)
    )
    return (f'<!--badge--><div class="slide-badge" style="position:absolute;right:40px;bottom:32px;z-index:50;display:flex;'
            f'align-items:center;gap:16px;pointer-events:none;"><div style="font:500 24px Inter,Arial,sans-serif;'
            f'color:{ink};font-variant-numeric:tabular-nums;">{n}</div><div style="display:flex;">{faces}</div></div><!--/badge-->')

def who_for(n):
    return next((w for a, b, w in SPEAKERS if a <= n <= b), None)

html = DECK.read_text()
html = re.sub(r"<!--badge-->.*?<!--/badge-->", "", html, flags=re.S)  # old badges

out, pos = [], 0
for m in re.finditer(r'<section class="deck-slide" id="(\d+)".*?(<div style="[^"]*" class="slide"[^>]*>)', html, re.S):
    n, who = int(m.group(1)), who_for(int(m.group(1)))
    out.append(html[pos:m.end()])
    pos = m.end()
    if who:
        dark = "background: rgb(4, 7, 14)" in m.group(2)
        out.append(badge(n, who, dark))
out.append(html[pos:])
DECK.write_text("".join(out))
print("stamped", sum(1 for a, b, _ in SPEAKERS for _ in range(a, b + 1)), "slides")
