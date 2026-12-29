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
    ("digestate", "SD", "Route 4", "Solid digestate", "g", "The phosphorus-rich solids are exported or composted as soil improver; biochar is an option."),
    ("rock", "Ca", "Route 5", "Rock weathering", "g", "Optional add-on: basalt dust that slowly turns CO₂ into bicarbonate."),
    ("nutrients", "NPK", "Route 6", "Fossil-free fertiliser", "g", "Green urea and liquid fertiliser replace fossil inputs; struvite where a site has the sludge line."),
    ("sludge", "F", "Route 7", "Clean sludge", "b", "Optional module: keep PFAS and heavy metals off food soils, recover the nutrients."),
    ("water", "H₂O", "Route 8", "Water and Azolla", "g", "Clean water from the digestate for the site and its neighbours, with a protein fern on top."),
    ("co2", "CO₂", "Route 9", "Every CO₂ molecule", "b", "Pure biogenic CO₂ to urea, storage, greenhouses or protein."),
]
EXTRA = [("plan", "The plan")]

# id, name, one-line status. The first is the default region.
REGIONS = [("flanders", "Flanders", "Full blueprint: new ERFs on dry farm waste"),
           ("denmark", "Denmark", "First model: a split module at an existing biogas plant"),
           ("california", "California", "First model: a split module at a dairy biogas hub")]
# pages whose numbers are still Flanders-only (they get a note under the header)
FLANDERS_PAGES = {"risks", "value", "faq"}   # general pages whose worked examples are Flemish
# route pages: a short "in your region" box under the page head. None = not researched yet for that region.
FL_ROUTE = "The numbers on this page are for a standard Flemish ERF of {{feed}} t of dry farm waste a year."
ROUTE_NOTES = {
    "methane": dict(denmark="Denmark already digests about a third of its slurry and manure, in about 60 plants on the gas grid, so an ERF there adds no digesters. Danish plants lose 2.8% of their methane on average (Danish Energy Agency, 80 plants)."),
    "hydrogen": dict(denmark="In Denmark the hydrogen goes to green urea until the pipeline to Germany opens (end of 2031 at the earliest): about {{dk_h2}} t of hydrogen a year per module."),
    "carbon": dict(denmark="A Danish module makes about {{dk_cb}} t of carbon black a year. Danish and nearby buyers are not researched yet."),
    "digestate": dict(denmark="Unchanged in Denmark: the split module takes only the cleaned gas, and the digestate goes back to the farmers' fields as it does today."),
    "rock": dict(denmark=None),
    "nutrients": dict(denmark="A Danish module makes about {{dk_urea}} t of green urea a year. The manure nutrients stay in the digestate and go back to the farmers, as today."),
    "sludge": dict(denmark=None),
    "water": dict(denmark="Unchanged in Denmark: the water stays in the digestate, which the existing plant returns to the fields."),
    "co2": dict(denmark="In Denmark the urea takes about {{dk_urea_co2}} t a year of the plant's own CO₂. Danish plants can ship CO₂ to Greensand storage since September 2026; plants that do should keep doing that."),
}
CA_NOTES = {
    "methane": "California pipes raw biogas from groups of dairy digesters to one upgrading hub; dairy and livestock make more than half of the state's methane. An ERF there adds no digesters.",
    "hydrogen": "In California the hydrogen goes to green urea for Central Valley farms. Whether plasma hydrogen from dairy gas can keep the state's avoided-methane fuel credit is the open question.",
    "carbon": "A California module makes about {{ca_cb}} t of carbon black a year. Buyers not researched yet.",
    "digestate": "Unchanged in California: the digestate stays on the dairies.",
    "nutrients": "A California module makes about {{ca_urea}} t of green urea a year; the manure nutrients stay on the dairies.",
    "water": "Unchanged in California: the water stays with the dairies' digestate.",
    "co2": "In California the urea takes about {{ca_urea_co2}} t a year of the hub's CO₂. The state's first CO₂ store opened at Elk Hills, Kern County, in May 2026.",
}
def route_box(tid):
    n = ROUTE_NOTES.get(tid, {})
    dk = f'<div data-region="denmark" hidden><p>{n["denmark"]} <a href="/denmark">Denmark</a></p></div>' if n.get("denmark") else ""
    if tid in CA_NOTES:
        dk += f'<div data-region="california" hidden><p>{CA_NOTES[tid]} <a href="/california">California</a></p></div>'
    return ('<section class="band regionbox"><div class="wrap"><div class="regional"><div data-region="flanders"><p>'
            + FL_ROUTE + ' <a href="/flanders">Flanders</a></p></div>' + dk + '</div></div></section>')

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">'


