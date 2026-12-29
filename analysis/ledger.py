#!/usr/bin/env python3
"""Elementals Recycling: carbon ledger for one facility and for a regional network.

Every figure is derived here from the settings below. Three boxes are kept apart and never mixed:
  REMOVAL  carbon taken from the air (by plants) and stored for centuries or longer
  AVOIDED  fossil emissions that no longer happen because a product replaces a fossil one,
           or manure methane that no longer escapes from storage
  EMITTED  greenhouse gas the facility itself causes (electricity, methane losses, transport)
Net climate benefit = REMOVAL + AVOIDED - EMITTED. Only REMOVAL can ever back removal credits.
Feed (Dec 2026 rebuild): a SOLIDS feed per stream (STREAMS) digested on site, and an optional GAS feed drawn
from the grid (FLANDERS["gas_feed"]); only the certified biogenic share of grid gas can count as removal.

Base design (Dec 2026): no pyrolysis/biochar. The solid digestate leaves as soil improver and is not
booked as removal (its carbon is not stable enough to count). Biochar is an optional add-on, see economics.py biochar_addon().

Units: tonnes CO2-equivalent per year, GWP100 from IPCC AR5 (CH4 = 28), as used in EU and Belgian
inventory reporting. Run: python3 analysis/ledger.py
"""
CO2_PER_C = 44.01 / 12.011
CB_CARBON = 0.97   # t C per t carbon black: cautious end ("97% or higher", US 12,528,698; 99.4% measured for microwave-plasma methane carbon); Phase 1 measures it
GWP_CH4 = 28

# ---------------------------------------------------------------- feed streams (Dec 2026 rebuild)
# The ERF takes DRY, gas-rich feed (Tier 2 of the standard system): thick fractions of separated slurry,
# solid cattle manure, poultry manure, fine green waste and roadside grass. Whole slurry is digested at the
# farms (Tier 1) and reaches the ERF as GAS through the grid or a gathering line: see GAS_FEED below.
# Per tonne of fresh matter: dm/om = kg dry matter / organic matter; b0 = m3 CH4 per kg OM (low, central, high);
# n = kg N; p2o5 = kg P2O5; avail = Mt per year in Flanders (low, central, high);
# price = EUR per t paid BY the ERF (negative = gate fee received by the ERF), (low, central, high) where
# "low" is the case that is worse for the plant. Sources in STREAM_SOURCES; ASSUMPTION = no source yet.
STREAMS = {
    "pig_thick": dict(label="Pig slurry, thick fraction", dm=343, om=241, b0=(0.16, 0.20, 0.25), n=7.5, p2o5=18,
                      manure=True, avail=(0.45, 0.56, 0.70), price=(20, 0, -15)),
    "cattle_thick": dict(label="Cattle slurry, thick fraction", dm=274, om=224, b0=(0.13, 0.16, 0.20), n=5.0, p2o5=4,
                         manure=True, avail=(0.30, 0.60, 1.00), price=(5, 0, -5)),
    "cattle_solid": dict(label="Solid cattle manure (with straw)", dm=254, om=190, b0=(0.18, 0.22, 0.25), n=7.1, p2o5=2.9,
                         manure=True, avail=(0.20, 0.40, 0.60), price=(5, 3.5, 0)),
    "poultry": dict(label="Poultry manure", dm=650, om=455, b0=(0.20, 0.25, 0.30), n=44.5, p2o5=20,
                    manure=True, avail=(0.30, 0.34, 0.36), price=(5, 0, -5)),
    "green": dict(label="Fine green waste (woody part stays with composters)", dm=450, om=270, b0=(0.15, 0.20, 0.24), n=5.0, p2o5=2,
                  manure=False, avail=(0.45, 0.56, 0.65), price=(0, -15, -25)),
    "roadside": dict(label="Roadside grass", dm=300, om=240, b0=(0.15, 0.20, 0.22), n=5.0, p2o5=2,
                     manure=False, avail=(0.08, 0.09, 0.105), price=(0, -12, -20)),
    # option, not in the Flemish mix (availability 0): catch crops / grass grown in the same year, bought from farmers
    "catch_crop": dict(label="Catch crops or grass (option)", dm=200, om=180, b0=(0.25, 0.30, 0.33), n=5.0, p2o5=2,
                       manure=False, avail=(0.0, 0.0, 0.0), price=(40, 30, 20)),
}
STREAM_SOURCES = {
    "pig_thick": "DM/OM: BDB Mestwegwijzer 2024. N: VLM standard value for solid pig manure (7.5 kg/t). P2O5 18 kg/t for centrifuge thick fraction (Pig Business). "
                 "CH4: pressed fibre 161 L/kg VS (Asam et al. 2011); higher for fresh material. Availability: VLM 2023 manure N, 95% collectable, 40-60% of OM in the thick fraction. "
                 "Price: Dutch farmer pays ~EUR 17/t to export hygienised thick fraction (Varkensbedrijf); Cooperl (France) pays farmers EUR 20/t for fresh solids (Boerderij).",
    "cattle_thick": "DM/OM: BDB 2024. N: ASSUMPTION. P2O5 4 kg/t after screw press (Pig Business). Availability: ASSUMPTION, about half of the 1.4 Mt potential if every farm separated.",
    "cattle_solid": "DM/OM: BDB 2024; N 7.1 and P2O5 2.9 kg/t: VLM standard values. CH4: KTBL-type 450 L biogas/kg oDM for solid manure. "
                    "Price: Danish plants pay ~EUR 3.5/t for solid manure. Availability: ASSUMPTION.",
    "poultry": "65% DM (WUR); OM 70% of DM: ASSUMPTION; N 44.5 kg/t from the Dutch 2024 ratio. Availability: VLM 2023 (13% of manure N). High N limits its share in a digester.",
    "green": "Fine green waste ~0.56 Mt (OVAM), woody ~23% stays with composting. DM/OM and CH4: ASSUMPTION. "
             "Price: municipalities pay composters EUR 30/t for mixed green waste (IVAREM 2024 tariff); ERF charges about half.",
    "catch_crop": "Option only. DM/OM, yield and price: ASSUMPTION (grass silage range). No dedicated energy crops.",
    "roadside": "80-105 kt/yr (OVAM monitoring). CH4 222 L/kg VS (Price-Allison et al. 2020). Price: IVAREM 2024 EUR 24/t for roadside grass; ERF charges about half.",
}

