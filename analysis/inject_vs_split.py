#!/usr/bin/env python3
"""Inject biomethane into the gas grid, or split it into carbon and hydrogen? (working analysis, Dec 2026)

Per tonne of methane. Compares two worlds directly, so the fossil gas is counted once:
  INJECT  the biomethane replaces fossil gas in the grid and is burned (biogenic CO2, not counted).
  SPLIT   the biomethane is split; the grid burns f tonnes of fossil gas instead (plus its upstream leak).
Things both options share (digester, CO2 capture from the biogas, digester methane slip, trucking)
cancel in the difference and are left out. Removal, avoided and emitted are kept apart.

Carbon from the split is booked once, by its end use:
  durable  (concrete, asphalt, soil)          -> REMOVAL
  replacing furnace black (tyres, rubber, inks) -> AVOIDED: making the fossil black, plus the fossil CO2
                                                 it would release at end of life (only the burned share)
  burned in the plant's own filters            -> nothing

Sources for new factors:
  end-of-life tyres burned: ETRMA, Europe 2017: 1.18 Mt energy recovery + 0.33 Mt co-processed in
  cement kilns, of 3.4 Mt arising (~44%); 2018: 32.9% energy recovery of ELTs treated.
  methane GWP: IPCC AR5 GWP100 = 28 (as in ledger.py), GWP20 = 84.
Still to source: leak rates of the marginal gas (IEA Global Methane Tracker; Oeko-Institut), the
fill ratio f, and whether "durable" uses meet the EU CRCF permanence rules.
Run: python3 analysis/inject_vs_split.py
"""
from ledger import CASES, CO2_PER_C, PLASMA_KWH_PER_KG, H2_COMPRESS_KWH_PER_KG, UREA_MWH_PER_T

CO2_PER_CH4 = 44.01 / 16.043
H2_PER_CH4 = 4.032 / 16.043
C_PER_CH4 = 12.011 / 16.043
EOL_BURN = dict(low=0.33, central=0.44, high=0.55)   # share of end-of-life tyres burned (ETRMA)
CB_CARBON = 0.97        # t C per t carbon black (IPCC 2006 default; to verify). cb_fossil_t is per t carbon black.
FC_KWH_PER_KG = 16.7    # fuel cell, ~50% of hydrogen LHV (33.3 kWh/kg)
GAS_CO2_PER_GJ = 0.0561 # t CO2 per GJ natural gas burned (IPCC default 56.1 kg/GJ)
H2_GJ_PER_T = 120.0     # hydrogen LHV
UREA_PER_H2 = 60.06 / 6.048   # t urea per t H2 (3 H2 per 2 NH3, 1 urea per 2 NH3)


