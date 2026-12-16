#!/usr/bin/env python3
"""Single source of every figure shown on the website and in the paper.

Run: python3 analysis/numbers.py  -> writes analysis/numbers.json
build/build.py and paper/build_paper.py replace {{key}} in the texts with these values,
so a change in ledger.py or economics.py reaches every page at the next build.
"""
import json, math, pathlib, sys, copy
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ledger as LG                      # noqa: E402
import economics as EC                   # noqa: E402

N = {}
def fmt(x, n=100):
    return f"{int(round(x / n) * n):,}"
def tilde(x, n=1000):
    return "~" + fmt(x, n)
def m(x, d=1):
    return f"{x:.{d}f}"
def sgn(x, d=1):
    return ("+" if x >= 0 else "−") + f"{abs(x):.{d}f}"
def eur(x, d=1):
    return ("−" if x < 0 else "") + f"€{abs(x):.{d}f}M"
def rng(lo, hi, n=100):
    a, b = sorted((lo, hi)); return f"{fmt(a, n)}–{fmt(b, n)}"

REG = LG.FLANDERS
T = REG["facility_t"]
C, LO, HI = (LG.CASES[k] for k in ("central", "low", "high"))
N["feed"] = fmt(T, 1000); N["feed_k"] = f"{T//1000:,}"
N["clean_feed"] = fmt(T - EC.SLUDGE_T, 1000)
N["manure_t"] = fmt(T * REG["feed"]["manure"], 1000)
N["manure_pct"] = f"{REG['feed']['manure']*100:.0f}%"
# nitrogen (Dec 2026): manure nitrogen through one facility and the network
_mt = T * REG["feed"]["manure"]; _nlo, _nc, _nhi = REG["manure_n_kg_t"]
N["manure_n"] = fmt(_mt * _nc / 1000, 100); N["manure_n_rng"] = f"{fmt(_mt*_nlo/1000,100)}–{fmt(_mt*_nhi/1000,100)}"
N["nh4_n"] = fmt(_mt * _nc / 1000 * REG["ammonium_share"], 100)
N["strip_n"] = fmt(_mt * _nc / 1000 * REG["ammonium_share"] * REG["strip_recovery"], 10)
N["strip_as"] = fmt(_mt * _nc / 1000 * REG["ammonium_share"] * REG["strip_recovery"] / 0.212, 100)   # ammonium sulphate is 21.2% N
N["strip_urea"] = fmt(_mt * _nc / 1000 * REG["ammonium_share"] * REG["strip_recovery"] / 0.466, 100)   # urea is 46.6% N
# option: ammonia stripping -> N2O no longer released from that nitrogen on fields (IPCC 2019 EF1 = 1%; 0 if farmers make it up)
_strip_n_t = _mt * _nc / 1000 * REG["ammonium_share"] * REG["strip_recovery"]
N["strip_n2o"] = fmt(_strip_n_t * 0.01 * 44.013 / 28.013 * 265, 100)
N["strip_cost"] = f"{T * 0.85 * 5.8 / 1e6:.1f}"   # EUR M/yr at EUR 5.8 per t digestate (Brienza et al. 2021); digestate ~85% of feed mass
N["strip_eur_t"] = f"€{round(T * 0.85 * 5.8 / (_strip_n_t * 0.01 * 44.013 / 28.013 * 265), -1):,.0f}"
# paper Sec. 10 table: value per tonne of methane (same assumptions as the table note)
def _val(gas, h2, pw, cb):
    heat = 15.4 * gas; chp = 13.9 * (0.40 * pw + 0.45 * 20); bm = 15.4 * (gas + 15)
    split = 250 * h2 + 0.75 * cb - 250 * 12 / 1000 * pw; cred = split + 0.75 * 0.95 * 0.5 * 44.01 / 12.011 * 100
    return dict(heat=heat, chp=chp, bm=bm, split=split, cred=cred)
_V = {"a": _val(40, 3, 90, 950), "b": _val(80, 5, 100, 950), "c": _val(80, 5, 100, 400)}
for col, d in _V.items():
    for k, v in d.items(): N[f"val_{k}_{col}"] = f"€{round(v):,}"
