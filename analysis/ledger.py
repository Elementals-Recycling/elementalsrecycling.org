#!/usr/bin/env python3
"""Elementals Recycling: carbon ledger for one facility and for a regional network.

Every figure is derived here from the settings below. Three boxes are kept apart and never mixed:
  REMOVAL  carbon taken from the air (by plants) and stored for centuries or longer
  AVOIDED  fossil emissions that no longer happen because a product replaces a fossil one,
           or manure methane that no longer escapes from storage
  EMITTED  greenhouse gas the facility itself causes (electricity, methane losses, transport)
Net climate benefit = REMOVAL + AVOIDED - EMITTED. Only REMOVAL can ever back removal credits.

Base design (Dec 2026): no pyrolysis/biochar. The solid digestate leaves as soil improver and is not
booked as removal (its carbon is not stable enough to count). Biochar is an optional add-on, see calc.py.

Units: tonnes CO2-equivalent per year, GWP100 from IPCC AR5 (CH4 = 28), as used in EU and Belgian
inventory reporting. Run: python3 analysis/ledger.py
"""
CO2_PER_C = 44.01 / 12.011
GWP_CH4 = 28

# ---------------------------------------------------------------- regional settings: Flanders
# A new region is added by copying this block and changing the values.
FLANDERS = dict(
    name="Flanders",
    facility_t=200_000,          # wet organic waste per facility per year
    facilities=42,               # 8.44 Mt estimated organic waste / 200,000 t (8.44 Mt still needs a source)
    region_emissions_t=66.4e6,   # Flemish Region 2024, Statistiek Vlaanderen
    ch4_t=8_000,                 # methane in biogas per facility (blueprint; ~100 m3 biogas/t, still to verify)
    biogas_co2_t=17_800,         # 9.0 million Nm3 CO2 (45% of 20 million Nm3) x 1.977 kg/Nm3
    manure_t=100_000,            # tonnes of manure/slurry in the feed (rest: residues, food waste, sludge)
)