# ---------------------------------------------------------------- regional settings: Flanders
# A new region is added by copying this block and changing the values.
FLANDERS = dict(
    name="Flanders",
    facility_t=400_000,          # standard facility (Dec 2026): most economical practical size, see economics.py size_curve
    region_emissions_t=66.4e6,   # Flemish Region 2024, Statistiek Vlaanderen
    area_km2=13_625,
    # feed mix of one ERF = the regional mix of the streams (shares of wet tonnage), from the central availability
    streams=None,                # filled below from STREAMS
    ch4_share=0.55,              # methane share of the biogas (rest CO2)
    digester_kwh_per_t=40.5,     # heat to warm the feed (blueprint central: 8.1 GWh per 200,000 t)
    ammonium_share=0.65,         # share of digestate N present as ammonium after digestion (to verify in the pilot)
    strip_recovery=0.57,         # ammonium recovered by side-stream stripping (Brienza et al. 2021, full scale)
    # GAS FEED (research decision, Dec 2026; NOT in the central case): the ERF overbuilds its torches and draws gas
    # from the grid to keep them running. Only the certified biogenic share can count as removal.
    gas_feed=dict(ch4_t=0.0, certified=1.0),
)
_tot = sum(v["avail"][1] for v in STREAMS.values())
FLANDERS["streams"] = {k: v["avail"][1] / _tot for k, v in STREAMS.items() if v["avail"][1] > 0}
# Tier 1 (farm or cluster digesters on WHOLE manure, gas to the ERF by grid or gathering line): methane potential of
# all collectable Flemish manure digested whole, t CH4/yr (low, central, high). Method: VLM 2023 manure N (122.5 million kg),
# BDB 2024 compositions, collectable shares and CH4 per kg OM as in elementals/paper/feedstock-research.md (assumptions marked there).
MANURE_WHOLE_CH4 = (92e3, 161e3, 244e3)
STANDARD_T = 200_000             # the original example size; economics.py finds the most economical size

def region(base=FLANDERS, size_t=None, **over):
    reg = dict(base, **over)
    if size_t: reg["facility_t"] = size_t
    return reg

def available_t(reg=FLANDERS, k="central"):
    """Tonnes of ERF feed available in the region per year (sum of the streams in the mix)."""
    i = {"low": 0, "central": 1, "high": 2}[k]
    return sum(STREAMS[s]["avail"][i] * 1e6 for s in reg["streams"])