N["val_vs_bm_a"] = f"{(_V['a']['split'] / _V['a']['bm'] - 1) * 100:.0f}%"; N["val_vs_bm_b"] = f"{(_V['b']['split'] / _V['b']['bm'] - 1) * 100:.0f}%"
# what-if 4: top up the torches with cheap fossil gas (turquoise hydrogen): cost per kg H2 before capital, central prices
_fg = {"gas": 30, "power": 100, "cb": 950}
_fg_cost = 15.4 * _fg["gas"] + 250 * (12 + 3) / 1000 * _fg["power"] - 0.75 * 0.95 * _fg["cb"]
N["fg_gas"] = f"€{_fg['gas']}"; N["fg_h2_kg"] = f"€{_fg_cost / 250:.2f}"; N["fg_gas_cost"] = f"€{15.4*_fg['gas']:.0f}"
N["fg_power_cost"] = f"€{250*(12+3)/1000*_fg['power']:.0f}"; N["fg_cb_rev"] = f"€{0.75*0.95*_fg['cb']:.0f}"
# inject vs split (analysis/inject_vs_split.py), t CO2e per t CH4, positive = splitting better
import inject_vs_split as IVS
N["ivs_central"] = f"{IVS.split_minus_inject()['diff']:+.1f}"
N["ivs_urea"] = f"{IVS.split_minus_inject(h2_use='urea')['diff']:+.1f}"
N["ivs_noadd"] = f"{IVS.split_minus_inject(h2_additional=False)['diff']:+.1f}".replace("-", "−")
N["ivs_nofossil"] = f"{IVS.split_minus_inject(f=0)['diff']:+.1f}"
N["ivs_heat"] = f"{IVS.split_minus_inject(h2_use='heat')['diff']:+.1f}"
N["ivs_self"] = f"{IVS.split_minus_inject(h2_use='self')['diff']:+.1f}"
N["ivs_self_nofossil"] = f"{IVS.split_minus_inject(h2_use='self', f=0)['diff']:+.1f}"
N["ivs_low"] = f"{IVS.split_minus_inject(case='low')['diff']:+.1f}"
N["ivs_nofossil_noadd"] = f"{IVS.split_minus_inject(f=0, h2_additional=False)['diff']:+.1f}"
N["nh4_urea"] = fmt(_mt * _nc / 1000 * REG["ammonium_share"] / 0.466, 100)
N["fl_manure_wet"] = f"{122.5e6 / REG['manure_n_kg_t'][2] / 1e6:.0f}–{122.5e6 / REG['manure_n_kg_t'][0] / 1e6:.0f}"   # Mt wet manure implied by 122.5 million kg N (VLM 2023)
N["fl_manure_n"] = f"{REG['total_t'] * REG['feed']['manure'] * _nc / 1e6:.0f}"   # million kg N in the network
N["solids_t"] = fmt(T * 0.15, 1000)
N["solids_dm"] = fmt(T * 0.15 * 0.28, 100)

# ---------- ledger, three site types
L = {s: {k: LG.ledger(REG, LG.CASES[k], s) for k in ("low", "central", "high")} for s in LG.SITES}
p = L["port"]["central"]
N["biogas_m3"] = f"{p['biogas_m3']/1e6:.0f}"            # million m3
N["biogas_per_t"] = f"{p['biogas_m3']/T:.0f}"
N["biogas_per_t_lo"] = f"{L['port']['low']['biogas_m3']/T:.0f}"; N["biogas_per_t_hi"] = f"{L['port']['high']['biogas_m3']/T:.0f}"
N["ch4"] = fmt(p["ch4_t"]); N["ch4_lo"] = fmt(L["port"]["low"]["ch4_t"]); N["ch4_hi"] = fmt(L["port"]["high"]["ch4_t"])
N["h2"] = fmt(p["h2_t"], 10); N["h2_day"] = f"{p['h2_t']/365:.1f}"
N["carbon"] = fmt(p["c_t"]); N["cb_made"] = fmt(p["c_t"] / LG.CB_CARBON)
N["carbon_sold"] = fmt(p["c_t"] * (1 - LG.CASES["central"]["cb_internal_loss"]) / LG.CB_CARBON)   # t carbon black sold
N["carbon_co2"] = fmt(p["c_t"] * 44.01 / 12.011, 1000)
N["co2"] = fmt(p["co2_t"]); N["urea"] = fmt(L["rural"]["central"]["urea_t"], 100)
N["nh3"] = fmt(p["h2_t"] * 34.06 / 6.048, 100)
N["urea_day"] = f"{L['rural']['central']['urea_t']/365:.0f}"; N["nh3_day"] = f"{p['h2_t']*34.06/6.048/365:.0f}"
N["n2_day"] = f"{p['h2_t']*28.0/6.048/365:.0f}"
N["upgrading_nm3h"] = fmt(p["biogas_m3"] / 8000, 100)
N["plasma_gwh"] = f"{p['h2_t']*LG.PLASMA_KWH_PER_KG/1e3:.0f}"
N["compress_gwh"] = f"{p['h2_t']*LG.H2_COMPRESS_KWH_PER_KG/1e3:.0f}"
N["co2cond_gwh"] = f"{p['co2_free']*LG.CO2_COND_MWH_PER_T/1e3:.0f}"
N["other_gwh"] = f"{C['other_gwh']*T/LG.STANDARD_T:.0f}"
N["heatpump_gwh"] = f"{p['heat_pump_gwh']:.1f}"
N["digester_gwh"] = f"{p['digester_gwh']:.1f}"; N["plasma_heat_gwh"] = f"{p['plasma_heat_gwh']:.1f}"
N["heat_gap_gwh"] = f"{max(0, p['digester_gwh']*1.1 - p['plasma_heat_gwh']):.1f}"
N["mw"] = f"{p['gwh']/8.0:.0f}"
for s in LG.SITES:
    c, lo, hi = (L[s][k] for k in ("central", "low", "high"))
    for key, lab in (("R", "rem"), ("A", "avo"), ("E", "emi"), ("net", "net")):
        N[f"{s}_{lab}"] = fmt(c[key]); N[f"{s}_{lab}_rng"] = rng(lo[key], hi[key])
    N[f"{s}_gwh"] = f"{c['gwh']:.0f}"
