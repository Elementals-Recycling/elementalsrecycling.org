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
from ledger import FLANDERS, CASES, SITES, STREAMS, ledger, region, gas, available_t, CB_CARBON   # noqa: E402

REG = FLANDERS
WACC, YEARS = 0.08, 20
CRF = WACC / (1 - (1 + WACC) ** -YEARS)          # capital recovery factor, ~0.102
SLUDGE_T = 0                                      # optional sludge line (10,000 t when installed); not in the standard ERF since Dec 2026

# ---------------------------------------------------------------- capital (EUR million, low-high, Class 5)
# Reference costs are for the blueprint plant: 200,000 t feed, 20 million m3 biogas, 8,000 t CH4, ~6 MW.
# Each module scales with its own driver to the power given (economies of scale).
CAPEX = {
    "core": {   # every site: (low, high, driver, exponent)
        "Anaerobic digesters (x4)": (18.0, 24.0, "biogas", 0.75),   # sized by gas (organic load); x dry-feed factor below
        "Civil works, buffer ponds, battery": (6.0, 10.0, "feed", 0.75),
        "Mechanical separation and membranes (UF/RO)": (4.5, 7.0, "feed", 0.75),
        "Biogas cleaning and upgrading": (2.5, 4.5, "biogas", 0.70),
        "Plasma torch array": (6.0, 9.0, "ch4", 0.90),
        "Grid connection and substation": (1.0, 3.0, "power", 0.50),
    },
    "pipeline": {"Hydrogen compressor and pipeline connection": (0.5, 1.5, "ch4", 0.60)},
    "urea": {"Nitrogen unit (PSA)": (0.9, 1.6, "ch4", 0.70), "Haber-Bosch loop": (7.2, 11.0, "ch4", 0.70),
             "Urea reactor and granulator": (14.0, 17.8, "ch4", 0.70)},
    "storage": {"CO2 drying, compression, liquefaction and buffer tanks": (3.0, 6.0, "co2", 0.70)},
    "use": {"CO2 compression and line to greenhouses": (1.0, 2.0, "co2", 0.60)},
}
REF = dict(feed=200_000, biogas=20e6, ch4=8_000, power=41.0, co2=17_800)
def capex_modules(site, L=None, feed_t=None, dry_factor=1.0):
    s = SITES[site]
    mods = dict(CAPEX["core"])
    mods.update(CAPEX["pipeline"] if s["h2"] == "pipeline" else CAPEX["urea"])
    if s["co2"] in ("storage", "use"):
        mods.update(CAPEX[s["co2"]])
    if L is None:
        return {k: (v[0], v[1]) for k, v in mods.items()}
    drv = dict(feed=feed_t / REF["feed"], biogas=L["biogas_m3"] / REF["biogas"], ch4=L["ch4_t"] / REF["ch4"],
               power=L["gwh"] / REF["power"], co2=L["co2_t"] / REF["co2"])
    out = {k: (v[0] * drv[v[2]] ** v[3], v[1] * drv[v[2]] ** v[3]) for k, v in mods.items()}
    d = "Anaerobic digesters (x4)"; out[d] = (out[d][0] * dry_factor, out[d][1] * dry_factor)   # dry/plug-flow premium (ASSUMPTION)
    return out
def capex(site, k, L=None, feed_t=None):
    if L is None:
        reg = REG if feed_t is None else region(REG, feed_t)
        L = ledger(reg, CASES[k], site); feed_t = reg["facility_t"]
    m = capex_modules(site, L, feed_t, CASES[k]["dry_factor"])
    lo = sum(v[0] for v in m.values()); hi = sum(v[1] for v in m.values())
    return {"low": hi, "central": (lo + hi) / 2, "high": lo}[k], lo, hi   # "low" case = expensive plant