def nav(cur):
    """Header: logo, three quick links (desktop), and a Menu button that opens a grouped side panel."""
    def href(h):
        if h.startswith("index#"):
            return "/#" + h.split("#", 1)[1]
        return "/" + h
    def link(h, label):
        on = ' aria-current="page"' if ("#" not in h and h == cur) else ""
        return f'<a href="{href(h)}"{on}>{label}</a>'
    quick = [("index#routes", "How it works"), ("ledger", "Climate"), ("economics", "Economics")]
    groups = [("Climate", [("value", "Why split?"), ("ledger", "Carbon ledger"), ("nitrogen", "Nitrogen and farming")]),
              ("How it works", [("index#routes", "Overview"), ("value#how", "How the split works"), ("value#developers", "Who builds splitters")]),
              ("The nine routes", [(r[0], r[3] + (" (option)" if r[0] in ("rock", "sludge") else "")) for r in THEMES]),
              ("Money", [("economics", "Economics"), ("economics#calculator", "Calculator")]),
              ("The plan", [("plan", "The plan"), ("plan#changes", "What changed since July"), ("about", "About us"), ("Elementals-Recycling-Blueprint.pdf", "The paper (PDF)")]),
              ("Regions", [("regions", "All regions")] + [(r[0], r[1]) for r in REGIONS]),
              ("Questions", [("faq", "FAQ"), ("risks", "Risks and unknowns"), ("faq#words", "Glossary")])]
    q = "".join(link(h, l) for h, l in quick)
    g = "".join(f'<div class="grp"><p>{t}</p>{"".join(link(h, l) for h, l in items)}</div>' for t, items in groups)
    opts = "".join(f'<option value="{r[0]}">{r[1]}</option>' for r in REGIONS)
    sel = lambda i, c: f'<label class="regsel {c}"><span>Region</span><select class="region" id="{i}">{opts}</select></label>'
    js = ("<script>{const b=document.querySelector('.menubtn'),m=document.getElementById('menu'),sc=document.querySelector('.scrim'),l=b.querySelector('.lbl');"
          "const set=o=>{b.setAttribute('aria-expanded',o);m.classList.toggle('open',o);sc.hidden=!o;l.textContent=o?'Close':'Menu';"
          "document.documentElement.classList.toggle('menu-open',o);if(o){const f=m.querySelector('a');f&&f.focus()}};"
          "b.addEventListener('click',()=>set(b.getAttribute('aria-expanded')!=='true'));sc.addEventListener('click',()=>set(false));"
          "m.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});"
          "document.addEventListener('keydown',e=>{if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'){set(false);b.focus()}})}</script>")
    return ('<header class="nav"><div class="wrap"><a class="brand" href="/"><b>ER</b>Elementals Recycling</a>'
            f'<nav class="quick" aria-label="Main topics">{q}</nav>' + sel("region-top", "top") +
            '<button type="button" class="menubtn" aria-expanded="false" aria-controls="menu"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span><span class="lbl">Menu</span></button></div></header>'
            f'<nav class="sidepanel" id="menu" aria-label="Site menu">{sel("region-menu", "inmenu")}<div class="grps">{g}</div><a class="cta" href="/#join">Get involved</a></nav><div class="scrim" hidden></div>'
            + js)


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


FOOT_T = '''<footer class="band"><div class="wrap">
<div><b>Elementals Recycling</b>Returning waste to its elemental form. A blueprint for permanent carbon storage and nutrient recovery, starting in Flanders.</div>
<div><b>Contact</b><a href="mailto:danny@elementalsrecycling.org">danny@elementalsrecycling.org</a></div>
<div><b>The blueprint</b><a href="/Elementals-Recycling-Blueprint.pdf" download>Download the paper (PDF, draft v1.7)</a></div>
<div><b>Status</b>All facility figures are Class 5 engineering projections awaiting pilot validation and a full life-cycle assessment. <a href="/risks">Risks and unknowns</a></div>
<div><b>About</b><a href="/about">Who we are</a><br>Text and figures: <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>. Code: <a href="https://github.com/Elementals-Recycling/elementalsrecycling.org" rel="noopener">GitHub</a>.<br>Last updated: {UPDATED}</div>
</div></footer>'''