for item, key in (("Carbon black in durable uses", "cb_dur"), ("Biogenic CO2 to geological storage", "ccs")):
    N[key] = fmt(p["removal"][item]); N[key + "_rng"] = rng(L["port"]["low"]["removal"][item], L["port"]["high"]["removal"][item])
for item, key in (("Hydrogen replacing grey hydrogen", "av_h2"), ("Carbon black replacing furnace black", "av_cb"),
                  ("Manure methane no longer escaping", "av_ch4"), ("Urea replacing fossil urea", "av_urea")):
    src = "rural" if key == "av_urea" else "port"
    N[key] = fmt(L[src]["central"]["avoided"][item]); N[key + "_rng"] = rng(L[src]["low"]["avoided"][item], L[src]["high"]["avoided"][item])
ek = lambda d, pre: next(v for kk, v in d.items() if kk.startswith(pre))
N["em_el"] = fmt(ek(p["emitted"], "Electricity")); N["em_el_rng"] = rng(ek(L["port"]["low"]["emitted"], "Electricity"), ek(L["port"]["high"]["emitted"], "Electricity"))
N["em_ch4"] = fmt(p["emitted"]["Methane lost from the plant"]); N["em_ch4_rng"] = rng(L["port"]["low"]["emitted"]["Methane lost from the plant"], L["port"]["high"]["emitted"]["Methane lost from the plant"])
N["em_truck"] = fmt(p["emitted"]["Trucking feedstock"]); N["em_truck_rng"] = rng(L["port"]["low"]["emitted"]["Trucking feedstock"], L["port"]["high"]["emitted"]["Trucking feedstock"])
N["cb_total"] = fmt(p["removal"]["Carbon black in durable uses"] + p["avoided"]["Carbon black replacing furnace black"], 1000)
# share of all carbon in the biogas (methane + CO2) that a port site keeps out of the air for good
_gas_c = p["ch4_t"] * 12.011 / 16.043 + p["co2_t"] * 12.011 / 44.01
N["gas_c_kept"] = f"{p['R'] / LG.CO2_PER_C / _gas_c * 100:.0f}%"
N["port_rem_k"] = tilde(p["R"]); N["port_avo_k"] = tilde(p["A"]); N["port_net_k"] = tilde(p["net"]); N["port_emi_k"] = tilde(p["E"])
N["ren_emi"] = fmt(L["port"]["high"]["E"], 100)

# network
mix = {"port": 0.3, "rural": 0.4, "park": 0.3}
nf = REG["total_t"] / T
N["facilities"] = f"{nf:.0f}"
net = {k: {key: sum(L[s][k][key] * w for s, w in mix.items()) * nf for key in ("R", "A", "E", "net")} for k in ("low", "central", "high")}
for key, lab in (("R", "rem"), ("A", "avo"), ("E", "emi"), ("net", "net")):
    a_, b_ = sorted((net['low'][key], net['high'][key]))
    N[f"fl_{lab}"] = f"{net['central'][key]/1e6:.1f}"; N[f"fl_{lab}_rng"] = f"{a_/1e6:.1f}–{b_/1e6:.1f}"
share = {k: net[k]["net"] / REG["region_emissions_t"] * 100 for k in net}
N["fl_share"] = f"{share['central']:.1f}%"; N["fl_share_rng"] = f"{share['low']:.1f}–{share['high']:.1f}%"
N["fl_share_round"] = f"~{round(share['central'])}%"

# split vs burn (per standard facility)
ch4 = p["ch4_t"]; h2 = p["h2_t"]; ct = p["c_t"]
burn = ch4 * 44.01 / 16.043 * 1.1
cb = ct * 0.95
split = cb * 0.5 * LG.CO2_PER_C + cb * 0.5 * (C["cb_fossil_t"] / LG.CB_CARBON + LG.CO2_PER_C * C["cb_eol_burn"]) + h2 * C["h2_grey_kg"]
for g, key in ((150, "split_grid"), (0, "split_ren")):
    N[key] = fmt(split - h2 * (LG.PLASMA_KWH_PER_KG + LG.H2_COMPRESS_KWH_PER_KG) / 1000 * g)
N["burn"] = fmt(burn)
N["split_pct"] = f"+{(split - h2*15/1000*150)/burn*100-100:.0f}–{(split)/burn*100-100:.0f}%"