# ---------------------------------------------------------------- prices and running costs
ECON = {
    "low": dict(h2=3.0, cb=400, cb_dur=400, urea=550, power=130, co2_ts=150, co2_sale=0, sludge_fee=70, sludge_out=0.7,
                urea_premium=0, minor=0.2, digestate=-25, grid_gas=110, fte=45, maint=0.04, consumables=1.2),
    "central": dict(h2=4.0, cb=950, cb_dur=950, urea=620, power=100, co2_ts=125, co2_sale=20, sludge_fee=100, sludge_out=0.5,
                    urea_premium=0, minor=0.5, digestate=-15, grid_gas=100, fte=35, maint=0.03, consumables=0.8),
    "high": dict(h2=5.5, cb=1200, cb_dur=1200, urea=700, power=75, co2_ts=100, co2_sale=40, sludge_fee=120, sludge_out=0.3,
                 urea_premium=0, minor=0.8, digestate=-5, grid_gas=90, fte=28, maint=0.025, consumables=0.5),
}
# ---------------------------------------------------------------- long-run prices (Dec 29, 2026)
# Hydrogen and urea are both made from natural gas today, so their prices follow the gas price. One gas price per
# case therefore sets both, instead of whatever the market showed in the month the model was written:
#   low 35  = about the 2025 average (TTF EUR 37.7/MWh, ACER)
#   central 55 = about what the market asked in December 2026 for gas delivered in summer 2027 (EUR 57, top agrar)
#   high 80 = early December 2026, during the gas crisis
GAS = dict(low=35, central=55, high=80)
# The latest gas price: a marker beside the long-run setting, never the basis of the model. Updated by tools/set_gas_today.py.
GAS_TODAY = 64
GAS_TODAY_DATE = "30 December 2026"
GAS_TODAY_SOURCE = ("Investing.com", "https://www.investing.com/news/commodities-news/european-gas-edges-lower-near-4month-lows-yet-caps-best-year-since-2021-5107274")
def h2_price(gas):      # EUR/kg grey hydrogen: a little over 2 at gas 30-40 (ACER), about 5 at gas 80
    return round(gas / 16, 1)
def urea_price(gas):    # EUR/t: about 430 with gas near 38 (2025, Argus) and about 640 with gas near 80 (Nov 2026, UkrAgroConsult)
    return round((240 + 5 * gas) / 5) * 5
for _k, _g in GAS.items():
    ECON[_k].update(gas=_g, h2=h2_price(_g), urea=urea_price(_g))
ETS_SHARE = 0.7         # EUR/kg: about 9 kg CO2 of EU permits saved per kg of grey hydrogen replaced, at ~EUR 80/t
STRIP = dict(low=8.0, central=5.8, high=4.0)   # EUR per t digestate for side-stream ammonia stripping (central: Brienza et al. 2021, full scale)

SOURCES = {
    "h2": "Grey hydrogen costs about EUR 4.5-5/kg with gas near EUR 80/MWh (early Dec 2026) and a little over EUR 2/kg at EUR 30-40 gas (ACER). A 20-year plant should not bank on today's gas spike: central EUR 4/kg. A refinery replacing grey hydrogen also avoids ~9 kg CO2/kg under the EU ETS (~EUR 0.7/kg at EUR 80/t).",
    "cb": "N550 carbon black averaged ~EUR 0.93/kg FOB in Europe in Q1 2026 (Procurement Resource). Low case: plasma carbon only sells as low-grade filler (~EUR 400/t).",
    "urea": "European urea EUR 605-745/t in early November 2026 (UkrAgroConsult).",
    "power": "Belgian day-ahead averaged EUR 82.6/MWh in 2025 (Electricity Maps); central all-in EUR 100/MWh incl. grid fees for a ~6 MW high-voltage connection; high case = a renewable PPA at ~EUR 75.",
    "co2_ts": "North Sea CO2 transport and storage could cost EUR 100-150/t (Table.Media, Feb 2026, on new forecasts).",
    "fte": "24/7 operation in shifts: 28-45 people at EUR 80,000 all-in.",
    "digestate": "EUR per tonne of pressed solid digestate (negative = the ERF pays). A Dutch pig farmer pays ~EUR 17/t to export hygienised thick fraction (Varkensbedrijf); the ERF's P-rich solids face the same market.",
    "grid_gas": "Certified manure biomethane drawn from the grid, EUR/MWh: ACER put TTF + manure GO at EUR 103/MWh in 2025; Dutch unsubsidised manure GOs alone reached EUR 124/MWh in March 2026 (Platts).",
}
STAFF_COST = 0.08    # EUR M per FTE
HHV = 15.4           # MWh per t CH4

