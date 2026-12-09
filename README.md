# Elementals Recycling

Open blueprint and website for Elementals Recycling: turning organic waste into solid carbon, clean hydrogen and fossil-free fertiliser to draw down CO₂.

Website: https://elementalsrecycling.org

## Layout
- `docs/` – the published website (GitHub Pages serves this folder). Generated: do not edit by hand.
- `build/` – website sources: `pages/*.html` (one fragment per page), `site.css`, and `build.py`.
- `paper/` – the Elementals Recycling Blueprint: `paper.md` (master text), `paper.css`, `build_paper.py`.
- `analysis/` – the calculations behind the figures: `calc.py` (heat balance, value of methane, hydrogen routes, optional pyrolysis add-on), `ledger.py` (carbon ledger: removal, avoided and emitted, per facility and per region) and `economics.py` (operating costs, profit and pay-back per site type, carbon-credit layer, feedstock price, facility size, hub-and-spoke, retrofits).

## Rebuild
```
pip install weasyprint markdown
python3 build/build.py          # website -> docs/
python3 paper/build_paper.py    # paper -> paper/Elementals_Recycling_Blueprint.pdf
```
All facility figures are Class 5 engineering projections pending pilot validation and a full life-cycle assessment.
