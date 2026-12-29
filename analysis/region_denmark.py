#!/usr/bin/env python3
"""Denmark: first region after Flanders (working analysis, Dec 2026). NOT on the website yet.

The Danish case is Tier 1 already built: about 60 central and farm biogas plants upgrade their gas
and inject it into the grid (biogas > 40% of Danish gas use in 2025). So the Danish ERF is not a new
plant on dry feed but a SPLIT MODULE added next to an existing large biogas plant: plasma torches,
a urea train (no hydrogen pipeline before ~2031), grid connection. Digesters, upgrading and often CO2
capture for Greensand storage already exist, so they are neither costed nor credited here.

The money question is the gas the plant gives up: what its biomethane earns today (gas price plus
its guarantee of origin, plus a state premium for subsidised plants). The climate question is the
inject-vs-split comparison (inject_vs_split.py) on the Danish grid.

Sources (Dec 2026):
  Energinet via Biogas Danmark: biogas > 40% of Danish gas use in 2025; 60 plants on the grid (Apr 2026).
  ~8.3 TWh biomethane injected Oct 2024 - Sep 2025 (Mordor Intelligence citing Energinet).
  Danish Energy Agency 2025: average methane loss 2.8% of production (80 plants).
  Electricity Maps: DK grid 123.6 g CO2e/kWh (2025, flow-traced), day-ahead EUR 80.1/MWh (2025).
  Greensand (INEOS): commercial CO2 storage since 18 Sep 2026, 400 kt/yr, mostly biogenic CO2 from biomethane plants.
  Energinet: Danish-German hydrogen pipeline end-2031 at the earliest.
  Irish Farmers Journal: Danish AD uses ~33% of slurry and manure, aim 70%.
  State aid: DKK 13 bn price premium per GJ injected, 20 years, tenders 2024-2030 (EC approval, Enerdata).
Run: python3 analysis/region_denmark.py
"""
import economics as EC
from ledger import FLANDERS, CASES, ledger, CO2_PER_C, PLASMA_KWH_PER_KG, UREA_MWH_PER_T
from inject_vs_split import split_minus_inject, H2_PER_CH4, UREA_PER_H2, C_PER_CH4

HHV = 15.4
DENMARK = dict(
    name="Denmark",
    plant_ch4_t=14_600,          # one large central plant, ~37 million m3 biogas a year (Korskro scale)
    grid_g=dict(low=177, central=124, high=106),       # g CO2e/kWh: LowCarbonPower 2024/25, Electricity Maps 2025, LowCarbonPower 2025/26
    power=dict(low=120, central=95, high=70),          # EUR/MWh all-in: day-ahead EUR 80 (2025) plus grid fees; PPA in the high case
    biomethane_mwh=8.3e6,        # injected per year
    fossil_fill=dict(now=1.0, y2034=0.0),             # fossil gas filling the gap: today all of it; Denmark aims at 100% biogas by ~2034
    # what the plant gives up per MWh of biomethane it splits instead of injecting (gas + GO, EUR/MWh); ASSUMPTIONS
    gas_value=dict(low_gas=50, mid_gas=70, high_gas=90),
    fte=15,
)

