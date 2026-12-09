#!/usr/bin/env python3
"""Elementals Recycling: economics of one facility, the carbon-credit layer, feedstock price,
facility size, hub-and-spoke and retrofits. Flanders settings. Run: python3 analysis/economics.py

Rules kept here:
  - The base case has NO carbon credits and NO subsidies. Credits are a separate layer on top.
  - Only the REMOVAL box of the ledger (ledger.py) can earn removal credits. Avoided tonnes are
    never credited: they already show up in the buyer's own emissions (EU ETS for hydrogen,
    carbon black and ammonia/urea plants) or in Belgium's national inventory (manure methane).
  - Every price is a setting with a low / central / high value. "low" = worse for the plant.
All figures are Class 5 estimates (+/- 30-50%) for discussion, not for investment decisions.
"""
import json, math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ledger import FLANDERS, CASES, SITES, ledger   # noqa: E402

REG = FLANDERS
WACC, YEARS = 0.08, 20
CRF = WACC / (1 - (1 + WACC) ** -YEARS)          # capital recovery factor, ~0.102
CLEAN_FEED_T = 190_000                            # clean-line feedstock that a feedstock price applies to
SOLID_DIGESTATE_T = 30_000                        # pressed solid fraction, ~28% dry matter

# ---------------------------------------------------------------- capital (EUR million, low-high, Class 5)
CAPEX = {
    "core": {   # every site
        "Anaerobic digesters (x4)": (18.0, 24.0),
        "Civil works, buffer ponds, battery": (6.0, 10.0),
        "Mechanical separation and membranes (UF/RO)": (4.5, 7.0),
        "Biogas cleaning and upgrading": (2.5, 4.5),
        "Plasma torch array": (6.0, 9.0),
        "Grid connection and substation (~6 MW)": (1.0, 3.0),   # new line (Dec 2026)
    },
    "pipeline": {"Hydrogen compressor and pipeline connection": (0.5, 1.5)},
    "urea": {"Nitrogen unit (PSA)": (0.9, 1.6), "Haber-Bosch loop": (7.2, 11.0), "Urea reactor and granulator": (14.0, 17.8)},
    "storage": {"CO2 drying, compression, liquefaction and buffer tanks": (3.0, 6.0)},
    "use": {"CO2 compression and line to greenhouses": (1.0, 2.0)},
}
def capex_modules(site):
    s = SITES[site]
    mods = dict(CAPEX["core"])
    mods.update(CAPEX["pipeline"] if s["h2"] == "pipeline" else CAPEX["urea"])
    if s["co2"] in ("storage", "use"):
        mods.update(CAPEX[s["co2"]])
    return mods
def capex(site, k):
    lo = sum(v[0] for v in capex_modules(site).values()); hi = sum(v[1] for v in capex_modules(site).values())
    return {"low": hi, "central": (lo + hi) / 2, "high": lo}[k], lo, hi   # "low" case = expensive plant

# ---------------------------------------------------------------- prices and running costs
ECON = {
    "low": dict(h2=3.0, cb=400, urea=550, power=130, co2_ts=150, co2_sale=0, sludge_fee=70, sludge_out=0.7,
                minor=0.2, digestate=-25, fte=45, maint=0.04, consumables=1.2),
    "central": dict(h2=4.0, cb=950, urea=620, power=100, co2_ts=125, co2_sale=20, sludge_fee=100, sludge_out=0.5,
                    minor=0.5, digestate=-10, fte=35, maint=0.03, consumables=0.8),
    "high": dict(h2=5.5, cb=1200, urea=700, power=75, co2_ts=100, co2_sale=40, sludge_fee=120, sludge_out=0.3,
                 minor=0.8, digestate=0, fte=28, maint=0.025, consumables=0.5),
}
SOURCES = {
    "h2": "Grey hydrogen costs about EUR 4.5-5/kg with gas near EUR 80/MWh (early Dec 2026) and a little over EUR 2/kg at EUR 30-40 gas (ACER). A 20-year plant should not bank on today's gas spike: central EUR 4/kg. A refinery replacing grey hydrogen also avoids ~9 kg CO2/kg under the EU ETS (~EUR 0.7/kg at EUR 80/t).",
    "cb": "N550 carbon black averaged ~EUR 0.93/kg FOB in Europe in Q1 2026 (Procurement Resource). Low case: plasma carbon only sells as low-grade filler (~EUR 400/t).",
    "urea": "European urea EUR 605-745/t in early November 2026 (UkrAgroConsult).",
    "power": "Belgian day-ahead averaged EUR 82.6/MWh in 2025 (Electricity Maps); central all-in EUR 100/MWh incl. grid fees for a ~6 MW high-voltage connection; high case = a renewable PPA at ~EUR 75.",
    "co2_ts": "North Sea CO2 transport and storage could cost EUR 100-150/t (Table.Media, Feb 2026, on new forecasts).",
    "fte": "24/7 operation in shifts: 28-45 people at EUR 80,000 all-in.",
}
STAFF_COST = 0.08    # EUR M per FTE