# ---------- economics, standard size
base = {s: {k: EC.economics(s, k) for k in ("low", "central", "high")} for s in LG.SITES}
cred = {s: {k: EC.economics(s, k, credits=EC.CREDIT_PRICES[k]) for k in ("low", "central", "high")} for s in LG.SITES}
for s in LG.SITES:
    c = base[s]["central"]
    lo_, hi_ = EC.capex(s, "central")[1:]
    N[f"{s}_capex_rng"] = f"€{lo_:.1f}–{hi_:.1f}M"; N[f"{s}_capex"] = f"{c['capex']:.1f}"
    N[f"{s}_R"] = m(c["R"]); N[f"{s}_C"] = m(c["C"]); N[f"{s}_ebitda"] = m(c["ebitda"]); N[f"{s}_capch"] = m(c["capital_charge"])
    N[f"{s}_profit"] = sgn(c["profit"]); N[f"{s}_payback"] = f"{c['payback']:.0f}" if math.isfinite(c["payback"]) else "never"
    N[f"{s}_pb1"] = f"{c['payback']:.1f}" if math.isfinite(c["payback"]) else "never"
    N[f"{s}_low"] = sgn(base[s]["low"]["profit"]); N[f"{s}_high"] = sgn(base[s]["high"]["profit"])
    for k in ("low", "central", "high"):
        N[f"{s}_maxf_{k}"] = sgn(base[s][k]["max_feed_price"], 0); N[f"{s}_maxfc_{k}"] = sgn(cred[s][k]["max_feed_price"], 0)
    N[f"{s}_cred"] = m(cred[s]["central"]["K"]); N[f"{s}_cred_profit"] = sgn(cred[s]["central"]["profit"])
    N[f"{s}_cred_pb"] = f"{cred[s]['central']['payback']:.0f}" if math.isfinite(cred[s]['central']['payback']) else "never"
    for item, v in c["revenue"].items():
        key = {"Hydrogen": "rev_h2", "Urea": "rev_urea", "Carbon black": "rev_cb", "Sludge gate fees": "rev_sludge",
               "CO2 to greenhouses": "rev_co2", "Liquid fertiliser and other minor sales": "rev_minor"}.get(item)
        if key: N[f"{s}_{key}"] = m(v) if v else "–"
    for item, v in c["cost"].items():
        key = ("cost_el" if item.startswith("Electricity") else {"Staff": "cost_staff", "Maintenance, insurance, overheads": "cost_maint",
               "Membranes, chemicals, plasma consumables, lab": "cost_cons", "CO2 transport and storage": "cost_ccs",
               "Solid digestate out as soil improver": "cost_dig", "Off-site incineration of sludge solids": "cost_sludge"}.get(item))
        if key: N[f"{s}_{key}"] = m(v) if v else "–"
    N[f"{s}_cost_out"] = m(c["cost"]["Solid digestate out as soil improver"] + c["cost"]["Off-site incineration of sludge solids"])
    N[f"{s}_gwh_e"] = f"{c['gwh']:.0f}"
cp = base["port"]["central"]
N["staff"] = f"{EC.ECON['central']['fte'] * (T/200_000)**0.5:.0f}"
N["capex_all_rng"] = f"€{min(EC.capex(s,'central')[1] for s in LG.SITES):.0f}–{max(EC.capex(s,'central')[2] for s in LG.SITES):.0f}M"
N["capex_pipe_rng"] = f"€{min(EC.capex(s,'central')[1] for s in ('port','park')):.0f}–{max(EC.capex(s,'central')[2] for s in ('port','park')):.0f}M"
N["capex_urea_rng"] = f"€{EC.capex('rural','central')[1]:.0f}–{EC.capex('rural','central')[2]:.0f}M"
N["run_rng"] = f"€{min(base[s]['central']['C'] for s in LG.SITES):.0f}–{max(base[s]['central']['C'] for s in LG.SITES):.0f}M"
N["low_loss_rng"] = f"€{min(-base[s]['low']['profit'] for s in LG.SITES):.0f}–{max(-base[s]['low']['profit'] for s in LG.SITES):.0f}"
N["high_gain_rng"] = f"€{min(base[s]['high']['profit'] for s in LG.SITES):.0f}–{max(base[s]['high']['profit'] for s in LG.SITES):.0f}"
N["maxf_high_rng"] = f"€{min(base[s]['high']['max_feed_price'] for s in LG.SITES):.0f}–{max(base[s]['high']['max_feed_price'] for s in LG.SITES):.0f}"
N["port_ccs_cost"] = m(cp["cost"]["CO2 transport and storage"])
N["ccs_credit_base"] = fmt(cred["port"]["central"]["ledger"]["removal"]["Biogenic CO2 to geological storage"] - cp["ledger"]["co2_free"] * 0.12 / 1000 * 150)
N["cb_price_lever"] = f"{cp['ledger']['c_t']*0.95*100/1e6:.1f}"
N["solid_c_credit"] = f"{p['removal']['Carbon black in durable uses']*135/1e6*0.9 - 0.1:.1f}"
N["battery_500"] = "2–5"
N["fl_carbon"] = fmt(p["c_t"] * 0.95 * REG["total_t"] / T, 10000)

