"""Renders a day's LinkedIn carousel (PDF), its post text (Markdown) and the
"How to install Zen" image, README and the repository index for one puzzle,
from the puzzle folder's source/story.json and source/pebblescript.json.

    python3 tools/render.py all 2026/day-01-dusty-shed
    python3 tools/render.py index .

Each puzzle folder holds its own deliverables:
    README.md, <slug>.xlsx, <slug>.psosf, linkedin-post.md,
    <slug>-carousel.pdf, how-to-install-zen.png, and source/.

Needs Playwright with Chromium (or Google Chrome) and the Inter font.
"""
import html
import json
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

REPO_URL = os.environ.get("PUZZLES_REPO_URL", "https://github.com/GeorgetownSoftwareHouse/pebblestream-fun")
ZEN_URL = "https://appsource.microsoft.com/product/office/WA200006982"

NAVY, CREAM, ORANGE, INK, MUTED, RULE = "#0F2A45", "#F5F4EF", "#E8742A", "#1B2733", "#5B6B7A", "#D9D6CC"

BASE_CSS = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: Inter, 'Inter Display', sans-serif; color: {INK}; }}
.slide {{ width: 1280px; height: 720px; padding: 72px 88px; background: {CREAM};
          position: relative; overflow: hidden; page-break-after: always; display: flex; flex-direction: column; }}