def economics(site, k, feed_price=0.0, credits=None, capex_override=None):
    """One facility, one year, EUR million. credits: dict of EUR/t per credit type, or None for the base case."""
    e, f = ECON[k], CASES[k]
    L = ledger(REG, f, site)
    s = SITES[site]
    cx = capex_override if capex_override is not None else capex(site, k)[0]
    h2_t = REG["ch4_t"] * 4.032 / 16.043
    c_t = REG["ch4_t"] * 12.011 / 16.043
    cb_sold = c_t * (1 - f["cb_internal_loss"])
    urea_t = h2_t / 6.048 * 60.06 if s["h2"] == "urea" else 0
    co2_stored = L["removal"]["Biogenic CO2 to geological storage"]
    co2_used = REG["biogas_co2_t"] * 0.9 if s["co2"] == "use" else 0
    rev = {
        "Hydrogen": h2_t * e["h2"] / 1000 if s["h2"] == "pipeline" else 0,
        "Urea": urea_t * e["urea"] / 1e6,
        "Carbon black": cb_sold * e["cb"] / 1e6,
        "Sludge gate fees (10,000 t)": 10_000 * e["sludge_fee"] / 1e6,
        "CO2 to greenhouses": co2_used * e["co2_sale"] / 1e6,
        "K-struvite, liquid fertiliser, aggregate": e["minor"],
        "Feedstock gate fees": max(0, -feed_price) * CLEAN_FEED_T / 1e6,
    }
    cost = {
        f"Electricity ({L['gwh']:.0f} GWh)": L["gwh"] * e["power"] / 1000,
        "Staff": e["fte"] * STAFF_COST,
        "Maintenance, insurance, overheads": cx * (e["maint"] + 0.01),
        "Membranes, chemicals, plasma consumables, lab": e["consumables"],
        "CO2 transport and storage": co2_stored / 0.9 * e["co2_ts"] / 1e6 if s["co2"] == "storage" else 0,  # pay per tonne shipped
        "Solid digestate out as soil improver": -SOLID_DIGESTATE_T * e["digestate"] / 1e6,
        "Off-site incineration of sludge solids": e["sludge_out"],
        "Feedstock bought from farmers": max(0, feed_price) * CLEAN_FEED_T / 1e6,
    }
    cred = {}
    if credits:
        cond_emis = (co2_stored / 0.9 * 0.12 / 1000) * f["grid_g"] if s["co2"] == "storage" else 0   # CRCF nets the activity's own emissions
        cred = {
            "BioCCS removal credits (EU CRCF)": max(0, co2_stored - cond_emis) * credits.get("bioccs", 0) / 1e6,
            "Solid carbon in durable uses (no methodology yet)": L["removal"]["Carbon black in durable uses"] * credits.get("solid_c", 0) / 1e6,
        }
        mrv = 0.1 + 0.10 * sum(cred.values())          # verification, registry fees, buffer pool
        cred["Verification, registry and buffer (minus)"] = -mrv if sum(cred.values()) else 0
    R, C, K = sum(rev.values()), sum(cost.values()), sum(cred.values())
    ebitda = R + K - C
    profit = ebitda - cx * CRF
    return dict(site=site, case=k, capex=cx, revenue=rev, cost=cost, credits=cred, R=R, C=C, K=K, ebitda=ebitda,
                capital_charge=cx * CRF, profit=profit, payback=cx / ebitda if ebitda > 0 else float("inf"),
                max_feed_price=feed_price + profit * 1e6 / CLEAN_FEED_T, gwh=L["gwh"], ledger=L)

CREDIT_PRICES = {   # EUR per tonne CO2
    "low": dict(bioccs=100, solid_c=0),
    "central": dict(bioccs=200, solid_c=0),
    "high": dict(bioccs=350, solid_c=135),
}