# capital by module at the standard size
slug = {"Anaerobic digesters (x4)": "dig", "Civil works, buffer ponds, battery": "civil", "Mechanical separation and membranes (UF/RO)": "sep",
        "Biogas cleaning and upgrading": "upg", "Plasma torch array": "plasma", "Grid connection and substation": "grid",
        "Hydrogen compressor and pipeline connection": "pipe", "Nitrogen unit (PSA)": "psa", "Haber-Bosch loop": "hb",
        "Urea reactor and granulator": "urea", "CO2 drying, compression, liquefaction and buffer tanks": "co2store",
        "CO2 compression and line to greenhouses": "co2line"}
for site in LG.SITES:
    mods = EC.capex_modules(site, L[site]["central"], T)
    for name, (lo_, hi_) in mods.items():
        N["cx_" + slug[name]] = f"€{lo_:.1f}–{hi_:.1f}M"
    core = [v for k, v in mods.items() if slug[k] in ("dig", "civil", "sep", "upg", "plasma", "grid")]
    N["cx_core"] = f"€{sum(v[0] for v in core):.1f}–{sum(v[1] for v in core):.1f}M"
    dg = [v for k, v in mods.items() if slug[k] in ("dig", "upg")]
    N["cx_dig_upg"] = f"€{sum(v[0] for v in dg):.0f}–{sum(v[1] for v in dg):.0f} million"
um = EC.capex_modules("rural", L["rural"]["central"], T)
N["cx_ureatrain"] = f"€{sum(v[0] for k,v in um.items() if slug[k] in ('psa','hb','urea')):.1f}–{sum(v[1] for k,v in um.items() if slug[k] in ('psa','hb','urea')):.1f}M"

# clean water: liquid fraction ~85% of feed, ~55% recovered as RO permeate, ~80% of that leaves the plant
w = T * 0.85 * 0.55 * 0.8
N["water_m3"] = fmt(w, 10000); N["fl_water"] = f"{w * REG['total_t'] / T / 1e6:.0f}"
N["water_ha"] = f"{w/1500:,.0f}–{w/1000:,.0f}"; N["fl_water_ha"] = f"{w*REG['total_t']/T/1500:,.0f}–{w*REG['total_t']/T/1000:,.0f}"
N["water_people"] = fmt(w / 29.3, 1000); N["fl_water_people"] = fmt(w * REG['total_t'] / T / 29.3, 10000)
# heat balance at the standard size (favourable / central / tough plasma and digester cases)
for k, kwh, fac in (("fav", 15, 39 / 40.5), ("cen", 12, 1.0), ("tough", 10, 68 / 40.5)):
    dg = T * REG["digester_kwh_per_t"] * fac / 1e6; ph = p["h2_t"] * (kwh - 5.2) * 0.6 / 1000
    N[f"heat_{k}_dig"] = f"{dg:.1f}"; N[f"heat_{k}_pl"] = f"{ph:.1f}"; N[f"heat_{k}_bal"] = sgn(ph - dg)
N["heat_cover"] = f"{p['plasma_heat_gwh']/p['digester_gwh']*100:.0f}%"
# optional biochar add-on
bc = {k: EC.biochar_addon(k) for k in ("low", "central", "high")}
N["bc_t"] = fmt(bc["central"]["biochar_t"]); N["bc_removal"] = fmt(bc["central"]["removal"])
N["bc_sales"] = m(bc["central"]["sales"]); N["bc_credits"] = m(bc["central"]["credits"]); N["bc_capex"] = m(bc["central"]["capex"])
N["bc_drying"] = f"{bc['central']['drying']:.0f}"; N["bc_gap"] = f"{bc['central']['heat_gap']:.0f}"
N["bc_net"] = sgn(bc["central"]["net"]); N["bc_net_rng"] = f"{sgn(bc['low']['net'])} to {sgn(bc['high']['net'])}"
N["dig_cost"] = m(T * 0.15 * 10 / 1e6)

# gate fee
g = {s: EC.economics(s, "central", feed_price=-15) for s in LG.SITES}
N["gate15"] = m(15 * (T - EC.SLUDGE_T) / 1e6)
for s in LG.SITES:
    N[f"{s}_gate_profit"] = sgn(g[s]["profit"]); N[f"{s}_gate_pb"] = f"{g[s]['payback']:.1f}"
gc = EC.economics("port", "central", feed_price=-15, credits=dict(bioccs=200, solid_c=0))
N["port_gate_cred_profit"] = sgn(gc["profit"]); N["port_gate_cred_pb"] = f"{gc['payback']:.1f}"

# levers
for s in LG.SITES:
    b = base[s]["central"]["profit"]
    for lab, d in EC.LEVERS:
        key = {"Gate": "gate", "Hydrogen": "h2", "Power": "power", "BioCCS": "ccs"}[lab.split(" ")[0]]
        dv = EC.with_levers(s, [(lab, d)])["profit"] - b
        N[f"{s}_lev_{key}"] = sgn(dv) if abs(dv) > 0.05 else "–"
    a = EC.with_levers(s, EC.LEVERS); sc = EC.with_levers(s, EC.LEVERS, solid_c=135)
    N[f"{s}_lev_all"] = sgn(a["profit"]); N[f"{s}_lev_pb"] = f"{a['payback']:.1f}"; N[f"{s}_lev_sc"] = sgn(sc["profit"])