FILLER = dict(low=150, central=400, high=600)   # EUR/t: low-grade filler price for carbon in concrete/asphalt/soil (paper: ~EUR 400)


class filler_prices:
    """Context manager: price the durable half of the carbon at FILLER instead of the carbon black price."""
    def __enter__(self):
        self.old = {k: ECON[k]["cb_dur"] for k in ECON}
        for k in ECON: ECON[k]["cb_dur"] = FILLER[k]
    def __exit__(self, *a):
        for k, v in self.old.items(): ECON[k]["cb_dur"] = v


def economics(site, k, feed_price=0.0, credits=None, capex_override=None, feed_t=None, reg=None):
    """One facility, one year, EUR million. credits: dict of EUR/t per credit type, or None for the base case.
    feed_t: facility size in tonnes of wet feed per year (default: REG facility_t).
    feed_price: EXTRA EUR per tonne on top of each stream's own price (negative = extra gate fee).
    reg: a region dict (e.g. with a gas_feed) instead of REG."""
    e, f = ECON[k], CASES[k]
    reg = reg or REG
    if feed_t is not None: reg = region(reg, feed_t)
    T = reg["facility_t"]; x = T / 200_000
    clean_t = T - SLUDGE_T
    L = ledger(reg, f, site)
    s = SITES[site]
    cx = capex_override if capex_override is not None else capex(site, k, L, T)[0]
    cb_sold = L["c_t"] * (1 - f["cb_internal_loss"]) / CB_CARBON   # t of carbon black product (97% carbon), not t of carbon
    co2_stored = L["removal"]["Biogenic CO2 to geological storage"]
    co2_used = L["co2_t"] * 0.9 if s["co2"] == "use" else 0
    rev = {
        "Hydrogen": L["h2_t"] * e["h2"] / 1000 if s["h2"] == "pipeline" else 0,
        "Urea": L["urea_t"] * (e["urea"] + e.get("urea_premium", 0)) / 1e6,   # premium: buyers paying extra for green urea (setting, default 0)
        # cb_dur: price for the carbon sold into durable uses (concrete, asphalt, soil). Main case = carbon black price;
        # FILLER below is the cautious case where that half only fetches filler prices.
        "Carbon black": cb_sold * ((1 - f["cb_durable"]) * e["cb"] + f["cb_durable"] * e["cb_dur"]) / 1e6,
        "Sludge gate fees": SLUDGE_T * e["sludge_fee"] / 1e6,
        "CO2 to greenhouses": co2_used * e["co2_sale"] / 1e6,
        "Liquid fertiliser and other minor sales": e["minor"] * x,
        "Feedstock gate fees": max(0, -(L["feed"]["price"] + feed_price)) * clean_t / 1e6,
    }
    cost = {
        f"Electricity ({L['gwh']:.0f} GWh)": L["gwh"] * e["power"] / 1000,
        "Staff": e["fte"] * x ** 0.5 * STAFF_COST,
        "Maintenance, insurance, overheads": cx * (e["maint"] + 0.01),
        "Membranes, chemicals, plasma consumables, lab": e["consumables"] * x ** 0.7,
        "CO2 transport and storage": L["co2_free"] * e["co2_ts"] / 1e6 if s["co2"] == "storage" else 0,  # pay per tonne shipped (Dec 29 fix: was stored/0.9, wrong in the low and high cases)
        "Solid digestate out (export or composting)": -L["solids_t"] * e["digestate"] / 1e6,
        "Off-site incineration of sludge solids": e["sludge_out"] * SLUDGE_T / 10_000,
        "Feedstock bought from farmers": max(0, L["feed"]["price"] + feed_price) * clean_t / 1e6,
        "Gas drawn from the grid": L["grid_ch4"] * HHV * e["grid_gas"] / 1e6,
        # Dec 29: the nitrogen-rich dry feed needs ammonia control to digest at all (ledger.py, feed N); stripping is costed here,
        # its ammonium sulphate is given away (no revenue counted)
        "Ammonia stripping": (T - L["own_ch4"] - L["co2_t"]) * STRIP[k] / 1e6 if e.get("strip", True) else 0,
    }
    cred = {}
    if credits:
        cond_emis = (L["co2_free"] * 0.12 / 1000) * f["grid_g"] if s["co2"] == "storage" else 0   # CRCF nets the activity's own emissions
        cred = {
            "BioCCS removal credits (EU CRCF)": max(0, co2_stored - cond_emis) * credits.get("bioccs", 0) / 1e6,
            "Solid carbon in durable uses (no methodology yet)": L["removal"]["Carbon black in durable uses"] * credits.get("solid_c", 0) / 1e6,
        }
        mrv = 0.1 + 0.10 * sum(cred.values())          # verification, registry fees, buffer pool
        cred["Verification, registry and buffer (minus)"] = -mrv if sum(cred.values()) else 0
    R, C, K = sum(rev.values()), sum(cost.values()), sum(cred.values())
    ebitda = R + K - C
    profit = ebitda - cx * CRF
    hk = haul(T)
    transport = T * hk["eur_t"] / 1e6                     # paid by farmers today; a system cost all the same
    return dict(site=site, case=k, feed_t=T, capex=cx, revenue=rev, cost=cost, credits=cred, R=R, C=C, K=K, ebitda=ebitda,
                capital_charge=cx * CRF, profit=profit, payback=cx / ebitda if ebitda > 0 else float("inf"),
                max_feed_price=feed_price + profit * 1e6 / clean_t, gwh=L["gwh"], ledger=L,
                transport=transport, haul_km=hk["km"], system_profit=profit - transport)