# ---------------------------------------------------------------- optional add-on: pyrolysis of the solid digestate
def biochar_addon(k):
    """Extra cash flow of adding a dryer + pyrolysis to one facility (EUR M/yr). Heat gap closed by a heat pump (COP 2.5)."""
    e = ECON[k]
    biochar_t = {"low": 3_300, "central": 3_360, "high": 3_500}[k]
    price = {"low": 150, "central": 300, "high": 400}[k]
    credit = {"low": 0, "central": 135, "high": 200}[k]          # Puro.earth biochar index ~EUR 135 (Aug 2026)
    removal = biochar_t * {"low": 0.30, "central": 0.38, "high": 0.50}[k] * {"low": 0.65, "central": 0.80, "high": 0.89}[k] * 44.01 / 12.011
    cx = {"low": 4.4 + 3.0, "central": (1.9 + 4.4) / 2 + 2.25, "high": 1.9 + 1.5}[k]   # pyrolysis + belt dryer
    heat_gap_gwh = {"low": 14.0, "central": 11.0, "high": 6.0}[k]
    yearly = (biochar_t * price + removal * credit) / 1e6 + SOLID_DIGESTATE_T * (-e["digestate"]) / 1e6 \
        - heat_gap_gwh / 2.5 * e["power"] / 1000 - cx * (e["maint"] + 0.02) - 4 * STAFF_COST
    return dict(capex=cx, yearly=yearly, net=yearly - cx * CRF, removal=removal)

# ---------------------------------------------------------------- facility size (per region)
SIZE = dict(density_t_km2=250,   # collectable feedstock per km2 per year for one plant (Flanders 8.44 Mt / 13,625 km2 = 620; ~40% available)
            road_factor=1.3, eur_tkm=0.15, eur_t_fixed=2.5, scale_exp_core=0.75, scale_exp_plasma=0.90, staff_exp=0.5,
            return_share=0.2)   # liquid-fertiliser concentrate and solids trucked back out, per tonne in
def cost_per_tonne(size_t, site="port", k="central", s=SIZE, density=None):
    """Processing cost per tonne of feed excluding feedstock and product revenues (which scale ~linearly with size)."""
    base = economics(site, k)
    x = size_t / 200_000
    plasma = 7.5; core_rest = base["capex"] - plasma
    cx = core_rest * x ** s["scale_exp_core"] + plasma * x ** s["scale_exp_plasma"]
    fixed = base["cost"]["Staff"] * x ** s["staff_exp"] + cx * (ECON[k]["maint"] + 0.01) + cx * CRF
    variable = (base["C"] - base["cost"]["Staff"] - base["cost"]["Maintenance, insurance, overheads"]) * x
    radius = math.sqrt(size_t / (math.pi * (density or s["density_t_km2"])))
    haul_km = 2 / 3 * radius * s["road_factor"]
    transport = (s["eur_tkm"] * haul_km + s["eur_t_fixed"]) * (1 + s["return_share"])
    return dict(size=size_t, plant=(fixed + variable) * 1e6 / size_t, transport=transport, haul_km=haul_km,
                total=(fixed + variable) * 1e6 / size_t + transport, capex=cx)

# ---------------------------------------------------------------- hub-and-spoke: move gas, not manure
HUB = dict(spoke_t=60_000,             # typical large Flemish farm digester scale
           ch4_per_t=REG["ch4_t"] / REG["facility_t"],
           grid_eur_mwh=(1.5, 3.0),     # injection + transmission exit + balancing (assumption, to verify with Fluvius/Fluxys)
           injection_capex=(1.0, 1.5),  # injection cabin + connection per spoke (Fluxys pays 50% of a transmission injection station)
           biomethane_cost=(61, 80),    # EUR/MWh production cost: ACER 2025 average 61; Ifri June 2026: 75-80 average
           go_manure_2025=103 - 37.7,   # ACER: TTF + manure GO 103 vs TTF 37.7 EUR/MWh in 2025 (DK/NL/DE markets)
           hub_ch4_t=100_000)           # one Antwerp hub = 12.5 standard facilities' methane
HHV = 15.4   # MWh per t CH4
def split_value_per_mwh(k):
    e = ECON[k]
    v = 250 * e["h2"] + 0.75 * 0.95 * e["cb"] - 250 * (12 + 3) / 1000 * e["power"]   # per t CH4; plasma + compression
    return v / HHV

