"""Preview of the 'short answer + key figures + click-to-open panels' pattern on the economics page.
Built from the live fragment (nothing is deleted or rewritten except the order and the panel headers).
Published at /preview-economics, not in the menu or the sitemap, noindex."""
import re

ANSWERS = {   # one-line answer shown on each closed panel (tokens allowed)
    "calculator": "Choose a site type, move the prices, and see profit and pay-back change.",
    "short": "The main points of this page in seven short paragraphs.",
    "year": "After an 8% return a rural site is at {{rural_profit}} million a year, a park site at {{park_profit}}, a port site at {{port_profit}}. Every line with its price.",
    "port": "A port site pays about €{{port_ccs_cost}} million a year to store its CO₂, and nothing pays that back until removal credits are sold.",
    "capex": "Class 5 estimates, half to double. The digesters are cross-checked against Korskro; the plasma torches not yet.",
    "levers": "A gate fee, a fair hydrogen price, a power contract and credits for stored CO₂ give every site {{lev_all_rng}} million a year of profit.",
    "whatif": "Inject instead of split, add crops, more rural sites, fossil gas in the torches, bigger torches: what each one changes.",
    "power": "About {{mw}} MW around the clock: a grid connection, a wind or solar contract, and gas storage for flexibility.",
    "credits": "Only stored CO₂ can earn removal credits today. They are a separate layer, never in the base case.",
    "feedstock": "On average the ERF is paid about €{{feed_price_abs}} a tonne for its feed. Paying farmers more only works at high prices.",
    "size": "{{feed}} t a year captures most of the economies of scale; below about 200,000 t an ERF does not pay.",
    "hub": "Digesters inject biomethane and a plasma hub in the port takes it out: fewer trucks, but weaker removal claims.",
    "retrofit": "Biogas plants whose green-power support ends can become gas suppliers for about €2–3.5 million each.",
}
ORDER = ["calculator", "short", "year", "port", "capex", "levers", "whatif", "power", "credits", "feedstock", "size", "hub", "retrofit"]
TOP = """<section class="band"><div class="wrap two">
<div>
<p class="kicker" style="margin:0;font-weight:700;color:var(--blueink)">The short answer</p>
<h2 style="margin-top:6px">The products pay most of the bill</h2>
<p style="margin-top:14px;font-size:19px">An ERF costs {{capex_all_rng}} to build. At long-run prices and with every form of support switched off, no site type covers an 8% return on its capital: a rural site falls short by €{{rural_loss_abs}} million a year. A port site falls short by about €{{port_profit_abs}} million, mostly because it pays to store its CO₂.</p>
<p>Four ordinary levers turn every site type into a profit of {{lev_all_rng}} million a year. Each part of the full story is one click away below; nothing has been left out.</p>
</div>
FACTS
</div></section>"""
BANNER = ('<div class="regionnote" style="background:#fff4d6"><div class="wrap"><b>Preview of a new layout.</b> Same text, same numbers: '
          'the short answer on top, the full story in panels that open with a click. Not in the menu. The live page is '
          '<a href="/economics">Economics</a>.</div></div>')
JS = """<script>{const op=()=>{const id=decodeURIComponent(location.hash.slice(1));if(!id)return;const t=document.getElementById(id);if(!t)return;
const d=t.matches('details')?t:(t.closest('details')||t.querySelector('details.more'));if(d&&!d.open){d.open=true}setTimeout(()=>t.scrollIntoView(),30)};
addEventListener('hashchange',op);op();
document.querySelectorAll('details.more').forEach(d=>d.addEventListener('toggle',()=>dispatchEvent(new Event('resize'))))}</script>"""

def _close(s, i):
    depth = 0
    for m in re.finditer(r"<div\b|</div>", s[i:]):
        depth += 1 if m.group(0) == "<div" else -1
        if depth == 0:
            return i + m.end()

def build(frag):
    a = frag.index('<div data-region="flanders">') + len('<div data-region="flanders">')
    b = frag.index('</div><div data-region="denmark"')
    fl = frag[a:b]
    secs = re.findall(r"<section[^>]*>.*?</section>", fl, flags=re.S)
    by = {}
    for s in secs:
        m = re.match(r'<section class="([^"]*)"(?: id="([^"]*)")?>', s)
        by[m.group(2) or "short"] = (m.group(1), s)
    short_cls, short = by["short"]
    fi = short.index('<div class="facts"'); facts = short[fi:_close(short, fi)]
    out = [TOP.replace("FACTS", facts)]
    for key in ORDER:
        cls, s = by[key]
        m = re.match(r'<section[^>]*><div class="wrap( two)?"[^>]*>', s)
        inner = s[m.end():s.rindex("</div></section>")]
        h = re.search(r"<h2[^>]*>(.*?)</h2>", inner, flags=re.S)
        title = re.sub(r"<[^>]+>", "", h.group(1)).strip()
        inner = inner[:h.start()] + inner[h.end():]
        if key == "short":
            title = "The main points"
            inner = inner.replace(facts, "")
        sid = "" if key == "short" else f' id="{key}"'
        out.append(f'<section class="band {cls.replace("band", "").strip()} fold"{sid}><div class="wrap"><details class="more">'
                   f'<summary><span class="t">{title}</span><span class="a">{ANSWERS[key]}</span></summary>'
                   f'<div class="{"two" if m.group(1) else "body"}">{inner}</div></details></div></section>')
    new_fl = "\n".join(out)
    new_fl = (new_fl.replace("The calculator is at the bottom of this page, after the explanations.", "The calculator is the first panel below.")
                    .replace("the calculator at the bottom of this page", "the calculator panel")
                    .replace("Use the calculator at the bottom of this page.", "Use the calculator panel."))
    return BANNER + frag[:a] + new_fl + frag[b:] + JS