CREDIT_PRICES = {   # EUR per tonne CO2
    "low": dict(bioccs=100, solid_c=0),
    "central": dict(bioccs=200, solid_c=0),
    "high": dict(bioccs=350, solid_c=135),
}

# ---------------------------------------------------------------- optional add-on: pyrolysis of the solid digestate
def biochar_addon(k, feed_t=None):
    """Extra cash flow of adding a dryer + pyrolysis to one facility (EUR M/yr). Heat gap closed by a heat pump (COP 2.5).
    Per 200,000 t of feed: ~30,000 t pressed solids, ~3,360 t biochar, drying 18.6 GWh, pyrolysis-gas heat 7.6 GWh (first-edition estimate)."""
    e = ECON[k]
    T = feed_t or REG["facility_t"]; x = T / 200_000
    L = ledger(region(REG, T), CASES[k], "port")
    biochar_t = {"low": 3_300, "central": 3_360, "high": 3_500}[k] * x
    price = {"low": 150, "central": 300, "high": 400}[k]
    credit = {"low": 0, "central": 135, "high": 200}[k]          # Puro.earth biochar index ~EUR 135 (Aug 2026)
    removal = biochar_t * {"low": 0.30, "central": 0.38, "high": 0.50}[k] * {"low": 0.65, "central": 0.80, "high": 0.89}[k] * 44.01 / 12.011
    cx = {"low": 4.4 + 3.0, "central": (1.9 + 4.4) / 2 + 2.25, "high": 1.9 + 1.5}[k] * x ** 0.75   # pyrolysis + belt dryer
    drying = {"low": 26.5, "central": 18.6, "high": 12.6}[k] * x
    pyro_heat = {"low": 6.3, "central": 7.6, "high": 9.0}[k] * x
    spare = L["plasma_heat_gwh"] - L["digester_gwh"]               # negative = the digesters already need a top-up
    heat_gap = max(0, drying - pyro_heat - max(0, spare))
    treated_t = min(L["solids_t"], 30_000 * x)                    # pressed solids the dryer takes (first-edition sizing)
    # only the solids that are dried and charred no longer need exporting (Dec 25 fix: was all solid digestate)
    yearly = (biochar_t * price + removal * credit) / 1e6 + (treated_t - biochar_t) * (-e["digestate"]) / 1e6 \
        - heat_gap / 2.5 * e["power"] / 1000 - cx * (e["maint"] + 0.02) - 4 * STAFF_COST
    return dict(capex=cx, yearly=yearly, net=yearly - cx * CRF, removal=removal, biochar_t=biochar_t,
                drying=drying, heat_gap=heat_gap, treated_t=treated_t, sales=biochar_t * price / 1e6, credits=removal * credit / 1e6)

