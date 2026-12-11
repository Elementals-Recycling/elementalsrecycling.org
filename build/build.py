#!/usr/bin/env python3
"""Builds the static Elementals Recycling site into ../site from page fragments."""
import pathlib, html, shutil, json, re, subprocess, sys

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs"
FRAG = pathlib.Path(__file__).resolve().parent / "pages"

# id, symbol, number label, name, colour, one-line description
THEMES = [
    ("methane", "CH₄", "Route 1", "Methane capture", "g", "Stop manure and waste from leaking a gas 80× stronger than CO₂."),
    ("hydrogen", "H₂", "Route 2", "Clean hydrogen", "b", "Split biomethane with plasma. Hydrogen out, no CO₂ from the split."),
    ("carbon", "C", "Route 3", "Carbon black", "b", "Solid carbon from biomethane: tyres, concrete, asphalt, batteries and filters."),
    ("digestate", "SD", "Route 4", "Solid digestate", "g", "The pressed solids leave as soil improver; phosphorus recovery and biochar are options."),
    ("rock", "Ca", "Route 5", "Rock weathering", "g", "Optional add-on: basalt dust that slowly turns CO₂ into bicarbonate."),
    ("nutrients", "NPK", "Route 6", "Fossil-free fertiliser", "g", "Green urea, K-struvite and liquid fertiliser replace fossil inputs."),
    ("sludge", "F", "Route 7", "Clean sludge", "b", "Keep PFAS and heavy metals off food soils, recover the nutrients."),
    ("water", "H₂O", "Route 8", "Water and Azolla", "g", "A regional drought buffer of clean water under floating solar, with a protein fern on top."),
    ("co2", "CO₂", "Route 9", "Every CO₂ molecule", "b", "Pure biogenic CO₂ to urea, storage, greenhouses or protein."),
]
EXTRA = [("plan", "The plan")]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">'


def nav(cur):
    items = [("index#routes", "How it works"), ("value", "Why split?"), ("economics", "Economics"), ("ledger", "Climate"), ("nitrogen", "Nitrogen"), ("plan", "The plan"), ("faq", "FAQ"), ("index#join", "Get involved")]
    links = []
    for href, label in items:
        on = ' aria-current="page"' if (href == cur or (label == "How it works" and cur in [t[0] for t in THEMES])) else ""
        h = "/" + ("" if href.startswith("index") else href) if "#" not in href else "/" + href.split("#",1)[0].replace("index","") + "#" + href.split("#",1)[1]
        cls = ' class="cta"' if label == "Get involved" else ""
        links.append(f'<a href="{h}"{cls}{on}>{label}</a>')
    return (f'''<header class="nav"><div class="wrap"><a class="brand" href="/"><b>ER</b>Elementals Recycling</a>'''
            f'''<button type="button" class="menubtn" aria-expanded="false" aria-controls="menu"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span><span class="lbl">Menu</span></button>'''
            f'''<nav class="menu" id="menu" aria-label="Main">{"".join(links)}</nav></div></header>'''
            '''<script>{const b=document.querySelector('.menubtn'),m=document.getElementById('menu'),l=b.querySelector('.lbl');const set=o=>{b.setAttribute('aria-expanded',o);m.classList.toggle('open',o);l.textContent=o?'Close':'Menu';document.documentElement.classList.toggle('menu-open',o)};b.addEventListener('click',()=>set(b.getAttribute('aria-expanded')!=='true'));m.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'){set(false);b.focus()}})}</script>''')


def tile(t, link=True, extra="", num=True):
    tid, sym, no, name, col, desc = t
    inner = (f'<span class="no">{no}</span>' if num else '') + f'<span class="sym">{sym}</span><span class="nm">{name}</span>'
    if link:
        inner += f'<span class="ds">{desc}</span><span class="go">Read the route →</span>'
        return f'<a class="tile {col}" href="/{tid}">{inner}</a>'
    return f'<div class="tile {col}" aria-hidden="true">{inner}</div>'


def table():
    return '<div class="table">' + "".join(tile(t) for t in THEMES) + "</div>"


GROUPS = [("1. Gas in", "Collect the waste and capture its methane.", ["methane", "sludge"]),
          ("2. The split", "Split the methane: solid carbon, hydrogen and pure CO₂.", ["hydrogen", "carbon", "co2"]),
          ("3. What's left", "Return the nutrients and water to the land.", ["digestate", "nutrients", "water"]),
          ("Option", "Chosen per site, not in the base design.", ["rock"])]


def grouped_table():
    by = {t[0]: t for t in THEMES}
    out = ""
    for title, sub, ids in GROUPS:
        out += f'<div class="rgroup"><h3>{title}</h3><p>{sub}</p><div class="table">' + "".join(tile(by[i], num=False) for i in ids) + "</div></div>"
    return out


FOOT = '''<footer class="band"><div class="wrap">
<div><b>Elementals Recycling</b>Returning waste to its elemental form. A blueprint for permanent carbon storage and nutrient recovery in Flanders.</div>
<div><b>Contact</b><a href="mailto:danny@elementalsrecycling.org">danny@elementalsrecycling.org</a></div>
<div><b>The blueprint</b><a href="/Elementals-Recycling-Blueprint.pdf" download>Download the paper (PDF, draft v1.5)</a></div>
<div><b>Status</b>All facility figures are Class 5 engineering projections awaiting pilot validation and a full life-cycle assessment.</div>
</div></footer>'''


