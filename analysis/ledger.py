#!/usr/bin/env python3
"""Elementals Recycling: carbon ledger for one facility and for a regional network.

Every figure is derived here from the settings below. Three boxes are kept apart and never mixed:
  REMOVAL  carbon taken from the air (by plants) and stored for centuries or longer
  AVOIDED  fossil emissions that no longer happen because a product replaces a fossil one,
           or manure methane that no longer escapes from storage
  EMITTED  greenhouse gas the facility itself causes (electricity, methane losses, transport)
Net climate benefit = REMOVAL + AVOIDED - EMITTED. Only REMOVAL can ever back removal credits.

Base design (Dec 2026): no pyrolysis/biochar. The solid digestate leaves as soil improver and is not
booked as removal (its carbon is not stable enough to count). Biochar is an optional add-on, see economics.py biochar_addon().

Units: tonnes CO2-equivalent per year, GWP100 from IPCC AR5 (CH4 = 28), as used in EU and Belgian
inventory reporting. Run: python3 analysis/ledger.py
"""
CO2_PER_C = 44.01 / 12.011
CB_CARBON = 0.97   # t C per t carbon black: cautious end ("97% or higher", US 12,528,698; 99.4% measured for microwave-plasma methane carbon); Phase 1 measures it
GWP_CH4 = 28

# ---------------------------------------------------------------- regional settings: Flanders
# A new region is added by copying this block and changing the values.
FLANDERS = dict(
    name="Flanders",
    facility_t=400_000,          # standard facility (Dec 2026): most economical practical size, see economics.py size_curve
    total_t=8.44e6,              # estimated organic waste in Flanders (blueprint; NOT yet traced to a source)
    region_emissions_t=66.4e6,   # Flemish Region 2024, Statistiek Vlaanderen
    # feed mix (shares of the wet tonnage). Methane is DERIVED from the mix and the yields in CASES (Dec 2026):
    # the blueprint's 8,000 t CH4 per 200,000 t assumed ~100 m3 biogas/t, too high for a half-manure mix.
    feed=dict(manure=0.55, residues=0.45, sludge=0.0),   # sludge line is an optional module since Dec 2026 (sludge 0.05 with it);   # residues = crop residues, household food & garden waste, food-industry rejects
    ch4_share=0.55,              # methane share of the biogas (rest CO2)
    digester_kwh_per_t=40.5,     # heat to warm the feed (blueprint central: 8.1 GWh per 200,000 t)
    manure_n_kg_t=(4.0, 5.5, 7.0),   # kg N per tonne of manure, low/central/high (VLM standard values 2026: cattle slurry 4.0-4.8, pig slurry higher)
    ammonium_share=0.65,         # share of digestate N present as ammonium after digestion (to verify in the pilot)
    strip_recovery=0.57,         # ammonium recovered by side-stream stripping (Brienza et al. 2021, full scale)
)
STANDARD_T = 200_000             # the original example size; economics.py finds the most economical size

def region(base=FLANDERS, size_t=None, **over):
    reg = dict(base, **over)
    if size_t: reg["facility_t"] = size_t
    return reg