# ---------------------------------------------------------------- facility size (per region)
SIZE = dict(density_t_km2=available_t() / FLANDERS["area_km2"],   # ERF feed per km2 per year (Flanders ~2.5 Mt / 13,625 km2)
            road_factor=1.3, eur_tkm=0.15, eur_t_fixed=2.5, scale_exp_core=0.75, scale_exp_plasma=0.90, staff_exp=0.5,
            return_share=0.7)   # solid digestate and liquid fertiliser trucked back out, per tonne in (dry feed: ~70% of the mass returns)
def haul(size_t, s=SIZE, density=None):
    radius = math.sqrt(size_t / (math.pi * (density or s["density_t_km2"])))
    km = 2 / 3 * radius * s["road_factor"]
    return dict(km=km, eur_t=(s["eur_tkm"] * km + s["eur_t_fixed"]) * (1 + s["return_share"]))

def size_curve(site="port", k="central", sizes=None, **kw):
    sizes = sizes or [50_000, 100_000, 150_000, 200_000, 250_000, 300_000, 400_000, 500_000, 600_000, 800_000, 1_000_000]
    out = []
    for T in sizes:
        x = economics(site, k, feed_t=T, **kw)
        out.append(dict(T=T, profit=x["profit"], system=x["system_profit"], per_t=x["system_profit"] * 1e6 / T,
                        capex=x["capex"], ch4=x["ledger"]["ch4_t"], km=x["haul_km"], trucks=T / 27 / 250,
                        payback=x["payback"], transport=x["transport"]))
    return out

# ---------------------------------------------------------------- hub-and-spoke: move gas, not manure
HUB = dict(spoke_t=60_000,             # typical large Flemish farm digester scale
           ch4_per_t=gas(REG, CASES["central"])[1] / REG["facility_t"],
           grid_eur_mwh=(1.5, 3.0),     # injection + transmission exit + balancing (assumption, to verify with Fluvius/Fluxys)
           injection_capex=(1.0, 1.5),  # injection cabin + connection per spoke (Fluxys pays 50% of a transmission injection station)
           biomethane_cost=(61, 80),    # EUR/MWh production cost: ACER 2025 average 61; Ifri June 2026: 75-80 average
           go_manure_2025=103 - 37.7,   # ACER: TTF + manure GO 103 vs TTF 37.7 EUR/MWh in 2025 (DK/NL/DE markets)
           hub_ch4_t=100_000)           # one Antwerp hub = 12.5 standard facilities' methane
def split_value_per_mwh(k):
    e = ECON[k]
    return split_value_t(e["h2"], (e["cb"] + e["cb_dur"]) / 2, e["power"]) / HHV