import datetime
FOOT = FOOT_T.replace('{UPDATED}', datetime.date.today().strftime('%-d %B %Y'))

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


RSWITCH = ('<label class="rswitch"><span>Numbers for</span><select class="region">'
           + "".join(f'<option value="{r[0]}">{r[1]}</option>' for r in REGIONS)
           + '</select></label><p class="rmiss" hidden>Not researched yet for <b></b>. <a href="/regions">What we know per region</a></p>')
RJS = ("<script>{const D='" + REGIONS[0][0] + "',N=" + json.dumps({r[0]: r[1] for r in REGIONS}) + ";let r=D;try{r=localStorage.getItem('er-region')||D}catch(e){}if(!(r in N))r=D;"
       "const apply=v=>{r=v;try{localStorage.setItem('er-region',v)}catch(e){}document.querySelectorAll('select.region').forEach(s=>s.value=v);"
       "document.querySelectorAll('.regional').forEach(b=>{let hit=false;b.querySelectorAll(':scope>[data-region]').forEach(c=>{const on=c.dataset.region.split(' ').includes(v);c.hidden=!on;hit=hit||on});"
       "const m=b.querySelector(':scope>.rmiss');if(m){m.hidden=hit;m.querySelector('b').textContent=N[v]}"
       "})};"
       "document.querySelectorAll('select.region').forEach(s=>s.addEventListener('change',e=>apply(e.target.value)));apply(r)}</script>")
NOTE = ('<div class="regionnote"><div class="wrap">The worked examples on this page use <b>Flanders</b>, the first region. '
        '<a href="/regions">Other regions</a></div></div>')


def page(pid, title, body, desc):
    body = re.sub(r'(<div class="regional"[^>]*>)', lambda mo: mo.group(1) + RSWITCH, fill(body))
    body = re.sub(r"€([+−])(?=\d)", r"\1€", body)   # sign before the euro: +€3, −€17
    if pid in FLANDERS_PAGES:
        body = NOTE + body
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><script>document.documentElement.classList.add('js')</script><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{html.escape(desc)}"><meta property="og:type" content="website"><meta property="og:site_name" content="Elementals Recycling"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="https://elementalsrecycling.org/{"" if pid == "index" else pid}"><meta property="og:image" content="https://elementalsrecycling.org/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://elementalsrecycling.org/share.jpg"><link rel="canonical" href="https://elementalsrecycling.org/{"" if pid == "index" else pid}">
{FONTS}<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.png" type="image/png" sizes="64x64"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="stylesheet" href="/site.css"></head>
<body>{nav(pid)}<main>{body}</main>{FOOT}{RJS}</body></html>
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
    return page(tid, f"{name} | Elementals", headband + route_box(tid) + rest + nxt, desc)


