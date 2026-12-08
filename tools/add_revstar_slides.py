"""Put Ben's RevStar intro and closing slides into the workshop deck.

Reads "RevStar Dec 8 - Intro & Closing Slides.html" (a reveal.js file, 1440x810) and
adds its slides to dist/revstar-workshop/index.html: all but the last at the start,
the last one (thank you) at the end.

Run: python3 tools/add_revstar_slides.py
Safe to rerun: the slides added last time are removed first.

The workshop slides keep their ids (1-100), so the speaker badges, SPEAKERS.md and
notes saved in a browser still point at the right slides.
"""
import html as htmllib, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DECK = ROOT / "dist/revstar-workshop/index.html"
SRC = ROOT / "RevStar Dec 8 - Intro & Closing Slides.html"
SCALE = 1920 / 1440

src = SRC.read_text()
deck = DECK.read_text()

# ---- remove what an earlier run added
deck = re.sub(r"<!--revstar-->.*?<!--/revstar-->\n?", "", deck, flags=re.S)
motion_re = re.compile(r'(<script type="application/json" id="deck-motion">)(.*?)(</script>)', re.S)
motion = json.loads(motion_re.search(deck).group(2))
motion["slides"] = [s for s in motion["slides"] if not s.get("revstar")]

# ---- Ben's styles, limited to his slides (.bn)
styles = re.findall(r"<style>(.*?)</style>", src, re.S)
fonts, custom = styles[0], styles[2]
assert "@font-face" in fonts and "--lime" in custom

def scope(sel):
    sel = sel.strip()
    if sel in (":root", ".reveal", ".reveal .slides", ".reveal .slides section"):
        return ".bn"
    if sel == ".reveal .slides section *":
        return ".bn *"
    if sel.startswith("section.is-dark "):
        return ".bn.is-dark " + sel[len("section.is-dark "):]
    return ".bn " + sel

rules = []
for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", custom):
    rules.append(",".join(scope(s) for s in sel.split(",")) + "{" + body.strip() + "}")
css = (
    fonts
    # what reveal.js gave these slides by default
    + ".bn{position:absolute;left:0;top:0;transform-origin:0 0;transform:scale(%.6f);"
      "font-size:16px;line-height:1;font-weight:400;color:#000;text-align:left;overflow:hidden}\n" % SCALE
    + ".bn img{max-width:none;max-height:none}\n"
    + ".bn-bg{position:absolute;inset:0;background-size:cover;background-position:50% 50%;background-repeat:no-repeat}\n"
    + "\n".join(rules)
)

# ---- Ben's slides
body = src[src.index('<div class="slides">'):src.index("<script>")]
sections = re.findall(r"<section([^>]*)>(.*?)</section>", body, re.S)
assert len(sections) == 5, len(sections)

def attr(attrs, name):
    m = re.search(name + r'="([^"]*)"', attrs)
    return m.group(1) if m else ""

def text(fragment):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()

def build(i, attrs, inner, slide_id):
    notes = re.search(r'<aside class="notes">(.*?)</aside>', inner, re.S)
    inner = re.sub(r'<aside class="notes">.*?</aside>', "", inner, flags=re.S)
    note = "\n\n".join(text(p) for p in re.findall(r"<p>(.*?)</p>", notes.group(1), re.S)) if notes else ""
    color = attr(attrs, "data-background-color") or "#fff"
    image = attr(attrs, "data-background-image")
    dark = " is-dark" if "is-dark" in attrs else ""
    label = {0: "Doors open", 1: "Welcome", 2: "Three things before we start",
             3: "Your speakers", 4: "Thank you"}[i]
    bg = f'<div class="bn-bg" style="background-image:url({image})"></div>' if image else ""
    return (
        f'<!--revstar--><section class="deck-slide" id="{slide_id}" aria-roledescription="slide" '
        f'aria-label="RevStar: {label}" data-document-role="page" data-label="{label}" '
        f'data-speaker-notes="{htmllib.escape(note, quote=True)}"><div class="deck-fit"><div class="deck-scaler">'
        f'<div style="width: 1920px; height: 1080px; position: relative; background: {color}; overflow: clip; contain: paint;" '
        f'class="slide" data-canvas-width="1920" data-canvas-height="1080">{bg}'
        f'<div class="bn{dark}">{inner.strip()}</div></div></div></div></section><!--/revstar-->\n'
    ), color

built = [build(i, a, inner, f"revstar-{'close' if i == 4 else i + 1}") for i, (a, inner) in enumerate(sections)]
intro, close = built[:-1], built[-1]

# ---- put them in
first = deck.index('<section class="deck-slide" id="1"')
end = deck.rindex("</section>") + len("</section>\n")
deck = (deck[:first] + "".join(s for s, _ in intro) + deck[first:end] + close[0] + deck[end:])
deck = deck.replace("</head>", f"<!--revstar--><style>{css}</style><!--/revstar-->\n</head>", 1)

# ---- the engine keeps one record per slide, by position
def record(color):
    return {"bg": color, "steps": [{"hidden": [], "events": [], "auto": False}],
            "embeds": [], "plays": [], "drawn": True, "revstar": True}

n_own = len(re.findall(r'<section class="deck-slide" id="\d+"', deck))
own = motion["slides"]
while len(own) < n_own:  # slides added without a record get a plain one, so positions line up
    own.append({"bg": "#04070e", "steps": [{"hidden": [], "events": [], "auto": False}],
                "embeds": [], "plays": [], "drawn": True})
motion["slides"] = [record(c) for _, c in intro] + own + [record(close[1])]
deck = motion_re.sub(lambda m: m.group(1) + json.dumps(motion, separators=(",", ":")) + m.group(3), deck, count=1)

total = len(re.findall(r'<section class="deck-slide"', deck))
assert total == n_own + 5 == len(motion["slides"]), (total, n_own, len(motion["slides"]))
DECK.write_text(deck)
print(f"added {len(intro)} slides at the start and 1 at the end: {total} slides")