N["lev_all_rng"] = f"€{min(EC.with_levers(s, EC.LEVERS)['profit'] for s in LG.SITES):.0f}–{max(EC.with_levers(s, EC.LEVERS)['profit'] for s in LG.SITES):.0f}"
N["lev_pb_rng"] = f"{min(EC.with_levers(s, EC.LEVERS)['payback'] for s in LG.SITES):.0f}–{max(EC.with_levers(s, EC.LEVERS)['payback'] for s in LG.SITES):.1f}"
N["lev_gate"] = N["port_lev_gate"]; N["lev_h2"] = N["port_lev_h2"]; N["lev_power"] = N["port_lev_power"]; N["lev_ccs"] = N["port_lev_ccs"]

# per tonne removed (port)
pt = EC.per_tonne_removed()
N["per_t_rev"] = f"€{pt['revenue_per_t']:.0f}"; N["per_t_share"] = f"{pt['share_covered']*100:.0f}%"
N["per_t_gap"] = f"€{pt['gap_per_t']:.0f}"; N["per_t_gap_net"] = f"€{round(pt['gap_per_net_t'], -1):.0f}"
N["port_loss"] = m(-cp["profit"])
# cautious case: carbon for concrete, asphalt and soil sold at filler prices (EC.FILLER)
with EC.filler_prices():
    ptf = EC.per_tonne_removed(); cf = {s_: EC.economics(s_, "central") for s_ in LG.SITES}
    N["fill_lev_port"] = f"{EC.with_levers('port', EC.LEVERS)['profit']:+.1f}"
N["fill_price"] = f"€{EC.FILLER['central']}"
N["fill_per_t_gap"] = f"€{ptf['gap_per_t']:.0f}"; N["fill_per_t_gap_net"] = f"€{round(ptf['gap_per_net_t'], -1):.0f}"
for s_ in LG.SITES: N[f"fill_{s_}_profit"] = f"{cf[s_]['profit']:+.1f}".replace("-", "−")

# size curve
sizes = [100_000, 200_000, 400_000, 600_000, 800_000]
sc = {c["T"]: c for c in EC.size_curve("port", sizes=sizes)}
EC.ECON["central"] = dict(EC.ECON["central"], h2=4.7, power=80)
scl = {c["T"]: c for c in EC.size_curve("port", sizes=sizes, feed_price=-15, credits=dict(bioccs=200, solid_c=0))}
EC.ECON["central"]["h2"] = 4.0; EC.ECON["central"]["power"] = 100
for T_ in sizes:
    k = f"{T_//1000}k"
    N[f"sz_{k}_ch4"] = fmt(sc[T_]["ch4"]); N[f"sz_{k}_capex"] = f"{sc[T_]['capex']:.0f}"
    N[f"sz_{k}_base"] = sgn(sc[T_]["profit"]); N[f"sz_{k}_lev"] = sgn(scl[T_]["profit"])
    N[f"sz_{k}_trk"] = f"{sc[T_]['transport']*1e6/T_:.1f}"; N[f"sz_{k}_km"] = f"{sc[T_]['km']:.0f}"
    N[f"sz_{k}_trucks"] = f"{T_/27/250:.0f}"; N[f"sz_{k}_levpt"] = sgn(scl[T_]["per_t"], 0)
N["trucks_day"] = f"{T/27/250:.0f}"; N["haul_km"] = f"{EC.haul(T)['km']:.0f}"
N["meth_size"] = fmt(8_000 / (p["ch4_t"] / T), 1000)

# hub
h = EC.hub_and_spoke("central")
N["hub_split"] = f"€{h['split_eur_mwh']:.0f}"; N["hub_spoke"] = f"€{h['spoke_cost_eur_mwh']:.0f}"; N["hub_cost"] = f"€{h['hub_eur_mwh']:.0f}"
N["hub_margin"] = f"€{h['system_margin_eur_mwh']:.0f}"; N["hub_spokes"] = f"{h['n_spokes']:.0f}"; N["hub_mw"] = f"{h['hub_power_gwh']/8:.0f}"
N["hub_capex"] = f"€{round(h['hub_capex'], -1):.0f}M"; N["spoke_km"] = f"{h['spoke_haul_km']:.0f}"
gi = EC.giant_antwerp()
N["giant_trucks"] = fmt(gi["truckloads_per_workday"], 50); N["giant_meur"] = f"{gi['transport_meur']:.0f}"; N["giant_co2"] = fmt(gi["truck_co2_t"], 1000)