def feed_props(reg, f):
    """Per tonne of the mix: dm, om, m3 CH4, kg N, kg P2O5, manure share, ERF price (EUR/t)."""
    i = f["i"]; out = dict(dm=0, om=0, ch4_m3=0, n=0, p2o5=0, manure=0, price=0)
    for k, sh in reg["streams"].items():
        st = STREAMS[k]
        out["dm"] += sh * st["dm"]; out["om"] += sh * st["om"]; out["ch4_m3"] += sh * st["om"] * st["b0"][i]
        out["n"] += sh * st["n"]; out["p2o5"] += sh * st["p2o5"]; out["manure"] += sh * st["manure"]; out["price"] += sh * st["price"][i]
    return out

def gas(reg, f):
    """Biogas from the ERF's own digesters: m3 per year, t CH4, t CO2."""
    fp = feed_props(reg, f)
    ch4_m3 = reg["facility_t"] * fp["ch4_m3"]
    m3 = ch4_m3 / reg["ch4_share"]
    ch4 = ch4_m3 * 0.7168 / 1000
    co2 = m3 * (1 - reg["ch4_share"]) * 1.977 / 1000
    return m3, ch4, co2

# ---------------------------------------------------------------- uncertain factors: low / central / high
# "low" = every factor at the end that makes the ledger look worse; "high" = the opposite.
CASES = {
    "low": dict(
        cb_internal_loss=0.15,                                  # carbon black burned in filter regeneration / vitrification
        cb_durable=0.5,                                         # share of sold carbon black in durable, non-burned uses
        cb_fossil_t=1.9,                                        # t CO2 per t furnace carbon black avoided (LBNL low end)
        cb_eol_burn=0.33,                                       # share of replaced fossil black burned at end of life (ETRMA: tyres to energy recovery, 2018)
        h2_grey_kg=10.0,                                        # kg CO2e per kg grey hydrogen (IEA: 10-12)
        urea_fossil_t=1.2,                                      # t CO2e per t fossil urea, incl. CO2 bound in it
        manure_ch4_kg=0.4,                                      # kg CH4 per t manure no longer emitted in storage
        plant_ch4_loss=0.025,                                   # share of methane lost from digesters, upgrading, storage
        ccs_net=0.85,                                           # stored share of the biogenic CO2 after chain losses
        grid_g=300,                                             # g CO2e per kWh: marginal gas-fired power
        i=0, dry_factor=1.4, upstream_leak=0.02,                # stream index; dry/plug-flow digester premium; fossil gas upstream leak
        heat_factor=1.7,                                        # tough heat case: thermophilic
        other_gwh=11, haul_km=40),
    "central": dict(
        cb_internal_loss=0.05, cb_durable=0.5, cb_fossil_t=3.3,  # TNO: Cabot Rotterdam ~3.3 t CO2/t
        cb_eol_burn=0.44,                                        # ETRMA 2017: 1.18 Mt energy recovery + 0.33 Mt cement kilns of 3.4 Mt
        h2_grey_kg=11.0, urea_fossil_t=1.5,                      # CBAM default values for urea ~1.5-1.6
        manure_ch4_kg=1.4,                                       # per t of manure solids delivered fresh instead of stored (conservative)
        plant_ch4_loss=0.01, ccs_net=0.90,
        grid_g=150,                                              # Belgian grid 2024-2025: ~110-180 depending on method
        i=1, dry_factor=1.2, upstream_leak=0.01,               # dry feed digester premium: ASSUMPTION
        heat_factor=1.0,
        other_gwh=8, haul_km=23),                                # other_gwh per 200,000 t (upgrading ~4.4, UF/RO 1.3, rest 2.3); haul_km at 400,000 t = economics.haul()
    "high": dict(
        cb_internal_loss=0.0, cb_durable=0.5, cb_fossil_t=4.0,   # production only (LBNL, J. Clean. Prod. 2024: 29-79 Mt CO2 for >15 Mt = 1.9-5.3 t/t cradle-to-gate), so end-of-life is added separately
        cb_eol_burn=0.55,
        h2_grey_kg=12.0, urea_fossil_t=2.0,
        manure_ch4_kg=2.7, plant_ch4_loss=0.005, ccs_net=0.95,
        grid_g=0,                                                # own or contracted renewable power
        i=2, dry_factor=1.0, upstream_leak=0.005,
        heat_factor=0.95,
        other_gwh=6, haul_km=15),
}

# ---------------------------------------------------------------- site types (hydrogen and CO2 route per site)
SITES = {
    "port":  dict(label="Port site: hydrogen pipeline + CO2 storage", h2="pipeline", co2="storage"),
    "rural": dict(label="Rural site: urea, rest of CO2 vented",       h2="urea",     co2="vent"),
    "park":  dict(label="Industrial park: hydrogen sold, CO2 to greenhouses", h2="pipeline", co2="use"),
}