def main():
    OUT.mkdir(exist_ok=True)
    shutil.copy(FRAG.parent / "site.css", OUT / "site.css")
    for f in ("favicon.svg", "favicon.png", "apple-touch-icon.png", "share.jpg"):
        shutil.copy(FRAG.parent / f, OUT / f)
    pdf = FRAG.parent.parent / "paper" / "Elementals_Recycling_Blueprint.pdf"   # run paper/build_paper.py first
    if pdf.exists():
        shutil.copy(pdf, OUT / "Elementals-Recycling-Blueprint.pdf")
    (OUT / ".nojekyll").write_text("")
    idx = (FRAG / "index.html").read_text().replace("{{TABLE}}", grouped_table())
    (OUT / "index.html").write_text(page("index", "Elementals Recycling", idx, "Organic waste: from carbon source to carbon sink. An open blueprint for splitting biogenic methane into solid carbon and clean hydrogen, with the numbers worked out per region."))
    value = (FRAG / "value.html").read_text()
    (OUT / "value.html").write_text(page("value", "Why split? | Elementals", value, "Why splitting biogas into hydrogen and solid carbon earns more than burning it, with a calculator at current prices."))
    ledger = (FRAG / "ledger.html").read_text()
    (OUT / "ledger.html").write_text(page("ledger", "Carbon ledger | Elementals", ledger, "The Elementals Recycling carbon ledger: permanent removal, avoided emissions and the plant's own emissions, kept apart, per ERF and per region."))
    plan = (FRAG / "plan.html").read_text()
    (OUT / "plan.html").write_text(page("plan", "The plan | Elementals", plan, "Capital, revenue, the three steps to a first ERF, the network per region and the funding map."))
    for pid, title, desc in (("about", "About us | Elementals", "Who is behind Elementals Recycling: an open blueprint, not a company. No legal entity, no donations, no partners yet; open code and Creative Commons text."),
                             ("risks", "Risks and unknowns | Elementals", "The weak points of the Elementals Recycling blueprint: carbon black grade, plasma at scale, hydrogen, machine prices, certification, methane slip, permits."),
                             ("economics", "Economics | Elementals", "Running costs, profit, pay-back, carbon credits, feedstock price, facility size and the hub-and-spoke option for an Elementals Recycling Facility (ERF), per region."),
                             ("nitrogen", "Nitrogen | Elementals", "What an Elementals Recycling facility does with manure nitrogen in Flanders: liquid concentrate, ammonium sulphate, the urea idea, ammonia emissions, and why struvite comes from the sludge line."),
                             ("regions", "Regions | Elementals", "One idea, different regions: where Elementals Recycling has numbers, what kind of ERF fits each region, and which regions come next."),
                             ("flanders", "Flanders | Elementals", "Flanders, the first region of Elementals Recycling: new ERFs on dry farm waste. The full blueprint, ledger, economics and plan."),
                             ("california", "California | Elementals", "California: dairy digesters piped to biogas hubs. A first model of an ERF split module at a hub, and why fuel credits decide whether splitting can pay there."),
                             ("denmark", "Denmark | Elementals", "Denmark: biogas already covers over 40% of Danish gas use. A first model of an ERF split module at an existing Danish biogas plant."),
                             ("faq", "Questions and criticism | Elementals", "Honest answers to the hardest questions about Elementals Recycling: biogas, methane leaks, plasma hydrogen, carbon credits, nitrogen and biochar.")):
        (OUT / f"{pid}.html").write_text(page(pid, title, (FRAG / f"{pid}.html").read_text(), desc))
    for i, t in enumerate(THEMES):
        (OUT / f"{t[0]}.html").write_text(theme_page(i, t))
    # preview of the panel pattern (not in the menu or sitemap, noindex)
    import preview
    pv = page("economics", "Economics, preview | Elementals", preview.build((FRAG / "economics.html").read_text()), "Preview of a new layout for the economics page.")
    (OUT / "preview-economics.html").write_text(pv.replace("<head>", '<head><meta name="robots" content="noindex">', 1))
    # 404 page (GitHub Pages serves /404.html for unknown addresses); not in the sitemap
    nf = ('<section class="band pagehead"><div class="wrap" style="grid-template-columns:minmax(0,1fr)"><div><h1>Page not found</h1>'
          '<p>This address does not exist, or the page has moved. Try one of these:</p></div></div></section>'
          '<section class="band"><div class="wrap"><ul><li><a href="/">Home</a></li><li><a href="/value">Why split?</a></li>'
          '<li><a href="/ledger">Carbon ledger</a></li><li><a href="/economics">Economics</a></li><li><a href="/plan">The plan</a></li>'
          '<li><a href="/regions">Regions</a></li><li><a href="/faq">Questions and criticism</a></li></ul>'
          '<p style="margin-top:16px">Found a broken link on the site? <a href="mailto:danny@elementalsrecycling.org">Tell us</a>.</p></div></section>')
    (OUT / "404.html").write_text(page("404", "Page not found | Elementals", nf, "Page not found.").replace("<head>", '<head><meta name="robots" content="noindex">', 1))
    # old address of route 4: forward to the solid digestate page
    (OUT / "biochar.html").write_text('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Solid digestate | Elementals</title>'
                                      '<link rel="canonical" href="https://elementalsrecycling.org/digestate"><meta http-equiv="refresh" content="0; url=/digestate">'
                                      '</head><body><p>This page has moved to <a href="/digestate">Solid digestate</a>.</p></body></html>\n')
    urls = sorted(p.stem for p in OUT.glob("*.html") if p.stem not in ("biochar", "404", "preview-economics"))
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>https://elementalsrecycling.org/{'' if u == 'index' else u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://elementalsrecycling.org/sitemap.xml\n")
    n = len([p for p in OUT.glob("*.html") if p.stem not in ("biochar", "preview-economics", "404")])
    print("built", n, "pages + 1 preview + 1 redirect")


main()