# hydrogen offtake routes (per standard facility)
H2 = p["h2_t"]; NH3 = H2 * 34.06 / 6.048; UREA = H2 / 6.048 * 60.06
routes = {"pipe": (H2, 3000, 5000, 0.5, 1.5, 3.0, 0.6), "nh3": (NH3, 550, 750, 8.1, 12.6, 0.6, 0.7), "urea": (UREA, 550, 700, 22.1, 30.4, 0.45, 0.7)}
for k, (t, plo, phi, clo, chi, mwh, ex) in routes.items():
    f_ = (p["ch4_t"] / 8000) ** ex
    clo, chi = clo * f_, chi * f_
    cost = mwh * t * 100 / 1e6 + (clo + chi) / 2 * (0.10 + 0.03)
    N[f"rt_{k}_capex"] = f"€{clo:.1f}–{chi:.1f}M"; N[f"rt_{k}_rev"] = f"€{t*plo/1e6:.1f}–{t*phi/1e6:.1f}M"
    N[f"rt_{k}_net"] = f"€{t*plo/1e6-cost:.1f}–{t*phi/1e6-cost:.1f}M"; N[f"rt_{k}_kg"] = f"€{t*plo/H2/1000:.2f}–{t*phi/H2/1000:.2f}"
N["urea_capex_save"] = f"€{(22.1*(p['ch4_t']/8000)**0.7):.0f}–{(30.4*(p['ch4_t']/8000)**0.7):.0f} million"

# value of methane per facility
for key, v in (("heat", 15.4 * 80), ("biomethane", 15.4 * 95), ("split", 250 * 5 + 0.75 * 950 - 250 * 12 / 1000 * 100)):
    N[f"fac_{key}"] = f"€{v * p['ch4_t'] / 1e6:.1f}M"

# raw numbers for the calculator on /economics (JavaScript mirrors economics.economics, central case)
for s_ in LG.SITES:
    c = base[s_]["central"]; Lc = c["ledger"]
    N[f"js_{s_}"] = (f"capex:{c['capex']:.2f},gwh:{c['gwh']:.2f},ship:{(Lc['removal']['Biogenic CO2 to geological storage']/0.9):.0f},"
                     f"store:{Lc['removal']['Biogenic CO2 to geological storage']:.0f},use:{(Lc['co2_t']*0.9 if LG.SITES[s_]['co2']=='use' else 0):.0f},urea:{Lc['urea_t']:.0f}")
# capital per machine group for the "machine prices" sliders (central, scaled; sums to capex)
GROUPS = {"dig": ("Anaerobic digesters (x4)", "Civil works, buffer ponds, battery", "Mechanical separation and membranes (UF/RO)", "Grid connection and substation"),
          "upg": ("Biogas cleaning and upgrading",), "pl": ("Plasma torch array",),
          "ur": ("Nitrogen unit (PSA)", "Haber-Bosch loop", "Urea reactor and granulator")}
for s_ in LG.SITES:
    c = base[s_]["central"]
    mods = {k: (lo + hi) / 2 for k, (lo, hi) in EC.capex_modules(s_, c["ledger"], LG.FLANDERS["facility_t"]).items()}
    g = {k: sum(mods.get(n, 0) for n in names) for k, names in GROUPS.items()}
    g["oth"] = sum(mods.values()) - sum(g.values())
    f_ = c["capex"] / sum(mods.values())
    N[f"js_{s_}"] += ",cxg:[" + ",".join(f"{g[k]*f_:.2f}" for k in ("dig", "upg", "pl", "ur", "oth")) + "]"
# per-size data for the calculator's facility-size slider (central case, same code as economics.economics)
SIZES = [100_000, 150_000, 200_000, 250_000, 300_000, 400_000, 500_000, 600_000, 800_000, 1_000_000]
SZ = []
for T in SIZES:
    z = {"T": T}
    for s_ in LG.SITES:
        x = EC.economics(s_, "central", feed_t=T); Lx = x["ledger"]
        mods = {k: (lo + hi) / 2 for k, (lo, hi) in EC.capex_modules(s_, Lx, T).items()}
        g = {k: sum(mods.get(n, 0) for n in names) for k, names in GROUPS.items()}
        g["oth"] = sum(mods.values()) - sum(g.values()); f_ = x["capex"] / sum(mods.values())
        st = Lx["removal"]["Biogenic CO2 to geological storage"]
        z[s_] = dict(capex=round(x["capex"], 2), gwh=round(Lx["gwh"], 2), ship=round(st / 0.9), store=round(st),
                     use=round(Lx["co2_t"] * 0.9 if LG.SITES[s_]["co2"] == "use" else 0), urea=round(Lx["urea_t"]),
                     cxg=[round(g[k] * f_, 2) for k in ("dig", "upg", "pl", "ur", "oth")])
        if s_ == "port":
            z.update(H2=round(Lx["h2_t"], 1), CB=round(Lx["c_t"] * (1 - LG.CASES["central"]["cb_internal_loss"]) / LG.CB_CARBON), DUR=round(Lx["removal"]["Carbon black in durable uses"]),
                     STAFF=round(x["cost"]["Staff"], 3), CONS=round(x["cost"]["Membranes, chemicals, plasma consumables, lab"], 3),
                     DIG=round(x["cost"]["Solid digestate out as soil improver"], 3),
                     MINOR=round(x["revenue"]["Liquid fertiliser and other minor sales"], 3), CLEAN=T - EC.SLUDGE_T, km=round(x["haul_km"]),
                     SLF=round(x["revenue"]["Sludge gate fees"], 3), SLO=round(x["cost"]["Off-site incineration of sludge solids"], 3))
    SZ.append(z)