PLASMA_KWH_PER_KG = 12       # paper Section 3
H2_COMPRESS_KWH_PER_KG = 3   # into a pipeline
UREA_MWH_PER_T = 0.45        # PSA, Haber-Bosch, urea synthesis (blueprint estimate)
CO2_COND_MWH_PER_T = 0.12    # drying, compression, liquefaction for shipping
UREA_CO2_SHARE = 0.815       # share of biogas CO2 that the plant's own hydrogen can bind in urea
TRUCK_KG_PER_TKM = 0.09      # loaded 40 t truck incl. empty return


def ledger(reg, f, site):
    s = SITES[site]
    T = reg["facility_t"]
    fp = feed_props(reg, f)
    m3, own_ch4, biogas_co2 = gas(reg, f)
    gf = reg.get("gas_feed") or dict(ch4_t=0.0, certified=1.0)
    grid_ch4 = gf["ch4_t"]; cert = gf["certified"]
    ch4_t = own_ch4 + grid_ch4                         # all methane the torches split
    bio_share = (own_ch4 + grid_ch4 * cert) / ch4_t if ch4_t else 1.0   # biogenic share of the split methane
    x = T / STANDARD_T
    h2_t = ch4_t * 4.032 / 16.043
    c_t = ch4_t * 12.011 / 16.043
    # heat: digesters vs recovered plasma heat (60% of electricity not stored in products); winter needs ~10% margin
    digester_gwh = T * reg["digester_kwh_per_t"] * f["heat_factor"] / 1e6
    plasma_heat = h2_t * (PLASMA_KWH_PER_KG - 5.2) * 0.6 / 1000
    heat_pump_gwh = max(0, digester_gwh * 1.1 - plasma_heat) / 3.0
    urea_t = h2_t / 6.048 * 60.06 if s["h2"] == "urea" else 0
    co2_free = biogas_co2 * (1 - UREA_CO2_SHARE if s["h2"] == "urea" else 1)
    if s["h2"] == "urea":                              # urea binds CO2 1:1 with the urea made; own biogas CO2 may be short when grid gas is added
        co2_free = max(0.0, biogas_co2 - urea_t * 44.01 / 60.06)

    # digestate: dry matter in, minus the mass that left as biogas; pressed solids at 28% DM hold ~80% of it
    gas_mass = own_ch4 + biogas_co2
    dig_dm = max(0.0, T * fp["dm"] / 1000 - gas_mass)
    solids_t = dig_dm * 0.80 / 0.28
    n_t = T * fp["n"] / 1000; p2o5_t = T * fp["p2o5"] / 1000

    # carbon black: some is burned in the plant's own filters; the rest is sold
    cb_sold = c_t * (1 - f["cb_internal_loss"])
    cb_durable = cb_sold * f["cb_durable"]            # concrete, asphalt, soil (plastics moved to "replacing": usually incinerated)
    cb_replacing = cb_sold - cb_durable               # tyres, rubber, plastics, inks: replaces furnace black
    fossil_ch4 = grid_ch4 * (1 - cert)

    removal = {
        # only the biogenic share of the carbon can be removal; carbon from fossil grid gas is not
        "Carbon black in durable uses": cb_durable * bio_share * CO2_PER_C,
        "Biogenic CO2 to geological storage": co2_free * f["ccs_net"] if s["co2"] == "storage" else 0,
    }
    avoided = {
        "Hydrogen replacing grey hydrogen": h2_t * f["h2_grey_kg"] if s["h2"] == "pipeline" else 0,
        "Urea replacing fossil urea": urea_t * f["urea_fossil_t"],
        # making the fossil black, plus the fossil CO2 it would release when burned at end of life
        "Carbon black replacing furnace black": cb_replacing / CB_CARBON * f["cb_fossil_t"] + cb_replacing * CO2_PER_C * f["cb_eol_burn"],
        "Manure methane no longer escaping": T * sum(sh for k, sh in reg["streams"].items() if STREAMS[k]["manure"]) * f["manure_ch4_kg"] / 1000 * GWP_CH4,
    }
    gwh = (h2_t * PLASMA_KWH_PER_KG / 1000 + heat_pump_gwh + f["other_gwh"] * x
           + (h2_t * H2_COMPRESS_KWH_PER_KG / 1000 if s["h2"] == "pipeline" else 0)
           + urea_t * UREA_MWH_PER_T / 1000
           + (co2_free * CO2_COND_MWH_PER_T / 1000 if s["co2"] == "storage" else 0))
    emitted = {
        f"Electricity ({gwh:.0f} GWh)": gwh * f["grid_g"],      # GWh x g/kWh = t
        "Methane lost from the plant": ch4_t * f["plant_ch4_loss"] * GWP_CH4,
        # haul_km is the average haul at the 400,000 t standard size; the collection radius grows with the square root of size
        "Trucking feedstock": T * f["haul_km"] * (T / 400_000) ** 0.5 * TRUCK_KG_PER_TKM / 1000,
        "Upstream leaks of fossil grid gas": fossil_ch4 * f["upstream_leak"] * GWP_CH4,
    }
    R, A, E = (sum(d.values()) for d in (removal, avoided, emitted))
    return dict(removal=removal, avoided=avoided, emitted=emitted, R=R, A=A, E=E, net=R + A - E, gwh=gwh,
                biogas_m3=m3, ch4_t=ch4_t, own_ch4=own_ch4, grid_ch4=grid_ch4, bio_share=bio_share,
                h2_t=h2_t, c_t=c_t, co2_t=biogas_co2, urea_t=urea_t, co2_free=co2_free,
                digester_gwh=digester_gwh, plasma_heat_gwh=plasma_heat, heat_pump_gwh=heat_pump_gwh,
                solids_t=solids_t, dig_dm=dig_dm, n_t=n_t, p2o5_t=p2o5_t, feed=fp)