def split_minus_inject(case="central", f=1.0, leak=0.01, gwp=28, grid_g=None,
                       h2_additional=True, durable_counts=True, eol_burn=None, h2_use="sold"):
    """h2_use: 'sold' (pipeline, replaces grey H2), 'urea' (replaces fossil urea), 'heat' (replaces gas
    heat on site), 'self' (fuel cell powers the torches; the rest is sold)."""
    c = CASES[case]
    g = c["grid_g"] if grid_g is None else grid_g
    eol = EOL_BURN[case] if eol_burn is None else eol_burn
    cb_sold = C_PER_CH4 * (1 - c["cb_internal_loss"])
    cb_dur = cb_sold * c["cb_durable"]
    cb_rep = cb_sold - cb_dur
    removed = {"carbon in durable uses": cb_dur * CO2_PER_C if durable_counts else 0}
    avoided = {
        "furnace black: production": cb_rep / CB_CARBON * c["cb_fossil_t"],
        "furnace black: end-of-life CO2": cb_rep * CO2_PER_C * eol,
    }
    h2 = H2_PER_CH4
    mwh = h2 * PLASMA_KWH_PER_KG                                   # MWh per t CH4 for the torches
    if h2_use == "self":
        burned = min(1.0, PLASMA_KWH_PER_KG / FC_KWH_PER_KG)       # share of H2 that runs the torches
        mwh, h2 = 0.0, h2 * (1 - burned)
    if h2_use in ("sold", "self"):
        avoided["grey hydrogen replaced"] = h2 * c["h2_grey_kg"] if h2_additional else 0
        mwh += h2 * H2_COMPRESS_KWH_PER_KG
    elif h2_use == "urea":
        urea = h2 * UREA_PER_H2
        avoided["fossil urea replaced"] = urea * c["urea_fossil_t"]
        mwh += urea * UREA_MWH_PER_T
    elif h2_use == "heat":
        gj = h2 * H2_GJ_PER_T
        avoided["gas heat replaced (incl. its leak)"] = gj * GAS_CO2_PER_GJ + gj / 50.0 * leak * gwp
    emitted = {
        "fossil gas filling the gap": f * CO2_PER_CH4,
        "its upstream methane leak": f * leak * gwp,
        f"electricity ({mwh:.1f} MWh at {g} g/kWh)": mwh * g / 1000,
    }
    R, A, E = (sum(d.values()) for d in (removed, avoided, emitted))
    return dict(removed=removed, avoided=avoided, emitted=emitted, R=R, A=A, E=E, diff=R + A - E)


def show(title, d):
    print(f"\n{title}")
    for box in ("removed", "avoided", "emitted"):
        for k, v in d[box].items():
            print(f"  {box.upper():8s} {k:42s} {v:6.2f}")
    print(f"  removed {d['R']:.2f} | avoided {d['A']:.2f} | emitted {d['E']:.2f} | SPLIT minus INJECT {d['diff']:+.2f} t CO2e per t CH4")


if __name__ == "__main__":
    show("Central case (Belgian grid 150 g/kWh), fossil gas fills the whole gap (f=1), 1% leak, GWP100:", split_minus_inject())
    print("\nSensitivity (t CO2e per t CH4; positive = splitting is better):")
    rows = [
        ("central", {}),
        ("hydrogen NOT additional (clean electrolysis would make it)", dict(h2_additional=False)),
        ("durable carbon not accepted as removal", dict(durable_counts=False)),
        ("no end-of-life tyre credit", dict(eol_burn=0)),
        ("leak 0.3% (Norwegian pipeline gas)", dict(leak=0.003)),
        ("leak 2.2% (high-leak LNG)", dict(leak=0.022)),
        ("leak 2.2%, GWP20", dict(leak=0.022, gwp=84)),
        ("grid 50 g/kWh (clean, Denmark-like)", dict(grid_g=50)),
        ("grid 300 g/kWh (gas-fired marginal power)", dict(grid_g=300)),
        ("half the gap filled by fossil gas (f=0.5)", dict(f=0.5)),
        ("no fossil gas left in the grid (f=0)", dict(f=0)),
        ("low case, all factors bad", dict(case="low")),
        ("low case, hydrogen not additional", dict(case="low", h2_additional=False)),
        ("high case", dict(case="high")),
        ("hydrogen made into green urea", dict(h2_use="urea")),
        ("hydrogen burned for heat on site", dict(h2_use="heat")),
        ("self-powered: fuel cell runs the torches, rest sold", dict(h2_use="self")),
        ("self-powered, no fossil gas left (f=0)", dict(h2_use="self", f=0)),
        ("cheap clean hydrogen arrives: no grey credit, f=0", dict(h2_additional=False, f=0)),
    ]
    for label, kw in rows:
        print(f"  {split_minus_inject(**kw)['diff']:+6.2f}  {label}")
    # break-evens in the central case
    d0 = split_minus_inject(h2_additional=False)["diff"]
    print(f"\nWithout the hydrogen credit, splitting needs f below "
          f"{max(0, (d0 + CO2_PER_CH4 + 0.28) / (CO2_PER_CH4 + 0.28)):.2f} to beat injecting (1% leak, GWP100).")