# ---------------------------------------------------------------- uncertain factors: low / central / high
# "low" = every factor at the end that makes the ledger look worse; "high" = the opposite.
CASES = {
    "low": dict(
        cb_internal_loss=0.15,                                  # carbon black burned in filter regeneration / vitrification
        cb_durable=0.5,                                         # share of sold carbon black in durable, non-burned uses
        cb_fossil_t=1.9,                                        # t CO2 per t furnace carbon black avoided (LBNL low end)
        h2_grey_kg=10.0,                                        # kg CO2e per kg grey hydrogen (IEA: 10-12)
        urea_fossil_t=1.2,                                      # t CO2e per t fossil urea, incl. CO2 bound in it
        manure_ch4_kg=0.4,                                      # kg CH4 per t manure no longer emitted in storage
        plant_ch4_loss=0.025,                                   # share of methane lost from digesters, upgrading, storage
        ccs_net=0.85,                                           # stored share of the biogenic CO2 after chain losses
        grid_g=300,                                             # g CO2e per kWh: marginal gas-fired power
        heat_pump_gwh=3.0,                                      # tough heat case: thermophilic, ~9 GWh winter shortfall / COP 3
        other_gwh=11, haul_km=40),
    "central": dict(
        cb_internal_loss=0.05, cb_durable=0.5, cb_fossil_t=3.3,  # TNO: Cabot Rotterdam ~3.3 t CO2/t
        h2_grey_kg=11.0, urea_fossil_t=1.5,                      # CBAM default values for urea ~1.5-1.6
        manure_ch4_kg=1.4,                                       # ~50 kg VS/t x 0.032 kg CH4/kg VS, minus residual
        plant_ch4_loss=0.01, ccs_net=0.90,
        grid_g=150,                                              # Belgian grid 2024-2025: ~110-180 depending on method
        heat_pump_gwh=0.5,                                      # covers the ~1.6 GWh winter shortfall (calc.py)
        other_gwh=8, haul_km=25),                                # bottom-up in economics.py: upgrading 4.4, UF/RO 1.3, rest 2.3
    "high": dict(
        cb_internal_loss=0.0, cb_durable=0.5, cb_fossil_t=4.0,
        h2_grey_kg=12.0, urea_fossil_t=2.0,
        manure_ch4_kg=2.7, plant_ch4_loss=0.005, ccs_net=0.95,
        grid_g=0,                                                # own or contracted renewable power
        heat_pump_gwh=0.0,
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
UREA_MWH_PER_T = 0.45        # PSA, Haber-Bosch, urea synthesis (calc.py)
CO2_COND_MWH_PER_T = 0.12    # drying, compression, liquefaction for shipping
UREA_CO2_SHARE = 0.815       # share of biogas CO2 that the plant's own hydrogen can bind in urea
TRUCK_KG_PER_TKM = 0.09      # loaded 40 t truck incl. empty return


def ledger(reg, f, site):
    s = SITES[site]
    h2_t = reg["ch4_t"] * 4.032 / 16.043
    c_t = reg["ch4_t"] * 12.011 / 16.043
    urea_t = h2_t / 6.048 * 60.06 if s["h2"] == "urea" else 0
    co2_free = reg["biogas_co2_t"] * (1 - UREA_CO2_SHARE if s["h2"] == "urea" else 1)

    # carbon black: some is burned in the plant's own filters; the rest is sold
    cb_sold = c_t * (1 - f["cb_internal_loss"])
    cb_durable = cb_sold * f["cb_durable"]            # concrete, asphalt, soil, durable plastics
    cb_replacing = cb_sold - cb_durable               # tyres, rubber, inks: replaces furnace black

    removal = {
        "Carbon black in durable uses": cb_durable * CO2_PER_C,
        "Biogenic CO2 to geological storage": co2_free * f["ccs_net"] if s["co2"] == "storage" else 0,
    }
    avoided = {
        "Hydrogen replacing grey hydrogen": h2_t * f["h2_grey_kg"] if s["h2"] == "pipeline" else 0,
        "Urea replacing fossil urea": urea_t * f["urea_fossil_t"],
        "Carbon black replacing furnace black": cb_replacing * f["cb_fossil_t"],
        "Manure methane no longer escaping": reg["manure_t"] * f["manure_ch4_kg"] / 1000 * GWP_CH4,
    }
    gwh = (h2_t * PLASMA_KWH_PER_KG / 1000 + f["heat_pump_gwh"] + f["other_gwh"]
           + (h2_t * H2_COMPRESS_KWH_PER_KG / 1000 if s["h2"] == "pipeline" else 0)
           + urea_t * UREA_MWH_PER_T / 1000
           + (co2_free * CO2_COND_MWH_PER_T / 1000 if s["co2"] == "storage" else 0))
    emitted = {
        f"Electricity ({gwh:.0f} GWh)": gwh * f["grid_g"],      # GWh x g/kWh = t
        "Methane lost from the plant": reg["ch4_t"] * f["plant_ch4_loss"] * GWP_CH4,
        "Trucking feedstock": reg["facility_t"] * f["haul_km"] * TRUCK_KG_PER_TKM / 1000,
    }
    R, A, E = (sum(d.values()) for d in (removal, avoided, emitted))
    return dict(removal=removal, avoided=avoided, emitted=emitted, R=R, A=A, E=E, net=R + A - E, gwh=gwh)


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
    print(f"NETWORK, {reg['facilities']} facilities, site mix {mix}")
    for k in CASES:
        tot = {key: sum(ledger(reg, CASES[k], s)[key] * w for s, w in mix.items()) * reg["facilities"] for key in ("R", "A", "E", "net")}
        print(f"  {k:8s} removal {tot['R']/1e6:4.2f} Mt | avoided {tot['A']/1e6:4.2f} Mt | emitted {tot['E']/1e6:4.2f} Mt"
              f" | net {tot['net']/1e6:4.2f} Mt = {tot['net']/reg['region_emissions_t']*100:3.1f}% of {reg['region_emissions_t']/1e6:.1f} Mt")

    # what splitting adds compared with an ordinary biogas plant that burns the gas for heat
    c = CASES["central"]
    burn = reg["ch4_t"] * 44.01 / 16.043 * 1.1   # natural gas combustion avoided, +10% upstream
    h2_t = reg["ch4_t"] * 4.032 / 16.043; c_t = reg["ch4_t"] * 12.011 / 16.043
    cb = c_t * (1 - c["cb_internal_loss"])
    split = (cb * c["cb_durable"] * CO2_PER_C + cb * (1 - c["cb_durable"]) * c["cb_fossil_t"]
             + h2_t * c["h2_grey_kg"])
    for g in (0, 150):
        el = (h2_t * (PLASMA_KWH_PER_KG + H2_COMPRESS_KWH_PER_KG) / 1000) * g
        print(f"\nSPLIT vs BURN (methane only, grid {g} g/kWh): burn for heat {r(burn):,} | split {r(split - el):,} t CO2e/yr")