def module(k="central", gas_value=70, h2_use="urea", d=DENMARK):
    """One split module next to a Danish biogas plant: EUR M per year and climate effect."""
    e = EC.ECON[k]; ch4 = d["plant_ch4_t"]
    # capital: plasma, grid connection and the urea train of a Flemish rural ERF, scaled to this methane
    L = ledger(FLANDERS, CASES[k], "rural"); s = ch4 / L["ch4_t"]
    mods = EC.capex_modules("rural", L, FLANDERS["facility_t"], 1.0)
    if h2_use != "urea":                                                         # pipeline case: add the hydrogen compressor and connection
        mods.update({n: (a * (L["ch4_t"] / EC.REF["ch4"]) ** ex, b * (L["ch4_t"] / EC.REF["ch4"]) ** ex) for n, (a, b, _, ex) in EC.CAPEX["pipeline"].items()})
    keep = [m for m in mods if any(w in m for w in ("Plasma", "Grid connection", "Nitrogen unit", "Haber", "Urea"))] if h2_use == "urea" \
        else [m for m in mods if any(w in m for w in ("Plasma", "Grid connection", "Hydrogen compressor"))]
    assert len(keep) == (5 if h2_use == "urea" else 3), keep                     # Dec 29 fix: the nitrogen unit was silently left out
    lo = sum(mods[m][0] for m in keep) * s ** 0.9; hi = sum(mods[m][1] for m in keep) * s ** 0.9
    cx = {"low": hi, "central": (lo + hi) / 2, "high": lo}[k] * 1.15          # +15% for tie-in, buildings, ATEX
    h2 = ch4 * H2_PER_CH4; c = ch4 * C_PER_CH4
    cb_sold = c * (1 - CASES[k]["cb_internal_loss"]) / 0.97                     # tonnes of carbon black
    if h2_use == "urea":
        urea = h2 * UREA_PER_H2; rev_h = urea * (e["urea"] + e["urea_premium"]) / 1e6
        mwh = h2 * PLASMA_KWH_PER_KG + urea * UREA_MWH_PER_T
    else:
        urea = 0; rev_h = h2 * 1000 * e["h2"] / 1e6; mwh = h2 * (PLASMA_KWH_PER_KG + 3)   # + compression into the pipeline
    rev = rev_h + cb_sold * e["cb"] / 1e6
    gas_lost = ch4 * HHV * gas_value / 1e6
    power = mwh * d["power"][k] / 1e6
    opex = power + d["fte"] * EC.STAFF_COST + cx * (e["maint"] + 0.01) + e["consumables"] * 0.5
    capch = cx * 0.1019                                                          # 8% over 20 years
    profit = rev - gas_lost - opex - capch
    clim = {f: split_minus_inject(k, f=f, leak=0.01, grid_g=d["grid_g"][k], h2_use=h2_use) for f in (1.0, 0.0)}
    removal = clim[1.0]["R"] * ch4
    return dict(capex=cx, rev=rev, gas_lost=gas_lost, opex=opex, power=power, capch=capch, profit=profit,
                urea=urea, cb_t=cb_sold, mwh=mwh, removal=removal,
                vs_inject_now=clim[1.0]["diff"] * ch4, vs_inject_2034=clim[0.0]["diff"] * ch4,
                breakeven_gas=(rev - opex - capch) * 1e6 / (ch4 * HHV))

def country(share=0.25, d=DENMARK, k="central"):
    """If `share` of Danish biomethane were split instead of injected."""
    ch4 = d["biomethane_mwh"] / HHV * share; m = module(k, d=d); n = ch4 / d["plant_ch4_t"]
    return dict(ch4=ch4, modules=n, removal=m["removal"] * n, vs_inject_now=m["vs_inject_now"] * n, vs_inject_2034=m["vs_inject_2034"] * n)

if __name__ == "__main__":
    for use in ("urea", "pipeline"):
        print(f"\n=== Split module at a Danish central plant, {DENMARK['plant_ch4_t']:,} t CH4/yr, hydrogen as {use} ===")
        for k in ("low", "central", "high"):
            m = module(k, h2_use=use)
            print(f" {k:8s} capex {m['capex']:5.1f}M  revenue {m['rev']:5.1f}M  opex {m['opex']:4.1f}M  capital {m['capch']:4.1f}M"
                  f"  -> pays up to EUR {m['breakeven_gas']:4.0f}/MWh for the gas")
        for gv in DENMARK["gas_value"].values():
            m = module("central", gas_value=gv, h2_use=use)
            print(f"   gas worth EUR {gv}/MWh: profit {m['profit']:+5.1f}M/yr")
    m = module("central")
    print(f"\nClimate per module (urea): removal {m['removal']:,.0f} t/yr (carbon black only; CO2 storage already happens at the plant)")
    print(f"  split minus inject: {m['vs_inject_now']:+,.0f} t CO2e/yr with fossil gas filling the gap, {m['vs_inject_2034']:+,.0f} once the grid is all biogas")
    for sh in (0.1, 0.25, 0.5):
        c = country(sh)
        print(f"Denmark, {sh:.0%} of biomethane split: {c['ch4']/1e3:,.0f} kt CH4, {c['modules']:.0f} modules, removal {c['removal']/1e6:.2f} Mt, "
              f"vs injecting {c['vs_inject_now']/1e6:+.2f} Mt now / {c['vs_inject_2034']/1e6:+.2f} Mt in a 100%-biogas grid")