ROOT = pathlib.Path(__file__).resolve().parent.parent
subprocess.run([sys.executable, str(ROOT / "analysis" / "numbers.py")], check=True, stdout=subprocess.DEVNULL)
NUM = json.loads((ROOT / "analysis" / "numbers.json").read_text())


def fill(text):
    """Replace {{key}} with the figure from analysis/numbers.json; unknown keys stop the build."""
    def sub(mo):
        k = mo.group(1)
        if k not in NUM:
            raise KeyError(f"unknown number {{{{{k}}}}}")
        return NUM[k]
    return re.sub(r"\{\{([A-Za-z0-9_]+)\}\}", sub, text)


def page(pid, title, body, desc):
    body = fill(body)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><script>document.documentElement.classList.add('js')</script><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{html.escape(desc)}">
{FONTS}<link rel="stylesheet" href="/site.css"></head>
<body>{nav(pid)}<main>{body}</main>{FOOT}</body></html>
'''


def theme_page(i, t):
    tid, sym, no, name, col, desc = t
    frag = (FRAG / f"{tid}.html").read_text()
    head_title, _, rest = frag.partition("\n")
    prev_t = THEMES[i - 1] if i > 0 else None
    next_t = THEMES[i + 1] if i + 1 < len(THEMES) else None
    nxt = '<section class="band tint"><div class="wrap next">'
    nxt += f'<a href="/{prev_t[0]}">← {prev_t[3]}</a>' if prev_t else '<a href="/#routes">← All routes</a>'
    nxt += f'<a href="/{next_t[0]}">{next_t[3]} →</a>' if next_t else '<a href="/plan">The plan →</a>'
    nxt += "</div></section>"
    headband = f'''<section class="band pagehead"><div class="wrap">{tile(t, link=False)}<div><h1>{head_title}</h1><p>{desc}</p></div></div></section>'''
    return page(tid, f"{name} | Elementals", headband + rest + nxt, desc)


def main():
    OUT.mkdir(exist_ok=True)
    shutil.copy(FRAG.parent / "site.css", OUT / "site.css")
    pdf = FRAG.parent.parent / "paper" / "Elementals_Recycling_Blueprint.pdf"   # run paper/build_paper.py first
    if pdf.exists():
        shutil.copy(pdf, OUT / "Elementals-Recycling-Blueprint.pdf")
    (OUT / ".nojekyll").write_text("")
    idx = (FRAG / "index.html").read_text().replace("{{TABLE}}", grouped_table())
    (OUT / "index.html").write_text(page("index", "Elementals Recycling", idx, "Elementals Recycling turns Flanders' organic waste into solid carbon, clean hydrogen and fossil-free fertiliser."))
    value = (FRAG / "value.html").read_text()
    (OUT / "value.html").write_text(page("value", "Why split? | Elementals", value, "Why splitting biogas into hydrogen and solid carbon earns more than burning it, with a calculator at current prices."))
    ledger = (FRAG / "ledger.html").read_text()
    (OUT / "ledger.html").write_text(page("ledger", "Carbon ledger | Elementals", ledger, "The Elementals Recycling carbon ledger: permanent removal, avoided emissions and the plant's own emissions, kept apart, per facility and for Flanders."))
    plan = (FRAG / "plan.html").read_text()
    (OUT / "plan.html").write_text(page("plan", "The plan | Elementals", plan, "Costs, revenue, rollout and the pilot that proves the Elementals Recycling Facility."))
    for pid, title, desc in (("economics", "Economics | Elementals", "Running costs, profit, pay-back, carbon credits, feedstock price, facility size and the hub-and-spoke option for an Elementals Recycling facility in Flanders."),
                             ("nitrogen", "Nitrogen | Elementals", "What an Elementals Recycling facility does with manure nitrogen in Flanders: liquid concentrate, ammonium sulphate, the urea idea, ammonia emissions, and why struvite comes from the sludge line."),
                             ("faq", "Questions and criticism | Elementals", "Honest answers to the hardest questions about Elementals Recycling: biogas, methane leaks, plasma hydrogen, carbon credits, nitrogen and biochar.")):
        (OUT / f"{pid}.html").write_text(page(pid, title, (FRAG / f"{pid}.html").read_text(), desc))
    for i, t in enumerate(THEMES):
        (OUT / f"{t[0]}.html").write_text(theme_page(i, t))
    # old address of route 4: forward to the solid digestate page
    (OUT / "biochar.html").write_text('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Solid digestate | Elementals</title>'
                                      '<link rel="canonical" href="https://elementalsrecycling.org/digestate"><meta http-equiv="refresh" content="0; url=/digestate">'
                                      '</head><body><p>This page has moved to <a href="/digestate">Solid digestate</a>.</p></body></html>\n')
    urls = sorted(p.stem for p in OUT.glob("*.html") if p.stem not in ("biochar", "404"))
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>https://elementalsrecycling.org/{'' if u == 'index' else u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://elementalsrecycling.org/sitemap.xml\n")
    print("built", len(THEMES) + 7, "pages + 1 redirect")


main()