def hub_and_spoke(k="central"):
    lo = k == "low"
    n_spokes = HUB["hub_ch4_t"] / (HUB["spoke_t"] * HUB["ch4_per_t"])
    hub_plasma_capex = 7.5 * (HUB["hub_ch4_t"] / 8_000) ** SIZE["scale_exp_plasma"]
    hub_power_gwh = HUB["hub_ch4_t"] * 0.25 * (12 + 3) / 1000 + 10
    out = dict(n_spokes=n_spokes, hub_plasma_capex=hub_plasma_capex, hub_power_gwh=hub_power_gwh,
               split_eur_mwh=split_value_per_mwh(k),
               spoke_cost_eur_mwh=HUB["biomethane_cost"][1 if lo else 0] + HUB["grid_eur_mwh"][1 if lo else 0],
               market_eur_mwh=37.7 + HUB["go_manure_2025"])
    hub_capex = hub_plasma_capex + 30                     # + compression, carbon handling, civils, ~50 MW grid connection (assumption)
    hub_fixed = hub_capex * (CRF + 0.04) + 5              # capital, maintenance, ~60 staff
    out["hub_capex"] = hub_capex
    out["hub_eur_mwh"] = hub_fixed * 1e6 / (HUB["hub_ch4_t"] * HHV)
    out["system_margin_eur_mwh"] = out["split_eur_mwh"] - out["spoke_cost_eur_mwh"] - out["hub_eur_mwh"]
    out["margin_if_buying_at_market"] = out["split_eur_mwh"] - out["market_eur_mwh"] - HUB["grid_eur_mwh"][0] - out["hub_eur_mwh"]
    # trucking: spokes collect locally; one giant Antwerp plant collects from all of Flanders
    sp = cost_per_tonne(HUB["spoke_t"])
    out["spoke_haul_km"] = sp["haul_km"]
    return out

def giant_antwerp(total_t=8.44e6, avg_road_km=75):
    trucks = total_t / 27
    return dict(t=total_t, truckloads_per_workday=trucks / 250, transport_meur=total_t * (avg_road_km * SIZE["eur_tkm"] + SIZE["eur_t_fixed"]) / 1e6,
                truck_co2_t=total_t * avg_road_km * 0.09 / 1000)

# ---------------------------------------------------------------- retrofit of an existing biogas plant (spoke conversion)
def retrofit(k="central", biogas_t_ch4=2_400):
    """Existing ~60,000 t farm digester with a CHP engine whose green-power certificates end. Add upgrading + injection."""
    e = ECON[k]
    mwh = biogas_t_ch4 * HHV
    cx = {"low": 3.5, "central": 2.75, "high": 2.0}[k]          # upgrading ~700 Nm3/h raw biogas + injection cabin
    upgrading_mwh_el = biogas_t_ch4 * 0.6                          # ~0.22 kWh per Nm3 raw biogas ~ 0.6 MWh per t CH4
    opex = upgrading_mwh_el * e["power"] / 1e6 + cx * 0.04
    gas_value = mwh * (37.7 if k != "high" else 37.7) / 1e6          # gas sold at 2025 TTF average, before certificates
    return dict(capex=cx, mwh=mwh, opex=opex, gas_value_meur=gas_value)

def r(x, n=0.1):
    return round(x / n) * n

