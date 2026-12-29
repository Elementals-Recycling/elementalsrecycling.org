#!/usr/bin/env python3
"""California: region 3 (working analysis, Dec 2026).

California is Tier 1 in practice: clusters of dairy digesters send raw biogas through gathering
pipelines to one central upgrading hub, which injects into the utility grid (Aemetis: 14 digesters,
17 dairies, 36 miles of pipeline to Keyes, ~600,000 MMBtu/yr). The California ERF is a split module
at such a hub. The model reuses the Danish module (region_denmark.module) with Californian settings.

The hard part is the gas value. Dairy RNG sold as transport fuel earns the gas price plus federal
D3 RINs, LCFS credits (with avoided-methane crediting, CI around -150 to -380) and 45Z tax credits:
about $60-90/MMBtu in total (Bullvine, 2025 prices). That is far above what a split module can pay.
The opening: the amended LCFS phases out avoided-methane crediting for biomethane used as a
combustion fuel but keeps it for biomethane used to make renewable hydrogen (CARB, Nov 2024). If plasma
hydrogen from dairy biomethane qualified, the module would keep the credit. Not modelled: open question.

Sources (Dec 2026):
  Aemetis / Bioenergy International: 14 digesters, 17 dairies, ~600,000 MMBtu/yr; 11.7 D3 RINs per MMBtu, $2.05/RIN.
  CARB: LCFS credits averaged $88 in Nov 2026; amended LCFS (Nov 2024): avoided-methane crediting phased out for
        combustion use, kept for renewable hydrogen; RNG projects breaking ground after 2029 stop generating credits after 2040.
  The Bullvine: dairy RNG $60-90/MMBtu with LCFS and D3 RINs (2025).
  US Chamber (EIA data): California industrial electricity 21.62 c/kWh, 2025.
  LowCarbonPower: California grid 228 g CO2e/kWh, Sep 2025 - Aug 2026.
  CRC: first CO2 injection at Carbon TerraVault I, Elk Hills (Kern County), May 2026.
  CARB: dairy and livestock > half of California's methane emissions.
  ARCHES hydrogen hub paused after DOE ended its funding (Oct-Nov 2025).
"""
from region_denmark import module, HHV
from numbers_fmt import fmt

USD = 1.08                       # USD per EUR, December 2026 (S&P Global price conversions, 9-14 Dec 2026: 1.075-1.09). Was 1.16 until Dec 29.
POWER_USD_MWH = 216.2            # industrial electricity, 21.62 c/kWh in 2025 (EIA via US Chamber)
MWH_PER_MMBTU = 0.29307
CALIFORNIA = dict(
    name="California",
    plant_ch4_t=600_000 * 1.055 / 55.5,                   # one hub of Aemetis size: 600,000 MMBtu/yr = ~11,400 t CH4
    grid_g=dict(low=260, central=228, high=150),          # g CO2e/kWh; high = a solar PPA share
    power=dict(low=round(POWER_USD_MWH / USD * 1.13), central=round(POWER_USD_MWH / USD), high=110),   # EUR/MWh: 21.62 c/kWh industrial (2025); low +13%; high = a solar PPA (assumption)
    fte=15,
    rng_value_usd=(60, 90),                               # $/MMBtu with LCFS + D3 RINs (2025 prices)
)

def eur_mwh(usd_mmbtu):
    return usd_mmbtu / USD / MWH_PER_MMBTU

def tokens():
    d = CALIFORNIA; m = module("central", d=d); lo = module("low", d=d); hi = module("high", d=d)
    T = {}
    T["ca_ch4"] = fmt(d["plant_ch4_t"], 100)
    T["ca_capex"] = f"{m['capex']:.0f}"; T["ca_rev"] = f"{m['rev']:.0f}"; T["ca_opex"] = f"{m['opex']:.0f}"
    T["ca_capch"] = f"{m['capch']:.0f}"; T["ca_power_cost"] = f"{m['power']:.0f}"; T["ca_gwh"] = f"{m['mwh'] / 1000:.0f}"
    T["ca_be"] = f"€{m['breakeven_gas']:.0f}"; e = lambda x: ("−" if x < 0 else "") + f"€{abs(x):.0f}"
    T["ca_be_rng"] = f"{e(lo['breakeven_gas'])} to {e(hi['breakeven_gas'])}"
    T["ca_be_usd"] = f"${m['breakeven_gas'] * USD * MWH_PER_MMBTU:.0f}"
    a, b = d["rng_value_usd"]; T["ca_rng_eur"] = f"€{eur_mwh(a):.0f}–{eur_mwh(b):.0f}"
    T["ca_rem"] = fmt(m["removal"], 1000); T["ca_vs_now"] = fmt(m["vs_inject_now"], 1000)
    T["ca_urea"] = fmt(m["urea"], 1000); T["ca_cb"] = fmt(m["cb_t"], 100)
    T["ca_grid"] = str(d["grid_g"]["central"]); T["ca_power"] = f"€{d['power']['central']}"
    p = module("central", gas_value=40, d=d)["profit"]; T["ca_profit40"] = ("+" if p >= 0 else "−") + f"€{abs(p):.1f}"
    p = module("central", gas_value=eur_mwh(60), d=d)["profit"]; T["ca_profit_rng"] = ("+" if p >= 0 else "−") + f"€{abs(p):.0f}"
    from inject_vs_split import split_minus_inject
    x = split_minus_inject("central", f=1.0, leak=0.01, grid_g=d["grid_g"]["central"], h2_use="urea"); q = d["plant_ch4_t"]
    T["ca_l_R"] = fmt(x["R"] * q, 100); T["ca_l_A"] = fmt(x["A"] * q, 100); T["ca_l_E"] = fmt(x["E"] * q, 100); T["ca_l_net"] = fmt(x["diff"] * q, 100)
    T["ca_l_urea"] = fmt(x["avoided"]["fossil urea replaced"] * q, 100)
    T["ca_l_cb"] = fmt((x["avoided"]["furnace black: production"] + x["avoided"]["furnace black: end-of-life CO2"]) * q, 100)
    T["ca_l_fill"] = fmt((x["emitted"]["fossil gas filling the gap"] + x["emitted"]["its upstream methane leak"]) * q, 100)
    T["ca_l_power"] = fmt(next(v for kk, v in x["emitted"].items() if kk.startswith("electricity")) * q, 100)
    T["ca_usd"] = f"{USD:.2f}"
    T["ca_urea_co2"] = fmt(m["urea"] * 44.01 / 60.06, 100)
    return T

if __name__ == "__main__":
    for k, v in tokens().items(): print(f"{k:16s} {v}")