def r(x, n=100):
    return int(round(x / n) * n)


if __name__ == "__main__":
    reg = FLANDERS
    print(f"CARBON LEDGER, {reg['name']}, one {reg['facility_t']:,} t facility (t CO2e per year, GWP100 AR5)\n")
    for site in SITES:
        res = {k: ledger(reg, f, site) for k, f in CASES.items()}
        c = res["central"]
        print(SITES[site]["label"])
        for box, key in (("REMOVAL", "removal"), ("AVOIDED", "avoided"), ("EMITTED", "emitted")):
            print(f"  {box}")
            for item in c[key]:
                lo, ce, hi = (res[k][key][item] if item in res[k][key] else
                              next(v for kk, v in res[k][key].items() if kk.split(' (')[0] == item.split(' (')[0])
                              for k in ("low", "central", "high"))
                if ce or lo or hi:
                    print(f"    {item:40s} {r(ce):>8,}   ({r(lo):,} to {r(hi):,})")
        for lab, key in (("Total removal", "R"), ("Total avoided", "A"), ("Total emitted", "E"), ("NET", "net")):
            print(f"  {lab:42s} {r(c[key]):>8,}   ({r(res['low'][key]):,} to {r(res['high'][key]):,})")
        print()

    # network: assume a mix of site types across Flanders (setting, to be refined with the siting work)
    mix = {"port": 0.3, "rural": 0.4, "park": 0.3}
    print(f"NETWORK (feed available: {available_t(reg)/1e6:.2f} Mt central), facilities of {reg['facility_t']:,} t, site mix {mix}")
    for k in CASES:
        nf = available_t(reg, k) / reg["facility_t"]
        tot = {key: sum(ledger(reg, CASES[k], s)[key] * w for s, w in mix.items()) * nf for key in ("R", "A", "E", "net")}
        print(f"  {k:8s} ERFs {nf:4.1f} | removal {tot['R']/1e6:4.2f} Mt | avoided {tot['A']/1e6:4.2f} Mt | emitted {tot['E']/1e6:4.2f} Mt"
              f" | net {tot['net']/1e6:4.2f} Mt = {tot['net']/reg['region_emissions_t']*100:3.1f}% of {reg['region_emissions_t']/1e6:.1f} Mt")

    # what splitting adds compared with an ordinary biogas plant that burns the gas for heat
    c = CASES["central"]
    ch4 = gas(reg, c)[1]
    burn = ch4 * 44.01 / 16.043 * 1.1   # natural gas combustion avoided, +10% upstream
    h2_t = ch4 * 4.032 / 16.043; c_t = ch4 * 12.011 / 16.043
    cb = c_t * (1 - c["cb_internal_loss"])
    split = (cb * c["cb_durable"] * CO2_PER_C + cb * (1 - c["cb_durable"]) * (c["cb_fossil_t"] / CB_CARBON + CO2_PER_C * c["cb_eol_burn"])
             + h2_t * c["h2_grey_kg"])
    for g in (0, 150):
        el = (h2_t * (PLASMA_KWH_PER_KG + H2_COMPRESS_KWH_PER_KG) / 1000) * g
        print(f"\nSPLIT vs BURN (methane only, grid {g} g/kWh): burn for heat {r(burn):,} | split {r(split - el):,} t CO2e/yr")