def gas(reg, f):
    """Biogas from the feed mix: m3 per year, t CH4, t CO2 (yields in m3 biogas per t fresh matter, from CASES)."""
    m3 = reg["facility_t"] * sum(share * f["yield_" + k] for k, share in reg["feed"].items())
    ch4 = m3 * reg["ch4_share"] * 0.7168 / 1000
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
        yield_manure=15, yield_residues=110, yield_sludge=20,   # m3 biogas per t fresh: slurry-heavy manure, wetter residues
        heat_factor=1.7,                                        # tough heat case: thermophilic
        other_gwh=11, haul_km=40),
    "central": dict(
        cb_internal_loss=0.05, cb_durable=0.5, cb_fossil_t=3.3,  # TNO: Cabot Rotterdam ~3.3 t CO2/t
        cb_eol_burn=0.44,                                        # ETRMA 2017: 1.18 Mt energy recovery + 0.33 Mt cement kilns of 3.4 Mt
        h2_grey_kg=11.0, urea_fossil_t=1.5,                      # CBAM default values for urea ~1.5-1.6
        manure_ch4_kg=1.4,                                       # ~50 kg VS/t x 0.032 kg CH4/kg VS, minus residual
        plant_ch4_loss=0.01, ccs_net=0.90,
        grid_g=150,                                              # Belgian grid 2024-2025: ~110-180 depending on method
        yield_manure=25, yield_residues=130, yield_sludge=25,   # pig slurry ~11-36, cattle 16-25; bio-bin ~120, green waste ~110, food waste ~220
        heat_factor=1.0,
        other_gwh=8, haul_km=25),                                # per 200,000 t; upgrading ~4.4, UF/RO 1.3, rest 2.3
    "high": dict(
        cb_internal_loss=0.0, cb_durable=0.5, cb_fossil_t=4.0,   # TO CHECK: if 4.0 includes end-of-life CO2, set cb_eol_burn=0 here
        cb_eol_burn=0.55,
        h2_grey_kg=12.0, urea_fossil_t=2.0,
        manure_ch4_kg=2.7, plant_ch4_loss=0.005, ccs_net=0.95,
        grid_g=0,                                                # own or contracted renewable power
        yield_manure=36, yield_residues=160, yield_sludge=30,   # fresh manure straight from the barn, more food waste in the residues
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
    m3, ch4_t, biogas_co2 = gas(reg, f)
    x = reg["facility_t"] / STANDARD_T
    h2_t = ch4_t * 4.032 / 16.043
    c_t = ch4_t * 12.011 / 16.043
    # heat: digesters vs recovered plasma heat (60% of electricity not stored in products); winter needs ~10% margin
    digester_gwh = reg["facility_t"] * reg["digester_kwh_per_t"] * f["heat_factor"] / 1e6
    plasma_heat = h2_t * (PLASMA_KWH_PER_KG - 5.2) * 0.6 / 1000
    heat_pump_gwh = max(0, digester_gwh * 1.1 - plasma_heat) / 3.0
    urea_t = h2_t / 6.048 * 60.06 if s["h2"] == "urea" else 0
    co2_free = biogas_co2 * (1 - UREA_CO2_SHARE if s["h2"] == "urea" else 1)

    # carbon black: some is burned in the plant's own filters; the rest is sold
    cb_sold = c_t * (1 - f["cb_internal_loss"])
    cb_durable = cb_sold * f["cb_durable"]            # concrete, asphalt, soil (plastics moved to "replacing": usually incinerated)
    cb_replacing = cb_sold - cb_durable               # tyres, rubber, plastics, inks: replaces furnace black

    removal = {
        "Carbon black in durable uses": cb_durable * CO2_PER_C,
        "Biogenic CO2 to geological storage": co2_free * f["ccs_net"] if s["co2"] == "storage" else 0,
    }
    avoided = {
        "Hydrogen replacing grey hydrogen": h2_t * f["h2_grey_kg"] if s["h2"] == "pipeline" else 0,
        "Urea replacing fossil urea": urea_t * f["urea_fossil_t"],
        # making the fossil black, plus the fossil CO2 it would release when burned at end of life
        "Carbon black replacing furnace black": cb_replacing / CB_CARBON * f["cb_fossil_t"] + cb_replacing * CO2_PER_C * f["cb_eol_burn"],
        "Manure methane no longer escaping": reg["facility_t"] * reg["feed"]["manure"] * f["manure_ch4_kg"] / 1000 * GWP_CH4,
    }
    gwh = (h2_t * PLASMA_KWH_PER_KG / 1000 + heat_pump_gwh + f["other_gwh"] * x
           + (h2_t * H2_COMPRESS_KWH_PER_KG / 1000 if s["h2"] == "pipeline" else 0)
           + urea_t * UREA_MWH_PER_T / 1000
           + (co2_free * CO2_COND_MWH_PER_T / 1000 if s["co2"] == "storage" else 0))
    emitted = {
        f"Electricity ({gwh:.0f} GWh)": gwh * f["grid_g"],      # GWh x g/kWh = t
        "Methane lost from the plant": ch4_t * f["plant_ch4_loss"] * GWP_CH4,
        "Trucking feedstock": reg["facility_t"] * f["haul_km"] * TRUCK_KG_PER_TKM / 1000,
    }
    R, A, E = (sum(d.values()) for d in (removal, avoided, emitted))
    return dict(removal=removal, avoided=avoided, emitted=emitted, R=R, A=A, E=E, net=R + A - E, gwh=gwh,
                biogas_m3=m3, ch4_t=ch4_t, h2_t=h2_t, c_t=c_t, co2_t=biogas_co2, urea_t=urea_t, co2_free=co2_free,
                digester_gwh=digester_gwh, plasma_heat_gwh=plasma_heat, heat_pump_gwh=heat_pump_gwh)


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
    print(f"NETWORK, {reg['total_t']/reg['facility_t']:.0f} facilities of {reg['facility_t']:,} t, site mix {mix}")
    for k in CASES:
        tot = {key: sum(ledger(reg, CASES[k], s)[key] * w for s, w in mix.items()) * (reg["total_t"] / reg["facility_t"]) for key in ("R", "A", "E", "net")}
        print(f"  {k:8s} removal {tot['R']/1e6:4.2f} Mt | avoided {tot['A']/1e6:4.2f} Mt | emitted {tot['E']/1e6:4.2f} Mt"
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