.slide.dark {{ background: {NAVY}; color: {CREAM}; }}
.kicker {{ font-size: 22px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; color: {ORANGE}; }}
h1 {{ font-size: 68px; line-height: 1.05; font-weight: 700; letter-spacing: -.02em; margin-top: 20px; }}
h2 {{ font-size: 46px; line-height: 1.1; font-weight: 700; letter-spacing: -.015em; margin-top: 14px; }}
p.lead {{ font-size: 30px; line-height: 1.35; margin-top: 28px; max-width: 1000px; }}
.muted {{ color: {MUTED}; }}
.dark .muted {{ color: #AFC0D0; }}
.foot {{ position: absolute; left: 88px; right: 88px; bottom: 44px; display: flex; justify-content: space-between;
         font-size: 18px; color: {MUTED}; z-index: 2; }}
.dark .foot {{ color: #DCE6F0; }}
.pebble {{ display: inline-block; width: 14px; height: 14px; border-radius: 50% 45% 55% 50%; background: {ORANGE}; margin-right: 10px; vertical-align: middle; }}
ul.items {{ list-style: none; margin-top: 30px; }}
ul.items li {{ font-size: 28px; line-height: 1.35; padding: 14px 0 14px 34px; border-top: 1px solid {RULE}; position: relative; }}
ul.items li:before {{ content: ""; position: absolute; left: 0; top: 27px; width: 14px; height: 14px; border-radius: 50%; background: {ORANGE}; }}
pre {{ font-family: 'DejaVu Sans Mono', monospace; font-size: 21px; line-height: 1.45; background: {NAVY}; color: {CREAM};
       padding: 28px 34px; border-radius: 14px; margin-top: 26px; white-space: pre-wrap; }}
pre .k {{ color: #FFB27A; }} pre .s {{ color: #9FD3FF; }}
.flow {{ margin-top: 34px; flex: 1; }}
.dlist {{ margin-top: 26px; }}
.dl {{ border-top: 1px solid {RULE}; padding: 16px 0; }}
.dl code {{ display: block; font-family: 'DejaVu Sans Mono', monospace; font-size: 25px; color: {NAVY}; font-weight: 700; }}
.dl span {{ display: block; font-size: 23px; color: {MUTED}; margin-top: 6px; }}
.cta-steps {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 22px; margin-top: 40px; }}
.cta-steps div {{ background: #16385A; border-radius: 14px; padding: 26px 24px; font-size: 24px; line-height: 1.3; }}
.cta-steps b {{ display: block; color: {ORANGE}; font-size: 40px; margin-bottom: 10px; }}
.big-pebble {{ position: absolute; right: -60px; bottom: -90px; width: 460px; height: 400px;
               border-radius: 52% 48% 46% 54% / 58% 52% 48% 42%; background: {ORANGE}; opacity: .95; }}
.big-pebble.two {{ right: 330px; bottom: -150px; width: 260px; height: 230px; background: #2B6CB0; opacity: .9; }}
.url {{ font-size: 26px; font-weight: 600; color: {ORANGE}; margin-top: 34px; }}
"""


def esc(s):
    return html.escape(str(s))


def json_highlight(items):
    """Pretty-print JSON Notation directives with light syntax colouring."""
    lines = []
    for d in items:
        text = json.dumps(d, ensure_ascii=False)
        text = esc(text)
        text = text.replace("&quot;directive&quot;", '<span class="k">&quot;directive&quot;</span>')
        lines.append(text)
    return "[\n  " + ",\n  ".join(lines) + "\n]"


def _names(xs):
    xs = [f"“{x}”" if isinstance(x, str) else str(x.get("ref", x)) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def describe(item, notes=None):
    """A plain-English reading of one JSON Notation directive.
    story.json may override any reading in "directive_notes", keyed by the
    directive's text line; a directive with no template must have one."""
    d = item["directive"]
    one = lambda k: item.get(k)
    if d == "from":
        return f"Takes every row of {_names(item['sheets'])} as this worksheet's starting rows."
    if d == "group":
        return f"Collapses the rows into one row for each distinct {_names(item['columns'])}."
    if d in ("sum", "min", "max", "average", "mult"):
        verb = {"sum": "Adds up", "min": "Takes the smallest", "max": "Takes the largest",
                "average": "Averages", "mult": "Multiplies"}[d]
        into = f" into “{one('new-column')}”" if one("new-column") else ""
        return f"{verb} “{one('column')}” within each group{into}."
    if d == "sort":
        parts = []
        for i, c in enumerate(item["columns"]):
            order = "largest first" if c.get("order") == "desc" else "smallest first"
            parts.append(f"{'then by ' if i else 'by '}“{c['column']}”, {order}")
        return "Orders the rows " + ", ".join(parts) + "."
    if d in ("filter", "prune"):
        conds = []
        for c in item["conditions"]:
            pr = c.get("predicate")
            if pr is None:
                conds.append(f"“{c['column']}” is TRUE")
            elif isinstance(pr, dict) and "operator" in pr:
                op = {"=": "equals", "<>": "differs from", "<": "is less than", "<=": "is at most",
                      ">": "is greater than", ">=": "is at least"}[pr["operator"]]
                other = pr["column"]["ref"] if isinstance(pr["column"], dict) else f"“{pr['column']}”"
                conds.append(f"“{c['column']}” {op} {other}")
            elif isinstance(pr, dict):
                conds.append(f"“{c['column']}” matches {pr['ref']}")
            else:
                ops = [(">=", "is at least"), ("<=", "is at most"), ("<>", "isn't"),
                       (">", "is greater than"), ("<", "is less than"), ("=", "is")]
                op = next(((o, w) for o, w in ops if str(pr).startswith(o)), None)
                if op:
                    v = str(pr)[len(op[0]):]
                    shown = v if v.replace(".", "", 1).lstrip("-").isdigit() else f"“{v}”"
                    conds.append(f"“{c['column']}” {op[1]} {shown}")
                else:
                    conds.append(f"“{c['column']}” is “{pr}”")
        when = "after the other directives, " if d == "prune" else ""
        return f"Keeps only the rows {when}where " + " and ".join(conds) + "."
    if d in ("join", "outer-join"):
        on = item.get("on")
        match = (" and ".join(f"“{p['column']}” equals its “{p['source-column']}”" for p in on)
                 if on else "every column the two worksheets share")
        keep = " Rows with no match are kept too." if d == "outer-join" else " Rows with no match are dropped."
        return f"Pairs each row with every row of “{item['sheet']}” where {match}.{keep}"
    if d == "cartesian-product":
        return f"Pairs every row with every row of {_names(item['sheets'])}."
    if d == "header-map":
        return "Renames " + ", ".join(f"“{m['column']}” to “{m['new-column']}”" for m in item["mappings"]) + "."
    if d == "not-blank":
        return "Every row must have a value here, or the run stops."
    if d == "unique":
        return "No two rows may share a value here, or the run stops."
    if d == "allowed-values":
        vals = item["values"]
        words = {">=": "at least", "<=": "at most", ">": "greater than", "<": "less than", "<>": "other than"}
        if all(isinstance(v, str) and v[:2] in words or (isinstance(v, str) and v[:1] in words) for v in vals):
            def say(v):
                op = v[:2] if v[:2] in words else v[:1]
                return f"{words[op]} {v[len(op):]}"
            return f"Every value must be {' and '.join(say(v) for v in vals)}, or the run stops."
        return f"Only {_names(vals)} {'is' if len(vals) == 1 else 'are'} accepted, or the run stops."
    if d == "fail":
        return "If this column is TRUE on any row, the run stops with an error."
    if d == "warn":
        return "If this column is TRUE on any row, the run finishes but raises a warning."
    if d == "generate-rows":
        n = item["count"]
        if isinstance(n, dict):
            return f"Makes as many rows as the number in {n['ref']}, each filled from the row template."
        return f"Makes {n} rows, each filled from the row template."
    if d == "match-rows":
        return f"Makes one row for every row of “{item['sheet']}”, each filled from the row template."
    if d == "stop":
        return "Keeps adding rows until this column turns TRUE."
    if d == "do-not-compile":
        return "Pebble Stream ignores this worksheet; it is for people to read."
    raise KeyError(f"No English reading for directive '{d}': add it to story.json directive_notes")


def annotation_lines(day_dir, sheet, column):
    """The column's annotation exactly as stored in the model (the official converter's text)."""
    import csv
    with open(day_dir / "source" / "model" / f"{sheet}.csv", newline="", encoding="utf-8") as f:
        rows = csv.reader(f)
        annotations, _types, _fmt, headers = next(rows), next(rows), next(rows), next(rows)
    text = annotations[headers.index(column)]
    return text.split("\n") if text else []


def directives_with_english(day_dir, story, notation, sheet, column):
    """[(text line, English)] for the directives on one column, comments left out."""
    items = notation[sheet][column]
    lines = annotation_lines(day_dir, sheet, column)
    if len(lines) != len(items):
        raise ValueError(f"{sheet} / {column}: annotation text and JSON Notation differ; rebuild the model")
    notes = story.get("directive_notes", {})
    out = []
    for item, line in zip(items, lines):
        if "directive" in item:
            out.append((line, notes.get(line) or describe(item)))
    return out


def flow_svg(worksheets, edges):
    """Dependency map, left to right by depth. More than five depths wrap onto
    further bands, so long chains stay readable."""
    names = [w["name"] for w in worksheets]
    depth = {n: 0 for n in names}
    for _ in names:
        for a, b in edges:
            depth[b] = max(depth[b], depth[a] + 1)
    per_band = 5 if max(depth.values()) < 10 else 6
    ndepth = max(depth.values()) + 1
    bands = (ndepth + per_band - 1) // per_band
    cols_in_band = min(ndepth, per_band)
    W, H, bw, bh = 1100, 420, (175 if per_band == 5 else 160), 56
    fs = 19 if per_band == 5 else 17
    gap = (W - cols_in_band * bw) / max(cols_in_band - 1, 1)
    slots = {}
    for n in names:
        slots.setdefault(depth[n], []).append(n)
    # Each band is as tall as its busiest column needs, so stacked boxes never
    # overlap; a map taller than the slide's 420 pixels is drawn smaller.
    step = bh + 12
    need = [0] * bands
    for d, ns in slots.items():
        need[d // per_band] = max(need[d // per_band], len(ns))
    even = H / bands
    band_hs = [k * step + bh * 0.6 if max(need) * step + bh * 0.6 > even else even for k in need]
    tops = [sum(band_hs[:i]) for i in range(bands)]
    H = sum(band_hs)
    scale = min(1, 420 / H)
    pos, band_of = {}, {}
    for d, ns in slots.items():
        band, col = divmod(d, per_band)
        bh_band = band_hs[band]
        for i, n in enumerate(ns):
            y = tops[band] + (bh_band / (len(ns) + 1)) * (i + 1) - bh / 2
            pos[n] = (col * (bw + gap), y)
            band_of[n] = band
    parts = [f'<svg viewBox="0 0 {W} {H:.0f}" width="{W * scale:.0f}" height="{H * scale:.0f}" xmlns="http://www.w3.org/2000/svg">',
             f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto">'
             f'<path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker></defs>']
    for a, b in edges:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        if band_of[a] != band_of[b]:
            # down to the next band: from the bottom of one box to the top of the other
            sx, sy, ex, ey = x1 + bw / 2, y1 + bh, x2 + bw / 2, y2
            my = (sy + ey) / 2
            parts.append(f'<path d="M{sx},{sy} C{sx},{my} {ex},{my} {ex},{ey - 2}" fill="none" stroke="{MUTED}" stroke-width="2.5" marker-end="url(#a)"/>')
            continue
        sx, sy, ex, ey = x1 + bw, y1 + bh / 2, x2, y2 + bh / 2
        if (depth[b] - depth[a] > 1) and abs(sy - ey) < 1:
            top = y1 - bh * 0.9
            parts.append(f'<path d="M{x1 + bw / 2},{y1} C{x1 + bw / 2},{top} {x2 + bw / 2},{top} {x2 + bw / 2},{y2 - 2}" fill="none" stroke="{MUTED}" stroke-width="2.5" marker-end="url(#a)"/>')
            continue
        mx = (sx + ex) / 2
        parts.append(f'<path d="M{sx},{sy} C{mx},{sy} {mx},{ey} {ex - 2},{ey}" fill="none" stroke="{MUTED}" stroke-width="2.5" marker-end="url(#a)"/>')
    first, last = names[0], names[-1]
    for n, (x, y) in pos.items():
        fill = ORANGE if n in (first, last) else "#FFFFFF"
        txt = "#FFFFFF" if n in (first, last) else INK
        parts.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="12" fill="{fill}" stroke="{NAVY if fill == "#FFFFFF" else fill}" stroke-width="2"/>')
        parts.append(f'<text x="{x + bw / 2}" y="{y + bh / 2 + 7}" text-anchor="middle" font-family="Inter" font-size="{fs}" font-weight="600" fill="{txt}">{esc(n)}</text>')
    parts.append("</svg>")
    return "".join(parts)

def carousel_html(day_dir, story, notation):
    y, d = story["year"], story["day"]
    tag = f"{y} · Day {d}"
    highlights = story.get("highlights") or [story["highlight"]]
    total = 6 + len(highlights)
    foot = lambda i, dark=False: (f'<div class="foot"><span><span class="pebble"></span>Pebble Stream · solved by Claude</span>'
                                 f'<span>{i} / {total}</span></div>')

    def gloss_for(hl):
        pairs = directives_with_english(day_dir, story, notation, hl["worksheet"], hl["column"])
        pairs = pairs + [(x["code"], x["english"]) for x in hl.get("extras", [])]
        return "".join(f'<div class="dl"><code>{esc(t)}</code><span>{esc(e)}</span></div>' for t, e in pairs)
    ws_count = story.get("worksheet_count", len(story["worksheets"]))
    slides = []
    slides.append(f"""<section class="slide dark">
      <div class="kicker">Advent of Code {tag}</div>
      <h1>{esc(story['title'])},<br>solved in a spreadsheet.</h1>
      <p class="lead muted">Claude wrote every directive in PebbleScript JSON Notation and built the PSOSF file. A daily test of our specifications, in public.</p>
      <div class="big-pebble two"></div><div class="big-pebble"></div>
      {foot(1)}</section>""")
    slides.append(f"""<section class="slide">
      <div class="kicker">The puzzle</div>
      <h2>{esc(story['one_liner'])}</h2>
      <p class="lead muted">{esc(story['hook'])}</p>
      {foot(2)}</section>""")
    slides.append(f"""<section class="slide">
      <div class="kicker">The plan · {ws_count} worksheets</div>
      <h2>Each worksheet does one thing.</h2>
      <div class="flow">{flow_svg(story['worksheets'], story['flow'])}</div>
      {foot(3)}</section>""")
    for k, hl in enumerate(highlights):
        kicker = hl.get("kicker", hl["worksheet"])
        slides.append(f"""<section class="slide">
      <div class="kicker">{esc(kicker)}</div>
      <h2>{esc(hl['caption'])}</h2>
      <div class="dlist">{gloss_for(hl)}</div>
      {foot(4 + k)}</section>""")
    slides.append(f"""<section class="slide">
      <div class="kicker">Checks and tests</div>
      <h2>An answer you can trust, not just an answer.</h2>
      <ul class="items">{''.join(f'<li>{esc(c)}</li>' for c in story['checks'])}</ul>
      {foot(len(slides) + 1)}</section>""")
    slides.append(f"""<section class="slide">
      <div class="kicker">What the specs taught us</div>
      <h2>{esc(story['lesson'])}</h2>
      <ul class="items">{''.join(f'<li>{esc(c)}</li>' for c in story['spec_findings'])}</ul>
      {foot(len(slides) + 1)}</section>""")
    slides.append(f"""<section class="slide dark">
      <div class="kicker">Run it yourself</div>
      <h2>Bring your own puzzle input.</h2>
      <div class="cta-steps">
        <div><b>1</b>Download the .xlsx from GitHub</div>
        <div><b>2</b>Open it in Excel, desktop or web</div>
        <div><b>3</b>Add the free Pebble Stream Zen add-in</div>
        <div><b>4</b>Paste your input, then Execute</div>
      </div>
      <div class="url">{esc(REPO_URL.replace('https://', ''))}</div>
      {foot(len(slides) + 1)}</section>""")
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{BASE_CSS}@page {{ size: 1280px 720px; margin: 0; }}</style></head><body>{''.join(slides)}</body></html>"


def post_text(story):
    """A starting draft, written for reach on LinkedIn: a first line for a finance and
    Excel audience, no links in the post (they cut reach), and a reason to save.
    A hand-written source/linkedin-post.md replaces it."""
    y, d = story["year"], story["day"]
    return f"""A spreadsheet just solved another programming puzzle. No VBA, no macros, no lookup formulas.

Day {d} of Advent of Code {y}, {story['title']}: {story['one_liner']}

{story['hook']} It takes {story.get('worksheet_count', len(story['worksheets']))} worksheets, each doing one thing. The carousel walks through them, with every directive in plain English.

The twist: Claude, Anthropic's AI, writes every solution, as a public test of our PebbleScript and PSOSF specifications. What the specs taught us today: {story['lesson']}
{chr(10) + story['verified'] + chr(10) if story.get('verified') else ''}
Save this for the next time someone tells you Excel can't do real logic.

The spreadsheet, how to install Zen, and the earlier puzzles are in the first comment.

#Excel #FinancialModeling #AdventOfCode #PebbleStream #fun #programming
"""


def comment_text(day_dir, story):
    """The first comment: an invitation, how to run the puzzle, and links to the
    earlier puzzles' posts (from each story.json's linkedin_url)."""
    root = Path(day_dir).resolve().parent.parent
    folder = f"{REPO_URL}/tree/main/{rel_dir(story)}"
    earlier = []
    for p in sorted(root.glob("*/day-*/source/story.json")):
        s = json.loads(p.read_text())
        if (s["year"], s["day"]) < (story["year"], story["day"]):
            url = s.get("linkedin_url") or f"{REPO_URL}/tree/main/{rel_dir(s)}"
            earlier.append(f"Day {s['day']}, {s['title']}: {url}")
    earlier_text = ("\n\nEarlier puzzles:\n" + "\n".join(earlier)) if earlier else ""
    first_sheet = story["worksheets"][0]["name"]
    return f"""Want to try it yourself? Solve the puzzles your own way in Zen: build your own spreadsheet with PebbleScript, then compare it with ours. Fewer worksheets, different directives or clever checks are all fair game, so share what you come up with in the comments.

How to install Zen and run this puzzle (image above):

1. Download {story['slug']}.xlsx: {folder}
2. Open it in Excel, desktop or web.
3. Add the free Zen add-in: Home → Add-ins → search "Pebble Stream Zen" → Add. Or get it on Microsoft AppSource: {ZEN_URL}
4. Sign up in Zen with your email.
5. On the {first_sheet} worksheet, keep the header "{input_header(day_dir, story)}" in A1 and paste your puzzle input starting at A2, one line per cell. Then click Validate and Execute.{earlier_text}

New to PebbleScript? https://docs.pebblestream.com
Why we're doing this: {REPO_URL}/blob/main/about-advent-of-code.md
"""


def render_comment(day_dir):
    day_dir, story, _ = load(day_dir)
    (day_dir / "linkedin-comment.md").write_text(comment_text(day_dir, story))
    print(f"Wrote {day_dir}/linkedin-comment.md")


def render_carousel(day_dir):
    day_dir, story, notation = load(day_dir)
    page = carousel_html(day_dir, story, notation)
    (day_dir / "carousel.html").write_text(page)
    with sync_playwright() as p:
        b = launch(p)
        pg = b.new_page(viewport={"width": 1280, "height": 720})
        pg.set_content(page, wait_until="load")
        pg.pdf(path=str(day_dir / carousel_name(story)), width="1280px", height="720px", print_background=True)
        b.close()
    (day_dir / "carousel.html").unlink()
    own = day_dir / "source" / "linkedin-post.md"
    (day_dir / "linkedin-post.md").write_text(own.read_text() if own.exists() else post_text(story))
    print(f"Wrote {day_dir}/{carousel_name(story)} and {day_dir}/linkedin-post.md")


PS_ORANGE, PS_LIGHT_BLUE, PS_DARK_BLUE = "#FF9E00", "#007EFF", "#051C9B"
LOGO_DIR = Path(__file__).resolve().parent.parent / "assets" / "brand"


def logo_tag(name, height):
    """An <img> for assets/brand/<name>.svg or .png, or nothing if the file isn't there."""
    import base64
    for ext, mime in (("svg", "image/svg+xml"), ("png", "image/png")):
        f = LOGO_DIR / f"{name}.{ext}"
        if f.exists():
            data = base64.b64encode(f.read_bytes()).decode()
            return f'<img src="data:{mime};base64,{data}" style="height:{height}px">'
    return ""


def input_header(day_dir, story):
    """The input worksheet's first header, read from the model, for the paste instructions."""
    import csv
    with open(Path(day_dir) / "source" / "model" / f"{story['worksheets'][0]['name']}.csv", newline="", encoding="utf-8") as f:
        rows = csv.reader(f)
        for _ in range(3): next(rows)
        return next(rows)[0]


def install_html(story, day_dir):
    steps = [
        ("Download", f"Get {story['slug']}.xlsx from this puzzle's folder in the pebblestream-fun repository on GitHub."),
        ("Open in Excel", "Desktop or Excel on the web. If Excel shows Protected View, click Enable Editing."),
        ("Add Zen", "Home → Add-ins → search “Pebble Stream Zen” → Add. Or install it from Microsoft AppSource."),
        ("Sign up free", "Open Zen and sign up with your email. Enter the code we email you."),
        ("Run it", f"Paste your puzzle input into {story['worksheets'][0]['name']} at A2, below the “{input_header(day_dir, story)}” header. In Zen, click Validate, then Execute."),
    ]
    rows = "".join(f'<div class="st"><div class="n">{i}</div><div><h3>{esc(t)}</h3><p>{esc(x)}</p></div></div>'
                   for i, (t, x) in enumerate(steps, 1))
    brand = logo_tag("pebble-stream-logo", 64)
    zen = logo_tag("zen-logo", 96)
    css = BASE_CSS + f"""
    body {{ font-family: Gibson, Inter, sans-serif; }}
    .card {{ width: 1080px; height: 1350px; padding: 72px 84px; background: #FFFFFF; display: flex; flex-direction: column;
             position: relative; border-top: 18px solid {PS_ORANGE}; }}
    .top {{ display: flex; justify-content: space-between; align-items: center; min-height: 64px; }}
    .kicker {{ color: {PS_LIGHT_BLUE}; }}
    h1 {{ color: {PS_DARK_BLUE}; }}
    .st {{ display: flex; gap: 30px; align-items: flex-start; padding: 18px 0; border-top: 1px solid #E3E7F2; }}
    .n {{ flex: none; width: 76px; height: 76px; border-radius: 50% 46% 54% 48% / 52% 56% 44% 48%; background: {PS_ORANGE};
          color: {PS_DARK_BLUE}; font-size: 38px; font-weight: 700; display: flex; align-items: center; justify-content: center; }}
    h3 {{ font-size: 36px; font-weight: 700; color: {PS_DARK_BLUE}; }}
    .st p {{ font-size: 26px; line-height: 1.35; margin-top: 8px; color: #1B2440; }}
    .bottom {{ margin-top: auto; background: {PS_DARK_BLUE}; color: #FFFFFF; border-radius: 16px; padding: 28px 32px;
               font-size: 25px; line-height: 1.4; }}
    .bottom b {{ color: {PS_ORANGE}; }}
    .bottom span {{ color: #9CC8FF; }}"""
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>
    <div class="card">
      <div class="top"><div>{brand}</div><div>{zen}</div></div>
      <div class="kicker" style="margin-top:22px">{esc(story['year'])} · Day {esc(story['day'])} · {esc(story['title'])}</div>
      <h1 style="font-size:58px">How to install Zen<br>and run this puzzle</h1>
      <div style="margin-top:24px">{rows}</div>
      <div class="bottom"><b>Zen Only is free.</b> The spreadsheet runs in your browser.<br>
      <span>Get Zen on Microsoft AppSource: “Pebble Stream Zen for Excel”</span><br>
      Learn PebbleScript at <b>docs.pebblestream.com</b></div>
    </div></body></html>"""


def render_install(day_dir):
    day_dir, story, _ = load(day_dir)
    out = str(day_dir / "how-to-install-zen.png")
    with sync_playwright() as p:
        b = launch(p)
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.set_content(install_html(story, day_dir), wait_until="load")
        pg.screenshot(path=out, clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
        b.close()
    print(f"Wrote {out}")


def launch(p):
    try:
        return p.chromium.launch()
    except Exception:
        return p.chromium.launch(executable_path="/usr/bin/google-chrome")


def file_base(story):
    return story["slug"]


def carousel_name(story):
    return f"{story['slug']}-carousel.pdf"


def puzzle_dir_name(story):
    return f"day-{story['day']:02d}-{story['slug']}"


def rel_dir(story):
    return f"{story['year']}/{puzzle_dir_name(story)}"


def load(day_dir):
    day_dir = Path(day_dir)
    story = json.loads((day_dir / "source" / "story.json").read_text())
    notation = json.loads((day_dir / "source" / "pebblescript.json").read_text())
    return day_dir, story, notation


def raw(path):
    return f"{REPO_URL}/raw/main/{path}"


def render_day_readme(day_dir):
    day_dir, story, notation = load(day_dir)
    y, d, base = story["year"], story["day"], file_base(story)
    rel = rel_dir(story)
    rows = "\n".join(f"| {w['name']} | {w['role']} |" for w in story["worksheets"])
    blocks = []
    for ws in [w["name"] for w in story["worksheets"]]:
        for col in notation.get(ws, {}):
            pairs = directives_with_english(day_dir, story, notation, ws, col)
            if pairs:
                table = "\n".join(f"| `{t.replace('|', chr(92) + '|')}` | {e} |" for t, e in pairs)
                blocks.append(f"**{ws}**, column `{col}`\n\n| Directive | What it does |\n| --- | --- |\n{table}")
    text = f"""# {y} · Day {d}: {story['title']}

**[Download the spreadsheet]({raw(rel + '/' + base + '.xlsx')})** · [PSOSF file]({raw(rel + '/' + base + '.psosf')}) · [LinkedIn carousel]({carousel_name(story)}) · [LinkedIn post](linkedin-post.md) · [The puzzle]({story['puzzle_url']})

![How to install Zen and run this puzzle](how-to-install-zen.png)

{story['one_liner']} {story['hook']}

Claude, Anthropic's AI, wrote this solution: the PebbleScript directives in JSON Notation (`source/pebblescript.json`), the worksheets (`source/model/`), and the tests. The spreadsheet holds made-up sample data, never a real puzzle input or answer.

## Run it

1. [Download the spreadsheet]({raw(rel + '/' + base + '.xlsx')}) and open it in Excel, desktop or web.
2. Add the free [Pebble Stream Zen add-in]({ZEN_URL}) and sign up with your email.
3. Paste your own puzzle input into **{story['worksheets'][0]['name']}**, replacing the sample data.
4. In Zen, click **Validate**, then **Execute**. The answers appear in **{story['worksheets'][-1]['name']}**.

## How it works

| Worksheet | What it does |
| --- | --- |
{rows}

**Checks and tests**

{chr(10).join('- ' + c for c in story['checks'])}

**What the specs taught us:** {story['lesson']}

{chr(10).join('- ' + c for c in story['spec_findings'])}

## The directives

Each directive is written in the header comment of its column, exactly as below.

{(chr(10) * 2).join(blocks)}

Learn more about PebbleScript at [docs.pebblestream.com](https://docs.pebblestream.com). Claude wrote these directives in PebbleScript JSON Notation (`source/pebblescript.json`), and `tools/build.clj` turned them into this text with the official converter in the [PSOSF libraries](https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf).
"""
    (day_dir / "README.md").write_text(text)
    print(f"Wrote {day_dir}/README.md")


def render_index(root):
    root = Path(root)
    stories = sorted((json.loads(p.read_text()) for p in root.glob("*/day-*/source/story.json")),
                     key=lambda s: (s["year"], s["day"]))
    rows = []
    for s in stories:
        rel = rel_dir(s)
        rows.append(f"| {s['year']} · Day {s['day']} | [{s['title']}]({rel}) | "
                    f"[Spreadsheet]({raw(rel + '/' + file_base(s) + '.xlsx')}) | [Carousel]({rel}/{carousel_name(s)}) | [Puzzle]({s['puzzle_url']}) |")
    text = f"""# Pebble Stream Puzzles

Puzzles solved in Excel spreadsheets with [Pebble Stream](https://www.pebblestream.com): no VBA, no lookup formulas, just worksheets and PebbleScript directives. Download any solution and run it in Excel with the free Zen add-in.

**The twist:** Claude, Anthropic's AI, writes every solution. Each one is a public test of two open specifications: PebbleScript JSON Notation, the structured form of our directives that AI agents read and write, and PSOSF, the Pebble Stream Open Spreadsheet Format.

New to Advent of Code, or wondering why we're doing this? Read [Advent of Code, Solved in a Spreadsheet](about-advent-of-code.md).

| Puzzle | Title | Download | LinkedIn | Original |
| --- | --- | --- | --- | --- |
{chr(10).join(reversed(rows))}

## Run a solution in four steps

Each puzzle folder has its own how-to image, with these steps.

1. Download a puzzle's spreadsheet from the table above and open it in Excel, desktop or web.
2. Add the free [Pebble Stream Zen add-in]({ZEN_URL}): **Home → Add-ins**, search for "Pebble Stream Zen", then **Add**.
3. Sign up in Zen with your email.
4. Paste your own puzzle input into the spreadsheet's first worksheet, then click **Validate** and **Execute** in Zen.

## What's in each puzzle folder

Every puzzle has its own folder, named for the puzzle: `YEAR/day-NN-puzzle-name/`.

- `puzzle-name.xlsx`: the solution spreadsheet to open in Excel.
- `puzzle-name.psosf`: the same spreadsheet as a PSOSF archive, plain text in a ZIP.
- `puzzle-name-carousel.pdf`, `linkedin-post.md` and `linkedin-comment.md`: the puzzle's LinkedIn carousel, post and first comment.
- `how-to-install-zen.png`: how to install Zen and run this puzzle.
- `source/`: how it was made. `model/` is the archive unpacked, readable on GitHub; `pebblescript.json` holds the directives in PebbleScript JSON Notation, as Claude wrote them; `story.json` feeds the carousel and post.

New to PebbleScript? Start at [docs.pebblestream.com](https://docs.pebblestream.com).

Every model is checked with the official PSOSF libraries on each push.

## House rules

Puzzle text and puzzle inputs belong to their authors, so this repository never contains them, and never contains anyone's answers. Each spreadsheet holds made-up sample data: bring your own input. Solutions are posted a day after each puzzle unlocks. [Advent of Code](https://adventofcode.com) is a registered trademark of its creator, Eric Wastl; this project is not affiliated with it.

Licensed under the [MIT License](LICENSE).
"""
    (root / "README.md").write_text(text)
    print(f"Wrote {root}/README.md")


if __name__ == "__main__":
    cmd, arg = sys.argv[1], sys.argv[2]
    def render_all(day_dir):
        render_carousel(day_dir)
        render_install(day_dir)
        render_comment(day_dir)
        render_day_readme(day_dir)
    {"all": render_all, "comment": render_comment, "carousel": render_carousel, "install": render_install,
     "readme": render_day_readme, "index": render_index}[cmd](arg)