if __name__ == "__main__":
    print(f"ECONOMICS, {REG['name']}, one {REG['facility_t']:,} t facility. EUR million per year. WACC {WACC:.0%}, {YEARS} years, CRF {CRF:.3f}\n")
    table = {}
    for site in SITES:
        res = {k: economics(site, k) for k in ECON}
        c = res["central"]
        print(SITES[site]["label"], f"| capex EUR {capex(site,'central')[1]:.1f}-{capex(site,'central')[2]:.1f}M")
        for lab, d in (("revenue", c["revenue"]), ("cost", c["cost"])):
            for item, v in d.items():
                if abs(v) > 0.001:
                    print(f"    {lab:7s} {item:48s} {v:6.2f}")
        for k, x in res.items():
            print(f"  {k:8s} revenue {x['R']:5.1f} | running costs {x['C']:5.1f} | EBITDA {x['ebitda']:5.1f} | capital charge {x['capital_charge']:4.1f}"
                  f" | profit {x['profit']:5.1f} | payback {x['payback']:5.1f} yr | max feedstock price EUR {x['max_feed_price']:6.1f}/t")
        cr = {k: economics(site, k, credits=CREDIT_PRICES[k]) for k in ECON}
        for k, x in cr.items():
            print(f"  +credits {k:8s} credits {x['K']:4.1f} | profit {x['profit']:5.1f} | payback {x['payback']:5.1f} yr | max feedstock price EUR {x['max_feed_price']:6.1f}/t")
        print()
        table[site] = dict(base={k: {kk: (vv if not isinstance(vv, dict) else vv) for kk, vv in x.items() if kk != "ledger"} for k, x in res.items()},
                           credits={k: {kk: vv for kk, vv in x.items() if kk != "ledger"} for k, x in cr.items()})
    print("BIOCHAR ADD-ON (optional): ", {k: {kk: round(vv, 2) for kk, vv in biochar_addon(k).items()} for k in ECON})
    print("\nFACILITY SIZE (port site, central): cost per tonne of feed, excl. feedstock and product revenue")
    for sz in (30_000, 60_000, 100_000, 150_000, 200_000, 300_000, 400_000, 600_000, 800_000):
        c = cost_per_tonne(sz); d = cost_per_tonne(sz, density=100)
        print(f"  {sz:>8,} t | plant EUR {c['plant']:5.1f}/t | transport EUR {c['transport']:5.1f}/t (avg haul {c['haul_km']:4.1f} km) | total EUR {c['total']:5.1f}/t"
              f" | sparse feed (100 t/km2): haul {d['haul_km']:4.1f} km, total EUR {d['total']:5.1f}/t | truckloads/workday {sz/27/250:4.0f}")
    for k in ECON:
        h = hub_and_spoke(k)
        print(f"\nHUB-AND-SPOKE ({k}): {h['n_spokes']:.0f} spokes of {HUB['spoke_t']:,} t feed one hub of {HUB['hub_ch4_t']:,} t CH4;"
              f" split value EUR {h['split_eur_mwh']:.0f}/MWh vs spoke biomethane cost + grid EUR {h['spoke_cost_eur_mwh']:.0f}/MWh"
              f" - hub EUR {h['hub_eur_mwh']:.0f}/MWh -> system margin EUR {h['system_margin_eur_mwh']:.0f}/MWh (if hub buys at 2025 manure market price: {h['margin_if_buying_at_market']:.0f}); manure biomethane market value (2025) EUR {h['market_eur_mwh']:.0f}/MWh;"
              f" hub power {h['hub_power_gwh']:.0f} GWh; spoke haul {h['spoke_haul_km']:.1f} km")
    g = giant_antwerp()
    print(f"\nONE GIANT ANTWERP PLANT: {g['truckloads_per_workday']:,.0f} truckloads per working day, transport EUR {g['transport_meur']:.0f}M/yr, trucks {g['truck_co2_t']:,.0f} t CO2/yr")



# ---------------------------------------------------------------- levers: what makes a facility pay (central case)
LEVERS = [
    ("Gate fee EUR 15/t from farmers", dict(feed=-15)),
    ("Hydrogen EUR 4.70/kg (buyer saves EU carbon permits)", dict(h2=4.7)),
    ("Power EUR 80/MWh via a wind/solar contract", dict(power=80)),
    ("BioCCS removal credits EUR 200/t (port)", dict(credits=dict(bioccs=200, solid_c=0))),
]
def with_levers(site, picks, solid_c=0):
    import copy
    base = copy.deepcopy(ECON["central"]); feed = 0; cred = None
    for _, d in picks:
        for k, v in d.items():
            if k == "feed": feed = v
            elif k == "credits": cred = dict(v)
            else: ECON["central"][k] = v
    if solid_c:
        cred = dict(cred or dict(bioccs=0), solid_c=solid_c)
    try:
        return economics(site, "central", feed_price=feed, credits=cred)
    finally:
        ECON["central"] = base

def per_tonne_removed(site="port"):
    x = economics(site, "central"); L = x["ledger"]
    full_cost = x["C"] + x["capital_charge"]
    return dict(revenue_per_t=x["R"] * 1e6 / L["R"], share_covered=x["R"] / full_cost,
                gap_per_t=-x["profit"] * 1e6 / L["R"], gap_per_net_t=-x["profit"] * 1e6 / (L["R"] - L["E"]))

if __name__ == "__main__":
    print("\nLEVERS (central case, profit after the 8% capital charge, EUR M/yr | payback)")
    for site in SITES:
        b = economics(site, "central")
        row = [f"base {b['profit']:5.1f}"]
        for lab, d in LEVERS:
            x = with_levers(site, [(lab, d)]); row.append(f"{lab.split(' ')[0]} {x['profit']-b['profit']:+4.1f}")
        a = with_levers(site, LEVERS); s = with_levers(site, LEVERS, solid_c=135)
        print(f"  {site:5s} " + " | ".join(row) + f" | all four {a['profit']:4.1f} ({a['payback']:.1f} yr) | + solid-C credit {s['profit']:4.1f} ({s['payback']:.1f} yr)")
    print("PER TONNE REMOVED (port, central):", {k: round(v, 2) for k, v in per_tonne_removed().items()})