def tokens():
    """Figures for the website, prefixed dk_."""
    from numbers_fmt import fmt
    k = "central"; m = module(k); lo = module("low"); hi = module("high"); mp = module(k, h2_use="pipeline")
    T = {}
    T["dk_ch4"] = fmt(DENMARK["plant_ch4_t"], 100)
    T["dk_bm_twh"] = f"{DENMARK['biomethane_mwh'] / 1e6:.1f}"
    T["dk_bm_kt"] = fmt(DENMARK["biomethane_mwh"] / HHV / 1000, 10)
    T["dk_capex"] = f"{m['capex']:.0f}"; T["dk_capex_pipe"] = f"{mp['capex']:.0f}"
    T["dk_rev"] = f"{m['rev']:.0f}"; T["dk_opex"] = f"{m['opex']:.0f}"; T["dk_capch"] = f"{m['capch']:.0f}"
    T["dk_be"] = f"€{m['breakeven_gas']:.0f}"; _e = lambda x: ("−" if x < 0 else "") + f"€{abs(x):.0f}"
    T["dk_be_rng"] = f"{_e(lo['breakeven_gas'])} to {_e(hi['breakeven_gas'])}"
    for gv in (30, 50, 70, 90):
        p = module(k, gas_value=gv)["profit"]
        T[f"dk_profit{gv}"] = ("+" if p >= 0 else "−") + f"€{abs(p):.1f}"
    T["dk_rem"] = fmt(m["removal"], 1000); T["dk_rem_k"] = fmt(m["removal"], 1000)
    T["dk_vs_now"] = fmt(m["vs_inject_now"], 1000); T["dk_vs_2034"] = fmt(m["vs_inject_2034"], 1000)
    T["dk_urea"] = fmt(m["urea"], 1000); T["dk_cb"] = fmt(m["cb_t"], 100)
    T["dk_h2"] = fmt(DENMARK["plant_ch4_t"] * H2_PER_CH4, 100)
    T["dk_gwh"] = f"{m['mwh'] / 1000:.0f}"
    T["dk_per10"] = f"€{DENMARK['plant_ch4_t'] * HHV * 10 / m['removal']:.0f}"
    c = country(0.25)
    T["dk_cty_mod"] = f"{c['modules']:.0f}"; T["dk_cty_rem"] = f"{c['removal'] / 1e6:.2f}"; T["dk_cty_vs"] = f"{c['vs_inject_now'] / 1e6:.2f}"
    T["dk_grid"] = str(DENMARK["grid_g"]["central"]); T["dk_power"] = f"€{DENMARK['power']['central']}"
    # ledger lines for one module, split minus inject, t CO2e/yr (fossil gas fills the gap today)
    x = split_minus_inject(k, f=1.0, leak=0.01, grid_g=DENMARK["grid_g"][k], h2_use="urea"); q = DENMARK["plant_ch4_t"]
    lines = dict(l_rem="carbon in durable uses", l_cbprod="furnace black: production", l_cbeol="furnace black: end-of-life CO2",
                 l_urea="fossil urea replaced", l_fill="fossil gas filling the gap", l_leak="its upstream methane leak")
    for t, name in lines.items():
        for box in ("removed", "avoided", "emitted"):
            if name in x[box]: T["dk_" + t] = fmt(x[box][name] * q, 100)
    T["dk_l_power"] = fmt(next(v for kk, v in x["emitted"].items() if kk.startswith("electricity")) * q, 100)
    T["dk_l_R"] = fmt(x["R"] * q, 100); T["dk_l_A"] = fmt(x["A"] * q, 100); T["dk_l_E"] = fmt(x["E"] * q, 100); T["dk_l_net"] = fmt(x["diff"] * q, 100)
    T["dk_plant_loss"] = fmt(q / (1 - 0.028) * 0.028 * 28, 100)   # 2.8% loss at the plant, t CO2e/yr, happens either way
    T["dk_urea_co2"] = fmt(m["urea"] * 44.01 / 60.06, 100)   # CO2 bound in the urea, taken from the plant's biogas
    c = country(0.25); T["dk_cty_ch4"] = fmt(c["ch4"] / 1000, 1)
    # the same module with urea at the early-December 2026 price (EUR 545/t instead of the central 620)
    old = EC.ECON["central"]["urea"]; EC.ECON["central"]["urea"] = 545
    try: T["dk_be_urea_dec"] = f"€{module(k)['breakeven_gas']:.0f}"
    finally: EC.ECON["central"]["urea"] = old
    return T