N["js_sizes"] = json.dumps(SZ, separators=(",", ":"))
T = REG["facility_t"]   # restore: the size loop above reuses T
N["js_size_std"] = str(SIZES.index(LG.FLANDERS["facility_t"]))
N["js_h2"] = f"{p['h2_t']:.1f}"; N["js_cb"] = f"{p['c_t']*0.95:.0f}"; N["js_dur"] = f"{p['removal']['Carbon black in durable uses']:.0f}"
N["js_staff"] = f"{cp['cost']['Staff']:.3f}"; N["js_cons"] = f"{cp['cost']['Membranes, chemicals, plasma consumables, lab']:.3f}"
N["js_dig"] = f"{cp['cost']['Solid digestate out as soil improver']:.3f}"; N["js_minor"] = f"{cp['revenue']['Liquid fertiliser and other minor sales']:.3f}"
N["js_clean"] = f"{T-EC.SLUDGE_T}"
N["js_ch4k"] = f"{p['ch4_t']/1000:.2f}"

# ---------------------------------------------------------------- Dec 10: model questions
_c = LG.CASES["central"]; _base = L["port"]["central"]
# catch crops / grass instead of part of the manure (10% of the wet feed moves from manure to residue-like crops)
_cc = LG.ledger(LG.region(REG, feed=dict(manure=REG["feed"]["manure"] - 0.10, residues=REG["feed"]["residues"] + 0.10, sludge=REG["feed"]["sludge"])), _c, "port")
N["cc_gas_pct"] = f"{(_cc['ch4_t'] / _base['ch4_t'] - 1) * 100:.0f}%"
N["cc_rem"] = fmt(_cc["R"], 1000); N["cc_net"] = fmt(_cc["net"], 1000)
# when gas is dear: biomethane into the grid vs splitting, per tonne of methane (central carbon black and power)
_e = EC.ECON["central"]; _go = 15; _hhv = 15.4
def _split(h2):  # EUR per t CH4: 250 kg H2, 95% of 750 kg carbon sold, 15 MWh/t... plasma 12 + compression 3 kWh per kg H2
    return 250 * h2 + 0.75 * 0.95 * _e["cb"] - 250 * (12 + 3) / 1000 * _e["power"]
for h2 in (4, 5):
    N[f"flex_split_{h2}"] = f"€{fmt(_split(h2), 10)}"
    N[f"flex_ttf_{h2}"] = f"€{_split(h2) / _hhv - _go:.0f}"
N["flex_per_kg"] = f"€{250 / _hhv:.0f}"
# a network with more rural (urea) sites
_n = REG["total_t"] / T
for name, mix in (("mix_base", {"port": 0.3, "rural": 0.4, "park": 0.3}), ("mix_rural", {"port": 0.2, "rural": 0.6, "park": 0.2})):
    N[name + "_net"] = f"{sum(L[s]['central']['net'] * w for s, w in mix.items()) * _n / 1e6:.2f}"
    N[name + "_rem"] = f"{sum(L[s]['central']['R'] * w for s, w in mix.items()) * _n / 1e6:.2f}"
    N[name + "_profit"] = f"{sum(EC.economics(s, 'central')['profit'] * w for s, w in mix.items()) * _n:.0f}"
    N[name + "_profit_abs"] = f"{abs(sum(EC.economics(s, 'central')['profit'] * w for s, w in mix.items()) * _n):.0f}"
    N[name + "_urea"] = fmt(mix["rural"] * _n * float(N["urea"].replace(",", "")), 10000)

# green urea premium (Dec 10): extra EUR per tonne buyers pay for urea made without fossil gas
for _p in (50, 100):
    _x = EC.with_levers("rural", [("premium", dict(urea_premium=_p))])
    N[f"up_{_p}_gain"] = f"+{_x['profit'] - EC.economics('rural', 'central')['profit']:.1f}"
    N[f"up_{_p}_profit"] = f"{_x['profit']:+.1f}"
    N[f"up_{_p}_lev"] = f"{EC.with_levers('rural', EC.LEVERS + [('premium', dict(urea_premium=_p))])['profit']:+.1f}"
N["up_breakeven"] = f"€{-EC.economics('rural', 'central')['profit'] * 1e6 / float(N['urea'].replace(',', '')):.0f}"

out = pathlib.Path(__file__).resolve().parent / "numbers.json"
# absolute shortfalls for prose
for _s in ("rural","park"):
    _v=EC.economics(_s,"central")["profit"]
    N[f"{_s}_loss_abs"]=f"{abs(_v):.1f}"
out.write_text(json.dumps(N, indent=1, ensure_ascii=False, sort_keys=True))
if __name__ == "__main__":
    for k in sorted(N): print(f"{k:24s} {N[k]}")
