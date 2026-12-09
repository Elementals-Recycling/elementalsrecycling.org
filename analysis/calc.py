#!/usr/bin/env python3
"""Elementals Recycling: heat balance, value of methane, hydrogen offtake routes.
All figures per 200,000 t/yr facility unless stated. Ranges: (low, central, high).
Run: python3 analysis/calc.py   (prints the tables used on the website and in the paper)
"""
CH4_T = 8000            # t methane per year (blueprint mass balance)
H2_T = CH4_T * 4/16     # 2,000 t H2 at full conversion
C_T = CH4_T * 12/16     # 6,000 t carbon
HHV_CH4 = 15.4          # MWh per tonne CH4 (gas is traded on HHV)
LHV_CH4 = 13.9          # MWh per tonne CH4

# ---------- HEAT BALANCE (GWh per year) ----------
def heat(kwh_per_kg_h2, ds_press, wet_solids_t, dryer_mwh_per_t_water, pyro_surplus_frac, temp_rise, digester_loss):
    # demand 1: heat digester feed (200,000 t, water-like, cp 4.18 MJ/t.K) plus tank losses
    feed = 200_000 * 4.18 * temp_rise / 3600 / 1000          # GWh
    digester = feed * (1 + digester_loss)
    # demand 2: dry the pressed solid fraction to 90% dry solids before pyrolysis
    dm = wet_solids_t * ds_press
    water = wet_solids_t - dm / 0.90
    drying = water * dryer_mwh_per_t_water / 1000            # GWh
    # supply 1: plasma. Electricity in minus enthalpy stored in products (74.8 kJ/mol CH4 = 5.2 kWh/kg H2), 60% recoverable
    plasma_in = H2_T * kwh_per_kg_h2 / 1000                  # GWh electricity
    plasma_heat = (plasma_in - H2_T * 5.2 / 1000) * 0.60
    # supply 2: surplus from burning pyrolysis gas, after the pyrolysis keeps itself hot (digestate DM ~13 GJ/t)
    pyro = dm * 13 / 3.6 / 1000 * pyro_surplus_frac           # GWh
    biochar = dm * 0.40
    return dict(digester=digester, drying=drying, demand=digester + drying, plasma_in=plasma_in,
                plasma_heat=plasma_heat, pyro=pyro, supply=plasma_heat + pyro, water=water, dm=dm, biochar=biochar)

cases = {
    "favourable": heat(15, 0.32, 26_000, 0.75, 0.30, 28, 0.20),
    "central":    heat(12, 0.28, 30_000, 0.90, 0.25, 28, 0.25),
    "tough":      heat(10, 0.25, 35_000, 1.05, 0.20, 45, 0.30),   # thermophilic, efficient plasma = less waste heat
}
biogas_energy = CH4_T * LHV_CH4 / 1000   # GWh
print("HEAT BALANCE (GWh/yr)")
for k, h in cases.items():
    gap = h["demand"] - h["supply"]
    print(f" {k:10s} demand {h['demand']:5.1f} (digesters {h['digester']:4.1f}, drying {h['drying']:4.1f}, water {h['water']:,.0f} t)"
          f" | supply {h['supply']:5.1f} (plasma {h['plasma_heat']:4.1f} of {h['plasma_in']:4.1f} el., pyrolysis {h['pyro']:4.1f})"
          f" | gap {gap:5.1f} = {max(gap,0)/biogas_energy*100:4.1f}% of biogas energy | biochar {h['biochar']:,.0f} t")

# ---------- VALUE OF ONE TONNE OF METHANE (EUR) ----------
def value(gas, go, power, h2_price, cb_price, chp_heat_price=20, removal_credit=0):
    burn_heat = HHV_CH4 * gas                       # replaces natural gas in a boiler
    chp = LHV_CH4 * 0.40 * power + LHV_CH4 * 0.45 * chp_heat_price
    biomethane = HHV_CH4 * (gas + go)               # grid injection plus guarantee of origin
    split_gross = 250 * h2_price + 0.75 * cb_price  # kg H2, t carbon
    split = split_gross - 250 * 12 / 1000 * power   # 12 kWh/kg H2 plasma electricity
    credits = 0.75 * 44 / 12 * removal_credit       # t CO2 locked in solid carbon
    return dict(heat=burn_heat, chp=chp, biomethane=biomethane, split=split, split_credits=split + credits)

scen = {
    "gas 40": value(gas=40, go=15, power=90, h2_price=3.0, cb_price=950),
    "gas 80 (Dec 2026)": value(gas=80, go=15, power=100, h2_price=5.0, cb_price=950),
    "gas 80, low-grade carbon": value(gas=80, go=15, power=100, h2_price=5.0, cb_price=400),
}
print("\nVALUE PER TONNE OF METHANE (EUR), credits at EUR 100/t CO2")
for k, _ in scen.items():
    p = dict(gas=40, go=15, power=90, h2_price=3.0, cb_price=950) if k == "gas 40" else \
        dict(gas=80, go=15, power=100, h2_price=5.0, cb_price=950 if "low" not in k else 400)
    v = value(**p, removal_credit=100)
    print(f" {k:26s} heat {v['heat']:6.0f} | CHP {v['chp']:6.0f} | biomethane {v['biomethane']:6.0f} | split {v['split']:6.0f} | split+credits {v['split_credits']:6.0f}")
    print(f" {'':26s} per facility (8,000 t): heat {v['heat']*CH4_T/1e6:4.1f}M | biomethane {v['biomethane']*CH4_T/1e6:4.1f}M | split {v['split']*CH4_T/1e6:4.1f}M | +credits {v['split_credits']*CH4_T/1e6:4.1f}M")

# ---------- HYDROGEN OFFTAKE ROUTES (per facility, EUR million/yr) ----------
NH3_T = H2_T * 34.06 / 6.048          # 3 H2 -> 2 NH3 : 11,260 t
UREA_T = H2_T / 6.048 * 60.06         # 3 H2 per urea : 19,860 t
crf = 0.10                            # capital recovery ~10%/yr (8%, 20 years)
routes = {
    #            product t, price low/high EUR/t, extra capex low/high EURm, extra power MWh/t product
    "pipeline H2": (H2_T, 3000, 5000, 0.5, 1.5, 3.0),    # compression to grid ~3 kWh/kg
    "ammonia":     (NH3_T, 550, 750, 8.1, 12.6, 0.6),    # PSA + Haber-Bosch, ~0.6 MWh/t NH3 for N2, compression, loop
    "urea":        (UREA_T, 550, 700, 22.1, 30.4, 0.45), # + urea reactor and granulator
}
print(f"\nHYDROGEN ROUTES (NH3 {NH3_T:,.0f} t, urea {UREA_T:,.0f} t)")
for k, (t, plo, phi, clo, chi, mwh) in routes.items():
    rev = (t * plo / 1e6, t * phi / 1e6)
    cost = (mwh * t * 100 / 1e6) + ((clo + chi) / 2) * (crf + 0.03)   # power at EUR 100 + capital & 3% maintenance
    print(f" {k:12s} revenue {rev[0]:4.1f}-{rev[1]:4.1f}M | extra capex {clo:4.1f}-{chi:4.1f}M | yearly cost {cost:4.1f}M | net {rev[0]-cost:4.1f}-{rev[1]-cost:4.1f}M"
          f" | value per kg H2 EUR {t*plo/H2_T/1000:.2f}-{t*phi/H2_T/1000:.2f}")