def split_value_t(h2_eur_kg, cb_eur_t, power_eur_mwh, compress=True, cb_loss=0.05):
    """EUR per tonne of methane split, before capital and staff: 251 kg hydrogen, carbon black product
    (749 kg carbon, minus the share used in the plant's own filters, at 97% carbon) minus torch (and compression) power."""
    h2 = 4.032 / 16.043 * 1000; cb = 12.011 / 16.043 * (1 - cb_loss) / CB_CARBON
    return h2 * h2_eur_kg + cb * cb_eur_t - h2 * (12 + (3 if compress else 0)) / 1000 * power_eur_mwh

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
    out["spoke_haul_km"] = haul(HUB["spoke_t"])["km"]
    return out

def giant_antwerp(total_t=None, avg_road_km=75):
    total_t = total_t or available_t()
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

# ---------------------------------------------------------------- levers: what makes a facility pay (central case)
LEVERS = [
    ("Gate fee EUR 15/t more on all feed", dict(feed=-15)),
    ("Hydrogen price shares the buyer's saved EU carbon permits", dict(h2=round(ECON["central"]["h2"] + ETS_SHARE, 2))),
    ("Power EUR 80/MWh via a wind/solar contract", dict(power=80)),
    ("BioCCS removal credits EUR 200/t (port)", dict(credits=dict(bioccs=200, solid_c=0))),
]
def with_levers(site, picks, solid_c=0, feed_t=None):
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
        return economics(site, "central", feed_price=feed, credits=cred, feed_t=feed_t)
    finally:
        ECON["central"] = base

def with_gas(site, gas, **kw):
    """Central case with hydrogen and urea at the prices that go with another gas price."""
    return with_levers(site, [("gas", dict(h2=h2_price(gas), urea=urea_price(gas)))], **kw)

def breakeven(site, what):
    """Price at which a site just earns its 8% return, central case: 'gas' (EUR/MWh, moves hydrogen and urea), 'cb' (EUR/t carbon black)."""
    lo, hi = (0.0, 400.0) if what == "gas" else (0.0, 5000.0)
    f = (lambda x: with_gas(site, x)["profit"]) if what == "gas" else (lambda x: with_levers(site, [("cb", dict(cb=x, cb_dur=x))])["profit"])
    for _ in range(50):
        mid = (lo + hi) / 2
        if f(mid) < 0: lo = mid
        else: hi = mid
    return hi

def per_tonne_removed(site="port"):
    x = economics(site, "central"); L = x["ledger"]
    full_cost = x["C"] + x["capital_charge"]
    return dict(revenue_per_t=x["R"] * 1e6 / L["R"], share_covered=x["R"] / full_cost,
                gap_per_t=-x["profit"] * 1e6 / L["R"], gap_per_net_t=-x["profit"] * 1e6 / (L["R"] - L["E"]))

if __name__ == "__main__":
    print(f"ECONOMICS, {REG['name']}. EUR million per year. WACC {WACC:.0%}, {YEARS} years, CRF {CRF:.3f}\n")
    print("FACILITY SIZE (central; profit after the 8% capital charge; system = minus feedstock trucking)")
    for site in SITES:
        print(" ", SITES[site]["label"])
        for c in size_curve(site):
            print(f"    {c['T']:>9,} t | CH4 {c['ch4']:6,.0f} t | capex {c['capex']:5.1f} | profit {c['profit']:6.1f} | trucking {c['transport']:4.1f} ({c['km']:4.1f} km)"
                  f" | system {c['system']:6.1f} = EUR {c['per_t']:6.1f}/t feed | payback {c['payback']:5.1f} | trucks/day {c['trucks']:4.0f}")
    print("\nLEVERS at the standard size (profit after the 8% capital charge)")
    for site in SITES:
        a = with_levers(site, LEVERS); print(f"  {site:5s} base {economics(site,'central')['profit']:5.1f} | all four {a['profit']:5.1f} ({a['payback']:.1f} yr)")
    print("PER TONNE REMOVED (port):", {k: round(v, 2) for k, v in per_tonne_removed().items()})
