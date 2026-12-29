<div class="cover" markdown="1">

# Elementals Recycling

<p class="subtitle">Returning Waste to Its Elemental Form</p>

<p class="subsub">A Blueprint for Permanent Carbon Storage and Nutrient Recovery from Municipal, Industrial, and Agricultural Waste</p>

<p class="byline">Author: Danny Eskens | First published: July 9, 2026 | Revised draft v1.7: December 2026</p>

<p class="notice">Prepared for review. All mass-balance, equipment-sizing, and economic figures in this document are engineering projections (Class 5) pending pilot-scale validation as described in Section 12.</p>

</div>

<div class="abstract" markdown="1">

## Abstract

Organic waste is usually a carbon source: when manure, crop residues and food waste rot, or when their biogas is burned, their carbon returns to the air. This paper describes how the same waste can become a carbon sink. Biogenic methane is too valuable to burn. The Elementals Recycling Facility (ERF) digests the dry, gas-rich part of farm waste (the thick fraction of separated slurry, solid cattle manure and poultry manure) together with green waste and, instead of burning the biogas, splits its methane into solid carbon and hydrogen by methane pyrolysis (CH₄ → C + 2H₂), here with plasma torches. The carbon is sold as carbon black or kept in concrete, asphalt and soil; the hydrogen becomes green urea at rural sites or goes by pipeline to industry; the biogas CO₂ is stored underground or bound in urea; and the nutrients in the digestate return to the land. An optional sludge line can digest sewage sludge and fits around Flanders' new sludge mono-incinerator; the standard ERF takes no sludge.

A carbon ledger that keeps permanent removal, avoided emissions and the ERF's own emissions strictly apart gives, for a port ERF of {{feed}} tonnes of feed a year (about {{feed_dm}} dry matter), about {{port_rem}} tonnes of CO₂ booked as removal in the model and {{port_avo}} tonnes avoided, against {{port_emi}} tonnes emitted: a net benefit of about {{port_net}} tonnes CO₂e a year (range {{port_net_rng}}). The removal is about {{ccs}} tonnes of stored biogenic CO₂, which can be certified, plus about {{cb_dur}} tonnes for carbon black in concrete, asphalt and soil, for which no certification route exists yet (soil has the weakest case: carbon black has no field trials in soil). About {{gas_c_kept}} of all the carbon in the biogas is booked as staying out of the air; certification of the carbon-black part is pending. Compared with injecting the same biomethane into the gas grid, splitting does better by about {{ivs_central}} tonnes CO₂e per tonne of methane when the hydrogen replaces fossil hydrogen ({{ivs_urea}} as green urea); it does worse ({{ivs_noadd}}) only if clean hydrogen would be made anyway while fossil gas remains in the grid.

The ERF needs an estimated {{capex_all_rng}} of capital (Class 5) and earns €{{port_R}}–{{rural_R}} million a year from its products at central prices. Prices are set for the long run, not at one month's market: gas at {{p_gas}} a MWh, which puts hydrogen at {{p_h2}} a kg and urea at {{p_urea}} a tonne. With every form of support switched off, no site type then covers an 8% return on capital (rural {{rural_profit}}, industrial park {{park_profit}}, port {{port_profit}} million euros a year); a rural site breaks even with gas above about {{rural_be_gas}} a MWh, an industrial park above {{park_be_gas}} and a port site above {{port_be_gas}}. Four ordinary levers (a modest gate fee, a hydrogen price that shares the buyer's saved carbon permits, a renewable power contract and, at port sites, removal credits) turn this into a profit of {{lev_all_rng}} million a year. Flanders has about {{avail_t}} million tonnes of such feed a year, enough for about {{facilities}} ERFs removing about {{fl_rem}} million tonnes of CO₂ a year (net benefit about {{fl_net}} million tonnes); farm digesters sending their gas through the grid could add about {{t1_rem}} million tonnes of removal. Per tonne of CO₂ removed, a port ERF still needs about {{per_t_gap}} after product sales ({{fill_per_t_gap}} if the carbon for concrete, asphalt and soil only fetches filler prices), against about $670 for direct air capture.

The decisive unknown is the carbon: its grade, buyers and price. Phase 1 therefore proves the carbon black before any plant is built; Phase 2 is a pilot splitting one tonne of methane a day at an existing biogas plant. All figures are early engineering projections, computed in open code, and require pilot data and a full life-cycle assessment.

</div>

## 1. Introduction: From Carbon Source to Carbon Sink

Plants take CO₂ from the air. When the plants, or the manure and food waste made from them, rot or are burned, that carbon goes back. Biogas plants capture part of it as methane, but in nearly every case the methane is then burned, for heat, power or as biomethane in the gas grid, and its carbon returns to the air within days. This blueprint starts from a different idea: biogenic methane is too valuable to burn. Split it, keep the carbon solid, use the hydrogen where fossil hydrogen is used today, and return the nutrients to the land.

The nutrient side builds on years of work by Ghent University and the Biorefine Cluster Europe, who showed that digestate is a source of bio-based fertiliser, recovered nitrogen and clean water. The carbon side builds on methane pyrolysis, a reaction known for a century that several companies now run with electricity: thermal plasma (HiiROC in the UK, Monolith in the United States, Graforce in Germany), microwave plasma (Levidian in the UK, Aurora Hydrogen in Canada), an iron-ore catalyst (Hazer in Australia), electrically heated reactors (BASF with ExxonMobil) and molten metal or salt (Molten Industries, Graphitic Energy). None of them works with us. This blueprint uses thermal plasma as its reference because carbon black has the largest existing market, but it does not depend on one supplier.

Nothing here is a new invention. What the blueprint adds is the combination, digestion, gas cleaning, methane splitting, nutrient recovery and CO₂ handling in one ERF, and an honest account of what it does for the climate and what it costs. That account keeps three boxes apart: carbon removed from the air for a century or more, fossil emissions avoided, and the ERF's own emissions. Only the first can ever earn a removal credit.

Flanders is the first region worked out, and the body of this paper is written for it. Other regions follow as short annexes (Annex A: Denmark; Annex B: California); the core, the chemistry and the carbon ledger method are the same everywhere. It has a large manure nitrogen surplus, a dense gas and hydrogen network, a port with CO₂ storage plans and industrial hydrogen users, and a great deal of manure, most of it water. The network is built from what Flanders really has: about {{avail_t}} million tonnes a year of dry manure solids and green waste at the ERFs, and later gas from farm digesters (Section 8). Section 2 describes the ERF, Sections 3–6 the processes, Section 7 the capital costs, Section 8 the carbon ledger and the comparison with injecting biomethane, Section 10 the economics, and Section 12 the phased rollout. Every number in this paper is produced by code that anyone can read and run.

## 2. Inside an ERF

The ERF is a large biogas and processing plant for organic waste. It runs on grid electricity, bought where possible under a contract for new wind or solar power (Section 10, Power Supply); a battery in the civil-works budget smooths short dips and price peaks but does not make the ERF independent of the grid. Who owns and finances an ERF, private investors, public bodies or both, is still open.

The standard ERF takes only clean feedstock: {{feed}} tonnes a year on the clean line. Sewage sludge is an optional module: it must never mix with farm feedstock, because under VLAREMA mixing would turn the whole digestate into waste that farmers can no longer use. Where a site adds it, the sludge replaces part of the clean feed, so the total stays at {{feed}} tonnes, and the ERF runs two separate lines, each with its own digesters:

- **The clean line ({{feed}} tonnes a year in a standard ERF; 10,000 tonnes less where the sludge line is added):** several modular digesters for dry feed (plug flow, or with digestate liquid recirculated) take the thick fraction of separated pig and cattle slurry, solid cattle manure, poultry manure, fine green waste and roadside grass. Whole slurry is not trucked to the ERF: it is best digested near the farm, and its gas can reach the ERF through the gas grid (Section 8). With several digesters, one can be taken offline for maintenance while the others keep the gas flowing.
- **The optional sludge line (10,000 tonnes a year, in place of 10,000 tonnes of clean feed):** one smaller, physically separate digester takes municipal sewage sludge, co-fed with roadside grass to balance its carbon-to-nitrogen ratio and avoid ammonia inhibition; the 10,000 tonnes include the grass. While this digester is down for maintenance, the sludge goes to another treatment plant. Section 4 describes this line.

<figure class="fig"><img src="img/erf-flow.jpg" alt="Flow diagram of an ERF: manure solids and green waste feed the clean-line digesters, and as an option gas from farm digesters reaches the plasma torches through the grid; sewage sludge can feed an optional isolated digester. Biogas is cleaned into biogenic CO₂ and methane; plasma splits the methane into hydrogen and solid carbon. Hydrogen goes to a pipeline or, with nitrogen from the air, to ammonia and urea; CO₂ goes to urea, storage or other uses. Digestate gives clean water and solid digestate; the sludge line gives struvite."><figcaption>Figure 1. How an ERF works. Green: clean line and its products. Grey: the separate sludge line. Blue: gas and the plasma split. Dashed lines are options and choices made per site: farm gas from the grid, hydrogen to a pipeline or to ammonia and urea, CO₂ to urea, storage or other uses. The sludge line's struvite is a small stream; most sludge phosphorus is recovered at the Ghent mono-incinerator. An interactive version is on the home page of elementalsrecycling.org.</figcaption></figure>

Organic waste goes into the digesters, which give two streams. The biogas is cleaned and upgraded, which separates nearly pure biogenic CO₂ from the biomethane. The biomethane is split by plasma into carbon black and hydrogen. The hydrogen is sold into a pipeline or made into urea, depending on the site (Section 6); the CO₂ goes into urea, to permanent storage or to other uses. The digestate is separated mechanically: the phosphorus-rich solids are exported or composted as a soil improver, and the liquid is filtered into liquid fertiliser and clean water.

### Mechanical Separation and the Nutrient Split

After 30 to 40 days in the digesters, the clean line's digestate is separated by a screw press or centrifuge into two fractions:

- **The solid fraction (about {{solids_out_pct}} of the feed mass with dry feed):** about {{solids_t}} tonnes a year at roughly 28% dry matter, rich in organic matter and structural phosphorus. Because Flanders has a phosphorus surplus, it is hygienised and exported, or composted (the digested green waste goes back to composters, so compost is still made). This costs about {{dig_price}} a tonne, as exporting the thick fraction costs farmers today, and it is one of the largest running costs. Phosphorus recovery and hydrothermal carbonisation are options; pyrolysis to biochar (about {{bc_t}} tonnes a year) is an optional add-on, no longer part of the base design (December 2026; see Section 3 and Section 10).
- **The liquid fraction (the rest, a modest stream with dry feed):** rich in dissolved ammonium and potassium. It goes through ultrafiltration (UF) and reverse osmosis (RO), which concentrate it into liquid fertiliser.

The biomethane from both lines is pooled for upgrading and splitting, but their digestates stay separate at all times.

## 3. Plasma Methane Splitting and the Heat Balance

### Pre-Conditioning: The Biogas Upgrading Train

Raw biogas is wet and carries hydrogen sulphide (H₂S) and siloxanes. Fed straight into the plasma unit, these would corrode parts, upset the arc and leave silica deposits.

The gas is therefore cleaned first. It is chilled to remove water, then passed through a biological trickling filter that removes sulphur. Volatile organic compounds and siloxanes are taken out in an adsorption filter. That filter could use the ERF's own carbon black and save buying activated carbon, but only if the pilot shows it works well enough; otherwise activated carbon is used (Section 4).

Finally, a membrane unit separates the CO₂ (for urea, storage or other uses) from the biomethane, which leaves at 98–99% purity for splitting.

The step that turns a biogas plant into a carbon sink is methane pyrolysis. The reference design uses modular plasma torches; HiiROC calls its version Thermal Plasma Electrolysis, and other suppliers use microwave plasma, catalysts or electrically heated reactors (Section 1). The ERF needs a splitting unit, not a particular brand.

Two facts from the developers matter most for the ERF. First, biogas from sewage sludge has already been split: Hazer's demonstration plant near Perth runs on it, sized for 100 tonnes of hydrogen a year [35], and Levidian tested its microwave unit on United Utilities' sludge biogas in 2022 [36]. Both are at demonstration scale. Second, Monolith, the only plant that reached commercial scale making carbon black from methane, switched its feed from natural gas to carbon black oil in 2025 and dropped its planned ammonia plant, according to its own February 2026 handout to local residents [37]. Making carbon black of the grade buyers want from methane alone is the hard part, which is why Phase 1 tests the carbon's grade before anything is built. The website keeps a dated table of all developers and where they stand.

Running on electricity, the torches split the methane into hydrogen gas and solid carbon black:

<p class="equation">CH₄ → C(s) + 2H₂</p>

No CO₂ is formed in the split. The hydrogen goes on to a pipeline or the urea section; the carbon black is sold, apart from a small part used in the ERF's own filters.

By mass, this reaction splits methane into approximately 75% carbon and 25% hydrogen: about {{carbon}} tonnes of carbon a year and {{h2}} tonnes of green hydrogen from the ERF's {{ch4}} tonnes of methane. Carbon black is not pure carbon, but nearly: it is typically 97% carbon or more [50], and carbon made from methane in a microwave plasma measured 99.4% [51]. We assume 97%, the cautious end, so the carbon makes about {{cb_made}} tonnes of carbon black; Phase 1 measures the real purity. About 5% is used in the ERF's own filters, leaving about {{carbon_sold}} tonnes to sell. The carbon ledger always counts tonnes of carbon (converted to CO₂ at 44/12); prices always apply to tonnes of carbon black.

### How Much Gas Is in a Tonne of Waste?

It depends almost entirely on the water. Liquid pig slurry gives roughly 15–36 m³ of biogas per tonne and cattle slurry 16–25, because both are about 90% water; trucking that water to a central plant costs more than its gas is worth. The first edition assumed about 100 m³ per tonne for a mix that was half manure and half crop residues and household organics; in December 2026 it turned out that neither the 8.44 million tonnes the network was sized for nor that mix had a source, and that the energy-rich food-industry residues are already used by existing Flemish digesters (ILVO MONBIO). The model was therefore rebuilt stream by stream (analysis/ledger.py, STREAMS).

The ERF takes the dry part. Flemish pig farmers already separate much of their slurry, mostly with a centrifuge; the thick fraction holds most of the phosphorus (about 18 kg P₂O₅ per tonne) and is exported, largely to France, at the farmer's cost [52]. Together with solid cattle manure, poultry manure, fine green waste and roadside grass, that gives about **{{biogas_per_t}} m³ of biogas per tonne** (range {{biogas_per_t_lo}}–{{biogas_per_t_hi}}) and {{ch4}} tonnes of methane at the standard size:

| Stream | Share of feed | Dry matter | Biogas, m³/t | Flanders, Mt/yr (range) | Price, central |
|---|---|---|---|---|---|
| {{st_pig_thick_label}} | {{st_pig_thick_share}} | {{st_pig_thick_dm}} | ~{{st_pig_thick_biogas}} | {{st_pig_thick_avail}} ({{st_pig_thick_avail_rng}}) | {{st_pig_thick_price}} |
| {{st_cattle_thick_label}} | {{st_cattle_thick_share}} | {{st_cattle_thick_dm}} | ~{{st_cattle_thick_biogas}} | {{st_cattle_thick_avail}} ({{st_cattle_thick_avail_rng}}) | {{st_cattle_thick_price}} |
| {{st_cattle_solid_label}} | {{st_cattle_solid_share}} | {{st_cattle_solid_dm}} | ~{{st_cattle_solid_biogas}} | {{st_cattle_solid_avail}} ({{st_cattle_solid_avail_rng}}) | {{st_cattle_solid_price}} |
| {{st_poultry_label}} | {{st_poultry_share}} | {{st_poultry_dm}} | ~{{st_poultry_biogas}} | {{st_poultry_avail}} ({{st_poultry_avail_rng}}) | {{st_poultry_price}} |
| {{st_green_label}} | {{st_green_share}} | {{st_green_dm}} | ~{{st_green_biogas}} | {{st_green_avail}} ({{st_green_avail_rng}}) | {{st_green_price}} |
| {{st_roadside_label}} | {{st_roadside_share}} | {{st_roadside_dm}} | ~{{st_roadside_biogas}} | {{st_roadside_avail}} ({{st_roadside_avail_rng}}) | {{st_roadside_price}} |

<p class="note">Compositions: BDB Mestwegwijzer 2024 and VLM standard values. Methane per kg of organic matter: pressed pig-slurry fibre 161 L/kg VS (Asam et al. 2011), solid and poultry manure from Saxon (LfULG) reference values, roadside grass 222 L/kg VS (Price-Allison et al. 2020); green-waste yields and the cattle thick-fraction and solid-manure volumes are assumptions. Availability from VLM 2023 manure nitrogen (122.5 million kg) and OVAM green-waste monitoring. Prices: a Dutch pig farmer pays about €17/t to export hygienised thick fraction; Cooperl in France pays farmers €20/t for fresh solids; municipalities pay composters €24–36/t [53]; Danish plants pay about €3.5/t for solid manure. Yields [54].</p>

Separation has a cost: the thick fraction catches about half of the slurry's organic matter, and the more fibrous half; the thin fraction keeps much of the rest, with most of the nitrogen. That is why whole slurry is best digested at or near the farm (Section 8). The yield can be raised with known practice: collecting manure fresh, before it loses gas in barn pits (Danish measurements found 28–43% of the degradable organic matter already lost in the pits by sampling time), which also cuts methane emissions; pretreatment of straw-rich manure and grass; longer retention with a covered after-digester; and stable temperature, trace elements and steady feeding. The economics use the central value.

One caution belongs here. The dry mix is rich in nitrogen: about {{feed_n_kg}} kg per tonne, {{poultry_n_pct}} of it from the poultry manure. If nothing were removed or diluted, the digestate would hold roughly {{tan_est}} g of ammonium nitrogen per kg, while reviews put the onset of ammonia inhibition at 1.5–7 g per litre, and above about 3 g for poultry manure [60]. An ERF will therefore have to cap the poultry share per digester, add process water, or strip ammonia from the recirculated liquid (Section 5); since December 2026 the economics (Section 10) include side-stream stripping of all digestate at about €{{strip_cost}} million a year, which would bring the level down to about {{tan_strip}} g; halving the poultry manure instead would cost {{alt_ch4_pct}} of the gas and still leave about {{alt_tan}} g. The pilot must measure what is really needed.

### The Parasitic Energy Load and the Heat Balance

Splitting methane is endothermic: the reaction itself absorbs about 74.8 kJ per mole of methane, equivalent to roughly 5.2 kWh per kilogram of hydrogen. The plasma torches therefore draw a large, steady electrical load. At an assumed 12 kWh per kilogram of hydrogen (HiiROC states its process needs about one fifth of the electricity of water electrolysis), an ERF producing {{h2}} tonnes of hydrogen uses around {{plasma_gwh}} GWh of electricity a year for the split alone.

The part of that electricity that is not stored in the products leaves the torches as high-temperature heat, which is recovered by heat exchangers. In the base design this heat has one job: warming the digester feed to a steady mesophilic (37°C) temperature and covering tank losses. The first edition also dried the solid digestate for pyrolysis; that dryer and the pyrolysis unit have been taken out of the base design (December 2026), because drying would take more than twice as much heat as the digesters while biochar sales are small (Section 10).

| Heat balance, GWh per year | Favourable | Central | Tough |
|---|---|---|---|
| Warming the digesters | {{heat_fav_dig}} | {{heat_cen_dig}} | {{heat_tough_dig}} |
| Recoverable plasma heat (60% of losses) | {{heat_fav_pl}} | {{heat_cen_pl}} | {{heat_tough_pl}} |
| **Balance over the year** | **{{heat_fav_bal}}** | **{{heat_cen_bal}}** | **{{heat_tough_bal}}** |

<p class="note">Favourable: 15 kWh/kg plasma, mesophilic. Central: 12 kWh/kg, mesophilic. Tough: 10 kWh/kg, thermophilic (55°C, 45 K temperature rise). Digester losses 20–30% on top of feed heating. Calculation: analysis/ledger.py in the project repository.</p>

In the central case recovered plasma heat covers about {{heat_cover}} of the digesters' heat demand over the year. A heat pump on the torch cooling water closes the gap with about {{heatpump_gwh}} GWh of electricity, which is included in the power demand and the carbon ledger. The tough case shows that the digesters should stay mesophilic. If the optional pyrolysis add-on is installed, drying the solid digestate needs about {{bc_drying}} GWh of heat, leaving a gap of about {{bc_gap}} GWh after burning the pyrolysis gas: the earlier claim that waste heat completely eliminates external drying energy remains withdrawn. When a site produces ammonia, the exothermic Haber-Bosch loop adds heat, but a urea section consumes most of that heat again as steam.

## 4. The Optional Sludge Line: Fitting Around Ghent

Since December 2026 the sludge line is an optional module, not part of the standard ERF in Flanders. In the model the sludge replaces 10,000 tonnes of clean feed, so the ERF's intake stays at {{feed}} tonnes. It then adds no carbon removal, because sewage sludge yields about as much gas per tonne as the manure it replaces. Its money is at best break-even: processing fees of about €1 million a year, minus about €0.5 million to incinerate the solids, leave about €0.5 million before the capital and running costs of the separate digester, struvite unit, filters, PFAS testing and staff, which the model does not yet price and which are likely to take all of it. It also needs an extra permit and an agreement with Aquafin. It is worth building where food-industry sludge or undigested sludge from small treatment plants is nearby. In regions with weak sanitation it matters far more, and it will be worked out there region by region. The rest of this section describes the module for a Flemish site that adds it.

Municipal sewage sludge holds phosphorus and potassium, but also heavy metals, PFAS, pharmaceuticals and microplastics. Flanders' answer to the sludge problem is being built now: from 2027 a mono-incinerator in the port of Ghent (Aquafin with BESIX and Indaver) will take about two thirds of Flemish sewage sludge and plans to recover phosphorus from its ash. The ERF therefore does not build its own incinerator. Its sludge line works around Ghent:

1. **Separate digestion.** Sludge is digested in its own, physically isolated digester, co-fed with roadside grass to balance its carbon-to-nitrogen ratio. Its biogas joins the clean line's gas for upgrading and splitting; its digestate never mixes with the clean line's.
2. **Liquid filtration.** The liquid fraction of the sludge digestate is filtered before membrane concentration. Whether plasma carbon black, as made or after CO₂ activation, can do this job, or whether commercial activated carbon is needed, is a Phase 1 test (below).
3. **Solids to mono-incineration.** The dewatered solids go to the Ghent mono-incinerator or a similar plant. EU rules require at least 850 °C for two seconds; the UK Environment Agency's 2025 review found more than 99.99% destruction of PFAS foams at about 1,100 °C with two to three seconds' residence time. Flue-gas cleaning is the incinerator's task; carbon black cannot be a hot filter, because it would burn.
4. **Struvite from the digested sludge.** Before dewatering, magnesium is added to the digested sludge and part of the dissolved phosphate crystallises as struvite. Aquafin already does this at full scale at its Leuven treatment plant, and its struvite meets the Flemish end-of-waste standards [42]. Struvite recovery also prevents scaling in pipes and dewatering machines. Only where no mono-incinerator with phosphorus recovery is within reach would the ERF treat sludge ash itself.

Which sludge is left for an ERF once Ghent runs (the remaining third, or industrial sludges) and at what processing fee is still open.

### What Flanders Already Does with Its Sludge

Aquafin treats the domestic wastewater of 86% of Flemish residents in 328 treatment plants [43]. It already digests sludge at its larger plants; at Antwerp-Deurne, for example, a sludge line of 10,000 tonnes of dry solids a year turns digested sludge into a fuel for the cement industry [48]. From 2027 the €200 million mono-incinerator in the port of Ghent, built by BESIX and Indaver on the ArcelorMittal site, will burn the sludge of about four million Flemings, supply steam to the steelworks and recover phosphorus from the ash [43]. At Leuven, Aquafin recovers struvite from digested sludge at full scale [42].

An ERF's sludge line would be small next to this: 10,000 tonnes a year including the grass it is mixed with, a few percent of Flemish sludge. It should not compete with Aquafin's chain but fill its gaps: sludge from smaller treatment plants without a digester, which would otherwise be dried or burned without first giving up its biogas; sludge from the food industry, which is outside Aquafin's network; and part of the third of Flemish sludge that will not go to Ghent. Which sludge, how much and at what fee has to be agreed with Aquafin and the sludge owners; nobody has been approached yet.

### How Much Struvite?

Struvite processes in digested sludge recover only part of the phosphorus: the AirPrex process about 7% of the phosphorus in the sludge, processes working on the sludge liquor 10–50% [44]. Recovery is much higher where the treatment plant removes phosphorus biologically than where it uses iron or aluminium salts, which keep the phosphate bound. For the ERF's sludge line this gives roughly 10–60 tonnes of struvite a year, assuming thickened sludge at about 5% dry matter (about 500 tonnes of dry solids) with about 3% phosphorus in the dry matter. Most of the sludge phosphorus still goes to Ghent with the solids and is recovered there from the ash.

The first edition planned K-struvite, which carries potassium instead of ammonium, from the ERF's own incinerator ash. Without its own incinerator the ERF has no ash, and sludge ash is a poor potassium source: in thermochemical treatment, added potassium binds into silicates rather than phosphates [47]. K-struvite from liquids works only after the ammonium has been removed first and is still at research stage [47]. Ordinary struvite is proven in Flanders today, and since 2021 precipitated phosphate salts can be sold as EU fertilising products under component material category 12, with a quality system checked by a notified body [45]. Sewage sludge itself remains excluded from EU fertilising products.

### The Rules That Are Changing

The recast Urban Wastewater Treatment Directive (EU) 2024/3019 tightens nitrogen and phosphorus removal at larger plants in steps up to 2039 and 2045, sets a national energy-neutrality target for plants of 10,000 population equivalent and more by 2045, and introduces a fourth treatment step against micropollutants, at least 80% of it paid by the makers of medicines and cosmetics [46]. Its Article 20 asks for a minimum reuse and recycling rate for phosphorus, still to be set [46]. More phosphorus removal puts more phosphorus into sludge, and the energy target rewards digesting sludge before it is dried or burned; both point the same way as the ERF's sludge line. PFAS are widespread in Flemish surface water, above the environmental standards at most measuring points [49], so they reach sludge too; the struvite, the filtered liquid and the filter carbon must be tested for PFAS, metals, pharmaceuticals and microplastics.

All of this describes Flanders, where nearly all sewage is collected, treated and incinerated. In regions without sewers, treatment plants or sludge incinerators the sludge line looks very different; it will be worked out region by region.

### Can Plasma Carbon Black Be a Filter?

Activated carbon works because it is full of micropores; carbon black as it leaves the torches consists of small solid spheres with far less internal surface. It can adsorb some pollutants from liquids at ambient temperature, but less per kilogram, and it cannot serve as a filter in hot, oxygen-containing gas, where it burns. It can be activated on site: heating it to about 850–900 °C in CO₂ or steam gasifies part of the carbon (C + CO₂ → 2 CO), opening pores and raising the surface area; studies of carbon black treated in CO₂ at 850 °C report such an increase. The ERF has both ingredients, pure biogenic CO₂ and high-temperature heat, and the carbon monoxide can be burned for heat. The price is carbon: activation typically burns off a fifth to a half of the material, so it pays only where it replaces purchased activated carbon. Chemical activation with potassium hydroxide gives higher surface areas but needs chemicals and washing water. The ledger assumes 5% of all carbon is consumed inside the ERF (range 0–15%). Phase 1 must compare plasma carbon black, as made and after CO₂ activation, with commercial activated carbon on real Flemish sludge liquids. If it falls short, the ERF buys activated carbon and sells all of its carbon black; the business case does not depend on the internal filter.

### Spent Filter Carbon

Filter carbon loaded with metals and organic pollutants can be regenerated a limited number of times: an acid wash strips the metals for recycling, and thermal reactivation destroys trapped organics. How many cycles plasma carbon survives must be measured in Phase 1. Exhausted filter carbon goes to licensed high-temperature treatment, for example vitrification above 1,200 °C. A vitrified residue can only be sold as construction aggregate if independent leaching tests show that it meets the VLAREMA limits; until then it is treated as waste, and the economics do not count on its sale.

## 5. Closing the Loops: Strict Regulatory Alignment

The ERF turns the waste into a set of bio-based products. The liquid nitrogen concentrate is designed to meet the European RENURE criteria (at least 90% of its nitrogen in mineral form), which would let farmers use it in place of synthetic fertiliser above the limit for manure; whether it does must be shown in the pilot.

- **Green urea:** hydrogen from the plasma unit and nitrogen from the air make ammonia, which reacts with the biogas CO₂ to form granular urea that replaces fossil urea. Urea is one of three uses for the hydrogen (Section 6) and suits rural sites without a hydrogen pipeline.
- **Carbon black:** the solid carbon from the split, to be sold as a commodity grade for tyres, rubber, concrete and asphalt if Phase 1 confirms its quality. Higher-value grades, such as conductive carbon for batteries, are a possible later step, not part of the plan.
- **Soil Improver:** The hygienised, composted solid fraction of the clean-line digestate, exported to regions short of organic matter. Its carbon is not counted as removal, because most of it returns to the air within years. Optionally, crushed basalt rock dust can be supplied with it, or spread separately, for Enhanced Rock Weathering; the basalt also supplies magnesium and calcium and buffers soil acidity. Rock weathering is not part of the base design or the carbon ledger until field measurements show how much CO₂ is actually removed. (The first edition proposed charged biochar here; biochar is now an optional add-on, see Section 10.)
- **Struvite (only with the optional sludge line):** phosphate crystallised from the digested sewage sludge with magnesium (Section 4), roughly 10–60 tonnes a year. Since 2021 struvite can be sold as an EU fertilising product (component material category 12) [45].
- **Concentrated liquid fertiliser:** dissolved ammonium nitrogen and potassium, recovered from the liquid digestate by ultrafiltration (UF) and reverse osmosis (RO).
- **Vitrified Aggregate (option):** Exhausted filter carbon treated above 1,200 °C; sold as construction aggregate only if independent leaching tests meet the VLAREMA limits (Section 4). The economics do not count on it.

### Manure Nitrogen: Out of the Surplus

A standard ERF takes about {{manure_t}} t of manure solids plus green waste, carrying roughly {{manure_n}} t of nitrogen ({{manure_n_rng}} t; VLM standard values), much of it in the poultry manure; most of the nitrogen in slurry is dissolved and stays with the farmer in the thin fraction (a Swedish test put 14% of the nitrogen but 74% of the phosphorus into the solids [55]), of which about {{nh4_n}} t is ammonium after digestion. With dry feed only about {{nh4_liquid_pct}} of that dissolved ammonium follows the water into the liquid fraction (about {{liquid_t}} t a year); the rest, about {{nh4_solids_n}} t of nitrogen, stays in the moisture of the pressed solids, which should therefore be exported as they are, composted in closed halls with air scrubbers, or stripped first. The nitrogen can leave as membrane concentrate (a RENURE candidate), as ammonium sulphate by side-stream stripping (57% recovery at €5.8 per tonne of digestate at full scale; Brienza et al., 2021), giving about {{strip_n}} t N or {{strip_as}} t of ammonium sulphate, or, as an unproven idea, as urea from manure ammonia (about {{strip_urea}}–{{nh4_urea}} t, small next to the {{urea}} t of air-nitrogen urea at a rural site). Flanders' Nitrogen Decree (January 2024) targets 40% less ammonia by the end of 2030 compared with 2015, and agriculture causes 96% of Flemish ammonia emissions. Rapid digestion in sealed tanks shortens open storage, but digestate can lose more ammonia when spread; the ERF only lowers ammonia if its nitrogen leaves as a product. Ammonia and nitrous oxide are not yet in the ledger's totals; a first estimate is in Section 8. Whether ERF processing counts for the Flemish manure-processing obligation must be confirmed with the VLM; its own definition (nutrients that no longer end up on Flemish farmland, because they are exported or turned into nitrogen gas or mineral fertiliser [58]) fits exported solids, ammonium sulphate and struvite, but not digestate spread in Flanders. Struvite is made only on the optional sludge line, because in digested sewage sludge part of the phosphate is dissolved (Section 4); in manure digestate most phosphorus stays in the pressed solids, so clean-line recovery means acid treatment of the solids, not struvite from the liquid.

### The Clean Water Loop

Reverse osmosis also yields clean water (the permeate). Part of it goes back to the digesters to dilute the feed; the rest is stored in buffer ponds, which can be covered with floating solar panels to cut evaporation. These ponds can help nearby farms in dry summers. Flanders needs water: together with Brussels it ranks fourth lowest of all OECD regions in water available per inhabitant, below Spain and Portugal, and in recent dry summers farmers in West Flanders, East Flanders and Antwerp were barred from pumping from rivers and ditches. One standard ERF can release about {{water_m3}} m³ of clean water a year, enough to irrigate roughly {{water_ha}} hectares in a dry summer. A network of {{facilities}} ERFs would give about {{fl_water}} million m³ a year, enough for {{fl_water_ha}} hectares: a local bonus, not a regional drought buffer. Earlier editions promised one, based on a wet, slurry-heavy feed; with dry feed the water stays on the farms in the thin fraction.

Floating panels run somewhat cooler than panels on land. Solids that settle in the ponds are removed from time to time and returned to the nutrient stream.

## 6. Where the Carbon Goes, and a Pathway per Site

The architecture of the ERF is designed to keep as much biogenic carbon as possible out of the atmosphere. The methane carbon is turned into solid carbon black via plasma splitting, which stays stored where it goes into durable uses. Biogenic CO₂ is stored permanently only where it reaches geological storage. CO₂ bound in green urea is not stored: it is released within weeks of field application, so urea's climate gain is the fossil urea it replaces (Section 8).

The CO₂ separated in gas upgrading is nearly pure, so it is cheap to capture. Biogas is about 55% methane and 45% CO₂. Splitting gives two molecules of hydrogen per molecule of methane; making urea takes three molecules of hydrogen per molecule of CO₂.

With only its own hydrogen, a urea site can therefore bind about 81.5% of the biogas CO₂ in urea. The rest, about 8.3% of the biogas by volume, can go to geological storage or to other users.

Besides urea and storage, the CO₂ can go several ways, depending on the site:

1. **More urea:** binding all the CO₂ needs extra hydrogen from an electrolyser; this only pays with cheap electricity.
2. **Drinks and food industry:** in industrial zones the CO₂ can be liquefied and sold, replacing CO₂ that is now mostly a by-product of fossil ammonia plants. It is released again when used, so the ledger counts it as zero.
3. **Greenhouses:** at rural sites, CO₂ and low-temperature heat can be piped to greenhouses, which now often burn natural gas for both. Also counted as zero.
4. **Geological storage:** port sites can send CO₂ to North Sea storage once the planned CO₂ networks are in place. Only this route is permanent removal and can earn removal credits.
5. **Single-cell protein:** CO₂ can feed microbes that make protein for animal feed, which could replace imported soy (Section 9). Not yet proven at this scale.
6. **Azolla:** the buffer ponds can grow Azolla, a fast-growing aquatic fern that contains about 21% protein in its dry matter on average (11–32% across samples) [40], fixes its own nitrogen, and can be harvested for animal feed or fed into the digesters. Azolla floats and takes its CO₂ from the air, so pumping CO₂ into the ponds does little; this is a protein and feedstock option, not a CO₂ outlet.

### Hydrogen Offtake Pathways

The ERF does not need to convert its hydrogen into fertiliser. Each standard ERF produces about {{h2}} tonnes of hydrogen a year ({{h2_day}} tonnes a day), and the hydrogen can leave the ERF at three levels of processing. Each additional step adds equipment, capital and value.

| Pathway | Extra equipment | Extra capital | Sales per year | Net per year | Value per kg H₂ |
|---|---|---|---|---|---|
| Hydrogen to pipeline | Compressor, connection | {{rt_pipe_capex}} | {{rt_pipe_rev}} | {{rt_pipe_net}} | {{rt_pipe_kg}} |
| Ammonia ({{nh3}} t) | PSA nitrogen unit, Haber-Bosch loop | {{rt_nh3_capex}} | {{rt_nh3_rev}} | {{rt_nh3_net}} | {{rt_nh3_kg}} |
| Urea ({{urea}} t) | PSA, Haber-Bosch, urea reactor and granulator | {{rt_urea_capex}} | {{rt_urea_rev}} | {{rt_urea_net}} | {{rt_urea_kg}} |

<p class="note">Prices: hydrogen €3–5/kg, ammonia €550–750/t, urea €550–700/t (European urea traded at €605–745/t in early November 2026 and at about €545 in France in early December). Net equals sales minus extra electricity at €100/MWh, capital recovery at 10% a year and 3% maintenance; plasma electricity, shared by all pathways, is excluded. Extra capital uses the Section 7 estimates.</p>

Three conclusions follow. First, selling hydrogen directly earns roughly as much as converting it to urea, while saving {{urea_capex_save}} of capital, roughly a third of a rural ERF's budget. Second, ammonia on its own is the weakest pathway: it requires most of the urea equipment, yields €3–4 per kilogram of hydrogen, and is a toxic liquid to store and ship, so it suits only sites with an ammonia buyer next door or as fuel for the ERF's own barges. Third, urea earns the most per kilogram of hydrogen because it also sells the biogenic CO₂, but it carries the largest capital need and adds newly fixed nitrogen to a region with a nitrogen surplus; its output should replace imported fertiliser.

The ERF is therefore designed modularly: every site shares the same core of digesters, gas cleaning and plasma splitting, and the hydrogen pathway is chosen per location. Port and industrial sites in Antwerp, Ghent, Rotterdam and the Belgian–Dutch border region feed existing hydrogen pipelines and send their CO₂ to permanent storage. Rural sites produce urea for surrounding farms or supply compressed hydrogen to nearby industry. Sites in industrial parks sell hydrogen over the fence to factories replacing natural gas. These pipelines largely exist already: Belgium has about 613 km of hydrogen pipelines around the ports of Antwerp and Ghent, built mainly by Air Liquide since the 1960s and connected to its cross-border network from northern France to Rotterdam. The Netherlands opened the first 32 km of its new national hydrogen network in Rotterdam in May 2026, and Fluxys is developing an open-access network in Belgium. Access terms for third-party producers on private networks must be negotiated per site.

When urea is not produced, the entire biogenic CO₂ stream is available for the operational pathways listed above, notably permanent geological storage.

### The Azolla-Solar Synergy

Where the buffer ponds carry floating solar panels, the partial shade under them may suit Azolla, which grows fast on warm, still water and generally needs only 25–50% of full sunlight [41]. Harvested Azolla can go into the digesters; its carbon then follows the same paths as all other feedstock carbon (part into carbon black, part into CO₂ that is stored, used or vented) and is booked in the same ledger, without any separate storage claim. How well Azolla grows under panels in Flanders has not been measured; it is an option, not part of the base design.

### Compared with Direct Air Capture

Direct air capture (DAC) filters CO₂ from ambient air, where it is about 0.04% of the gas, and needs a lot of energy to do so; suppliers report needing about $670 per tonne to break even [18]. An ERF starts from carbon that plants have already concentrated. Per tonne of CO₂ removed, a port ERF still needs about {{per_t_gap}} after selling its products. The comparison is not like for like: DAC is limited by energy and money, an ERF by the amount of waste, and only the carbon that is stored for a century or more counts as removal in either case.

Not all carbon is stored. Biogenic carbon leaves the ERF as vitrification exhaust, as the slowly decomposing soil improver, as CO₂ that is vented or used in greenhouses, as urea applied to fields, and as carbon black that is eventually burned in tyres. This carbon is short-cycle and adds no fossil CO₂, but it is not removal. In addition the ERF causes real emissions from electricity, methane losses and transport. Section 8 books each of these flows.

## 7. Fully Loaded Capital Economics

The capital estimate covers a complete {{feed}}-tonne ERF on a new site: civil works, digesters, gas cleaning, the plasma unit and the hydrogen section of each site type. The figures are projections from today's market information, not vendor quotes, and will change once suppliers quote for a specific site.

The battery in the civil-works line smooths short power dips and price peaks. The ERF itself runs at a steady load, because digesters and synthesis units work best that way.

### Estimated Facility Capital Expenditure

| Infrastructure & Machinery Module | Operational Capacity / Scope | Estimated CAPEX |
|---|---|---|
| *Core, every site* | | |
| Anaerobic digesters for dry feed (sized by gas output, +20% for dry feed) | {{feed}} tonnes of feed per year | {{cx_dig}} |
| Civil Works, Buffer Ponds & BESS | Site prep, ATEX piping, battery | {{cx_civil}} |
| Mechanical Separation & Membrane Array | Decanters, UF, and RO water purification | {{cx_sep}} |
| Biogas Conditioning & Upgrading Array | {{upgrading_nm3h}} Nm³/h purification & membrane upgrading | {{cx_upg}} |
| Plasma Methane Splitting Array (reference: HiiROC) | {{ch4}} tonnes per year of methane | {{cx_plasma}} |
| Grid Connection and Substation | ~{{mw}} MW average load; rated higher for peaks | {{cx_grid}} |
| **Core subtotal** | | **{{cx_core}}** |
| *Hydrogen pathway, chosen per site* | | |
| Hydrogen Compressor and Pipeline Connection | ~{{h2_day}} tonnes per day | {{cx_pipe}} |
| or: Pressure Swing Adsorption Unit | {{n2_day}} tonnes per day nitrogen extraction | {{cx_psa}} |
| + Modular Haber-Bosch Reactor | {{nh3_day}} tonnes per day ammonia synthesis | {{cx_hb}} |
| + Urea Reactor and Granulator | {{urea_day}} tonnes per day solid urea production | {{cx_urea}} |
| *CO₂ pathway, chosen per site* | | |
| CO₂ Drying, Compression, Liquefaction & Buffer | Port sites, for geological storage | {{cx_co2store}} |
| or: CO₂ Compression and Line to Greenhouses | Industrial parks | {{cx_co2line}} |
| **Port site (pipeline + CO₂ storage)** | | **{{port_capex_rng}}** |
| **Rural site (urea, remaining CO₂ vented)** | | **{{rural_capex_rng}}** |
| **Industrial park (pipeline + CO₂ to greenhouses)** | | **{{park_capex_rng}}** |

<p class="note">*All CAPEX figures are Class 5 engineering projections based on scaled vendor estimates. Each module is scaled from a 200,000-tonne reference with its own exponent: digesters, civil works and separation 0.75, gas upgrading 0.7, plasma 0.9 (modular torches give little economy of scale), grid connection 0.5, hydrogen pathways 0.6–0.7. The first edition's total of €61.0M to €89.3M combined the urea pathway with a €1.9M to €4.4M continuous pyrolysis unit; the pyrolysis unit has left the base design (December 2026) and a grid connection and CO₂ conditioning have been added. Final costs require vendor-specific quotes. The Haber-Bosch and urea synthesis train in particular is operating below the scale where industry cost curves are well established, which increases the uncertainty on those two line items relative to the rest of the table.</p>

### Where the Capital Figures Come From

Every capital line is a Class 5 estimate on the AACE scale: suitable for screening, with an expected range from about half to about double the final cost. The starting points are the first edition's module prices for a 200,000-tonne ERF (the author's estimates, not vendor quotes), scaled per module to {{feed}} tonnes (analysis/economics.py). One public cross-check exists for the digestion side: Denmark's Korskro plant (Nature Energy, 2019, roughly 500,000–700,000 t a year) cost about DKK 230 million (≈ €31 million) for its first phase (Landbrugsavisen), while the World Biogas Association estimates DKK 165 million for the plant and DKK 145 million for its extension. Korskro makes about 37 million m³ of biogas a year, a standard ERF about {{biogas_m3}} million m³ from drier feed; the model's digesters and gas upgrading come to {{cx_dig_upg}}, somewhat higher, as expected with a 20% premium for dry feed [56]; Korskro has no membranes, buffer ponds or sludge line. No public price exists for a commercial plasma unit on biomethane, so the plasma line ({{cx_plasma}}) is the weakest number in the model and the first vendor quote to obtain.

## 8. The Carbon Ledger

The ledger follows every tonne of carbon through the ERF and books it in one of three boxes that are never mixed. **Removal** is carbon that plants took from the air and that is now stored for at least a century: solid carbon in durable uses and biogenic CO₂ sent to geological storage (and biochar in soil, where the optional pyrolysis add-on is used). **Avoided emissions** are fossil emissions that no longer happen because a product replaces a fossil one (grey hydrogen, oil-based carbon black, fossil urea) or because manure no longer emits methane in open storage. **Emissions** are what the ERF itself causes: electricity, methane losses and transport. The net climate benefit is removal plus avoided minus emitted; only the removal box can ever back removal credits. Figures use GWP100 values from IPCC AR5 (methane = 28), as in EU and Belgian inventory reporting. All values are modelled, and must be measured and independently audited during the Phase 2 micro-pilot.

### Single Facility Mass Balance ({{feed}} tonnes of feed per year)

| Metric | Value |
|---|---|
| Feed input (manure solids and green waste, ~{{feed_dm}} dry matter) | {{feed}} tonnes per year |
| Biogas Yield (55% CH₄, 45% CO₂) | ~{{biogas_m3}} million Nm³ per year ({{biogas_per_t}} m³ per tonne) |
| Methane (CH₄) Mass | {{ch4}} tonnes per year |
| Biogenic CO₂ in the biogas | ~{{co2}} tonnes per year |
| Hydrogen (H₂) from Plasma | ~{{h2}} tonnes per year |
| Solid carbon from the split (as carbon) | ~{{carbon}} tonnes per year |
| Carbon black product (at 97% carbon) | ~{{cb_made}} tonnes per year |
| Carbon black sold (after 5% used in the ERF's own filters) | ~{{carbon_sold}} tonnes per year |
| Solid digestate (exported or composted) | ~{{solids_t}} tonnes per year wet, ~28% dry matter |
| Green Urea (urea sites only) | ~{{urea}} tonnes per year |
| Struvite (only with the optional 10,000 t sludge line) | ~10–60 tonnes per year |

<p class="note">The first edition listed 13,200 tonnes of biochar by applying the 40% pyrolysis yield to wet digestate; the yield applies to dry matter, which at the current size gives about {{bc_t}} tonnes (analysis/economics.py). Since December 2026 pyrolysis is an optional add-on rather than part of the base design. Urea is produced only at sites that choose the urea pathway (Section 6).</p>

### The Ledger for One Port ERF

A port ERF sends its hydrogen into a pipeline and its biogenic CO₂ to geological storage. Central values, with a low and high case that move every uncertain factor in the same direction (tonnes CO₂e per year):

| Line | Basis | Central | Range |
|---|---|---|---|
| *Removal* | | | |
| Carbon black in durable uses | {{carbon}} t C, 5% lost in internal filters, half sold into concrete, asphalt and soil (no certification method yet for soil; plastics are booked as avoided, as most are incinerated) | {{cb_dur}} | {{cb_dur_rng}} |
| Biogenic CO₂ to storage | {{co2}} t CO₂, 90% stored after capture, conditioning and shipping | {{ccs}} | {{ccs_rng}} |
| **Total removal** | | **{{port_rem}}** | **{{port_rem_rng}}** |
| *Avoided* | | | |
| Hydrogen replacing grey hydrogen | {{h2}} t at 11 kg CO₂e per kg (IEA: 10 to 12) | {{av_h2}} | {{av_h2_rng}} |
| Carbon black replacing furnace black | Other half of sold carbon: making furnace black (3.3 t CO₂ per t) plus the fossil CO₂ it releases when 44% of end-of-life tyres are burned (ETRMA) | {{av_cb}} | {{av_cb_rng}} |
| Manure methane | {{manure_t}} t manure, 1.4 kg CH₄ per t no longer emitted in storage | {{av_ch4}} | {{av_ch4_rng}} |
| **Total avoided** | | **{{port_avo}}** | **{{port_avo_rng}}** |
| *Emitted* | | | |
| Electricity | {{port_gwh}} GWh at 150 g CO₂e/kWh (0 to 300) | {{em_el}} | {{em_el_rng}} |
| Methane losses | 1% of methane (0.5 to 2.5%) | {{em_ch4}} | {{em_ch4_rng}} |
| Trucking | {{feed}} t over {{led_haul_km}} km average haul ({{led_haul_rng}}) | {{em_truck}} | {{em_truck_rng}} |
| **Total emitted** | | **{{port_emi}}** | **{{port_emi_rng}}** |
| **Net climate benefit** | | **{{port_net}}** | **{{port_net_rng}}** |

<p class="note">Totals are calculated before rounding, so they can differ by about 100 t from the sum of the rounded lines. Removal counts only the durable half of the carbon black and the stored biogenic CO₂; the tyre and rubber half is booked as avoided, never as removal. Electricity: plasma torches {{plasma_gwh}} GWh (12 kWh/kg H₂), hydrogen compression {{compress_gwh}} GWh, CO₂ conditioning {{co2cond_gwh}} GWh, other plant loads about {{other_gwh}} GWh (biogas upgrading, UF/RO, pumps, mixers, separation and buildings), heat pump {{heatpump_gwh}} GWh. The solid digestate is not booked as removal. Carbon black is booked either as removal (durable uses) or as avoided furnace black (tyres and rubber, which are usually burned at end of life), never both; the split changes the box but hardly the total of about {{cb_total}} t. No approved removal methodology yet exists for plasma carbon black; stored biogenic CO₂ (BioCCS) and biochar are covered by the EU Carbon Removal Certification Framework methodologies adopted in February 2026 (Delegated Regulation (EU) 2026/285) and by voluntary standards. Vitrification exhaust is biogenic carbon that is simply not stored, and is therefore not booked as removal. Calculation: analysis/ledger.py.</p>

### Site Types

The hydrogen and CO₂ pathways chosen per site (Section 6) change the ledger. Urea binds most of the CO₂, but releases it again within weeks of field application, so urea counts only as avoided fossil fertiliser and never as storage. CO₂ sold to greenhouses or the drinks industry is counted as zero.

| Site type | Removal | Avoided | Emitted | Net |
|---|---|---|---|---|
| Port: hydrogen pipeline + CO₂ storage | {{port_rem}} | {{port_avo}} | {{port_emi}} | **{{port_net}}** |
| Rural: urea, remaining CO₂ vented | {{rural_rem}} | {{rural_avo}} | {{rural_emi}} | **{{rural_net}}** |
| Industrial park: hydrogen sold, CO₂ to greenhouses | {{park_rem}} | {{park_avo}} | {{park_emi}} | **{{park_net}}** |

### The Nitrogen Side (Not Yet in the Totals)

Nitrogen changes the result too, through nitrous oxide. A first estimate for one ERF, kept outside the ledger because the storage baseline has not been measured: about {{ns_n2o}} t CO₂e a year avoided ({{ns_n2o_rng}}) because {{ns_manure_n}} t of manure nitrogen goes into sealed digesters instead of solid storage (direct N₂O-N of 1.0% against 0.06% of the nitrogen [61]; central case: half of the manure would otherwise have been stored that way), and about {{ns_fert}} t ({{ns_fert_rng}}) if the {{strip_n}} t of nitrogen recovered as ammonium sulphate replaces mineral fertiliser (1.9 t CO₂e per tonne of nitrogen at the EU ammonia benchmark [61]). Together about {{ns_sum}} t ({{ns_sum_rng}}), some {{ns_pct}} on top of the net benefit, all of it avoided emissions, never removal. Not counted either way: nitrous oxide after spreading (the same nitrogen reaches fields with or without an ERF), ammonia from composting the solids, and the acid and heat for stripping.

### Split Rather Than Burn: the Climate Side

A conventional biogas plant that burns {{ch4}} tonnes of methane for heat replaces natural gas and avoids about {{burn}} tonnes of CO₂ a year. Splitting the same methane removes or avoids about {{split_grid}} tonnes after plasma and compression electricity on the Belgian grid, and about {{split_ren}} tonnes on renewable power: roughly {{split_pct}} more climate benefit from the same gas.

### Inject or Split? The Fossil Gas That Fills the Gap

The hardest objection to splitting is that biomethane could instead be injected into the gas grid, where it replaces fossil gas. If it is split, the grid burns fossil gas in its place, with the methane that leaks on the way from the well. Comparing the two worlds directly, per tonne of methane, the fossil gas is counted once: as an emission of the split case. In the central case (fossil gas fills the whole gap, 1% upstream leak, GWP100, Belgian grid), splitting does better than injecting by about {{ivs_central}} tonnes of CO₂e per tonne of methane. The result holds for leaks up to 2.2% (also on GWP20), for grid power up to 300 g/kWh, and in the low case ({{ivs_low}}). It grows to about {{ivs_nofossil}} tonnes once no fossil gas is left in the grid, as in Denmark, where biomethane already supplies around two fifths of grid gas.

One assumption flips it: whether the hydrogen replaces fossil hydrogen. If the same hydrogen would otherwise come from clean electrolysis or cheap natural hydrogen, injecting does better ({{ivs_noadd}} tonnes) while fossil gas remains in the grid; once fossil gas has gone, splitting still wins by about {{ivs_nofossil_noadd}} tonnes on the carbon alone. Digesters, nutrient recovery, clean water and CO₂ capture from the biogas are the same in both cases and cancel out: they are the no-regret part of the ERF. Calculation, sources and sensitivities: analysis/inject_vs_split.py.

### What to Do After the Split

Because the climate case rests on the hydrogen replacing fossil hydrogen, what happens to the hydrogen matters as much as the split itself. In order of preference:

1. **Green urea (rural sites, and anywhere without hydrogen infrastructure).** Fossil urea is made from grey hydrogen, so green urea replaces fossil hydrogen by definition. It binds most of the biogas CO₂ for the weeks until field use, and it is a dry solid that can be stored and trucked. Per tonne of methane it gives the largest climate gain of any use tested, about {{ivs_urea}} tonnes of CO₂e better than injecting. Fertiliser sits near the top of the Hydrogen Ladder, and in fertiliser-importing regions local urea from local waste adds supply security. The weak point is cost: small ammonia and urea units have no public price yet and are the second most uncertain capital line (Section 7).
2. **Hydrogen by pipeline to industry (port and industrial clusters).** About {{ivs_central}} tonnes better than injecting, where the buyer would otherwise use grey hydrogen (refining, ammonia, and in future steel).
3. **On-site use, as a fallback.** Where nobody buys the hydrogen: burn the hydrogen and keep the carbon. Hydrogen can dry digestate for an optional biochar unit, heat the digesters (about {{ivs_heat}} tonnes better than injecting), or run the plasma torches through a fuel cell. A fuel cell returns about 16.7 kWh per kilogram of hydrogen and the torches need about 12, so roughly 70% of the hydrogen can power the plasma torches. The torches are the largest electricity user, about half of the ERF's demand; the rest of the ERF still needs power from the grid. This is not perpetual motion: the energy comes from the methane, and the ERF gives up the energy of the carbon, which is kept solid. A self-powered plant is about {{ivs_self}} tonnes better than injecting while fossil gas remains, and about {{ivs_self_nofossil}} tonnes once it has gone.

### The Regional Blueprint: Flanders Integration

| Metric | Value |
|---|---|
| Feed for the ERF hubs (Tier 2) | ~{{avail_t}} million tonnes per year ({{avail_rng}}): thick fraction of separated slurry, solid cattle and poultry manure, fine green waste and roadside grass (Section 3). Flemish manure alone is ~{{fl_manure_wet}} million tonnes a year (from 122.5 million kg N in 2023, VLM), but about 90% of it is water; the 8.44 million tonnes of earlier editions had no source and has been withdrawn. |
| ERFs required (at the {{feed}}-tonne standard size) | ~{{facilities}} ({{erfs_rng}}), each splitting ~{{ch4}} t of methane |
| Assumed site mix | 30% port, 40% rural, 30% industrial park |
| Permanent removal | ~{{fl_rem}} million tonnes CO₂ per year ({{fl_rem_rng}}) |
| Avoided emissions | ~{{fl_avo}} million tonnes CO₂e per year ({{fl_avo_rng}}) |
| ERF emissions | ~{{fl_emi}} million tonnes CO₂e per year ({{fl_emi_rng}}) |
| **Net climate benefit** | **~{{fl_net}} million tonnes CO₂e per year ({{fl_net_rng}})** |
| Share of Flemish Region emissions (66.4 Mt, 2024) | {{fl_share_round}} ({{fl_share}}; {{fl_share_rng}}) |
| Tier 1 (later): gas from farm digesters on the rest of the manure | ~{{t1_ch4}} t methane a year ({{t1_ch4_rng}}), about {{t1_erfs}} ERF-equivalents, ~{{t1_rem}} million tonnes more removal (carbon black only; total ~{{t12_rem}}) |

<p class="note">The network has two tiers. Tier 2, the ERF hubs on dry feed, comes first in Flanders, because the thick fraction already exists and farmers pay to get rid of it. Tier 1, farm or cluster digesters on whole manure with the digestate separated afterwards, sends its gas to the ERFs through the gas grid or gathering pipelines, as dairy clusters do in California; it comes first where manure is a free fertiliser. Only the certified biogenic share of grid gas can count as removal. Version 1.6 of this paper still showed about 21 ERFs, 0.46 million tonnes of removal and 1.5 million tonnes net, on the unsourced 8.44 million tonnes. Version 1.3 had lowered the regional figure from about 3% to about 2% when the biogas yield was corrected. The first edition stated about 90,000 tonnes CO₂e per ERF and 3.78 million tonnes for Flanders (5.8%). That figure was not derived line by line, counted urea as carbon storage, used a biochar tonnage four times too high (biochar has since left the base design), and did not subtract the ERF's own emissions; it is withdrawn and replaced by the ledger above. Not yet counted: enhanced rock weathering (field-measured rates are far below the theoretical maximum), mineral fertiliser replaced by recovered nutrients, and nitrous oxide from storage and fields. These will be added with the nitrogen analysis and the formal Life-Cycle Assessment (Research Priorities, Item 4).</p>

<p class="note">The first edition's global table (up to 28.8 Gt CO₂e a year) has been removed: it was not consistent with the ledger, and its methane line exceeded all human methane emissions. A global estimate will be rebuilt region by region, from data, in the international phase.</p>

## 9. Industrial Waste and the Feed Trade-Off

Industrial organic waste streams currently used as animal feed present a complex trade-off. Diverting these streams to the ERF would require replacement feed production. The net climate benefit depends entirely on what replaces them. If replaced with imported soy—specifically from regions like Brazil, which supplied 52% of EU soybean meal imports in 2025–26 [38] and is linked to Amazon deforestation—emissions would likely increase. Soy production has a significant carbon footprint, primarily from land-use change, transport, and the associated deforestation in South America.

Newer technologies may offer alternatives. Microbial protein needs far less land than crops: researchers at the Swedish University of Agricultural Sciences estimated that protein from microbes grown on methanol uses about 1,700 times less land than US soy, the most land-efficient protein crop [39]. Single-cell protein can also be grown on CO₂ and hydrogen, a possible future use for the ERF's biogenic CO₂. Neither is yet a proven, low-cost feed at scale.

Azolla, a fast-growing aquatic fern, fixes its own nitrogen, contains about 21% protein in its dry matter on average [40], and grows on water surfaces, requiring no arable land and minimal water consumption. For this reason, the ERF model uses only streams that are not valorised as feed or already digested: manure solids, green waste and roadside grass (and sewage sludge at sites with the optional sludge line). In Flanders, food-industry residues are nearly all used already, as feed or in existing digesters. Future iterations may incorporate industrial streams as replacement feed technologies mature and scale. The ideal scenario is not a choice between feed and carbon removal; it is a system where both happen in parallel, reinforcing each other.

## 10. Commercial Viability and the Nutrient Exchange Model

An ERF earns money from product sales and gate fees for green waste; a site with the optional sludge line also charges a processing fee for sewage sludge. Who owns and finances it is still open.

Water utilities pay to have sewage sludge treated; an ERF with the optional sludge line would charge a processing fee for it (about €100 per tonne). On the farm side, the ERF takes the thick fraction of separated slurry free of charge, sparing farmers the cost of exporting it, and municipalities pay it about half of today's composting fee for green waste. Each feed stream has its own price in the model (see Feedstock Price below).

The product revenue comes from hydrogen or green urea, carbon black and smaller nutrient streams. Their prices, above all carbon black and hydrogen, decide whether an ERF is profitable; the operating cost model below shows that at long-run prices and with all support switched off no site type earns an 8% return, and How to Make It Pay shows the levers that close the gap.

### Why Split Rather Than Burn: The Value of a Tonne of Methane

Conventional biogas plants burn their gas for heat, generate electricity in a combined heat and power unit, or upgrade it to biomethane for the gas grid. In every case the carbon returns to the atmosphere. Splitting one tonne of methane yields 0.25 tonnes of hydrogen and 0.75 tonnes of solid carbon, which holds the carbon of 2.75 tonnes of CO₂ in solid form. It stays out of the air where the carbon goes into durable uses (Section 8).

| Value per tonne of methane | Gas €40/MWh | Gas €80/MWh (Dec 2026) | Gas €80, low-grade carbon |
|---|---|---|---|
| Burn for heat (replaces natural gas) | {{val_heat_a}} | {{val_heat_b}} | {{val_heat_c}} |
| Combined heat and power | {{val_chp_a}} | {{val_chp_b}} | {{val_chp_c}} |
| Biomethane to the grid, with certificate | {{val_bm_a}} | {{val_bm_b}} | {{val_bm_c}} |
| **Split: hydrogen + carbon black, after electricity** | **{{val_split_a}}** | **{{val_split_b}}** | **{{val_split_c}}** |
| Split, with removal credits at €100/t CO₂ on durable carbon | {{val_cred_a}} | {{val_cred_b}} | {{val_cred_c}} |

<p class="note">Hydrogen valued at {{val_h2_a}}/kg (gas €40) and {{val_h2_b}}/kg (gas €80); carbon black at €950/t, or €400/t in the low-grade case; plasma electricity 12 kWh/kg H₂ at €90–100/MWh; biomethane certificate €15/MWh; methane 15.4 MWh/t (HHV) for gas sales and 13.9 MWh/t (LHV) for CHP at 40% electrical and 45% thermal efficiency, heat sold at €20/MWh. Per standard ERF ({{ch4}} t methane) at gas €80, splitting earns about {{fac_split}} against {{fac_biomethane}} for biomethane and {{fac_heat}} for heat.</p>

Splitting earns the most in both price scenarios, by {{val_vs_bm_a}} over biomethane when gas is cheap and by about {{val_vs_bm_b}} when gas is expensive, and it roughly doubles the value of burning biogas for heat at normal gas prices. The decisive variable is the price of the carbon: if plasma carbon black sells only as a low-grade filler at about €400 per tonne, splitting merely matches burning for heat and falls behind biomethane. Proving carbon black quality and finding buyers is therefore a first-order commercial priority alongside the adsorption tests of Phase 1. Removal credits for solid carbon placed in durable uses (about half of sales, net of the 5% used in the ERF's own filters) would add about €131 per tonne of methane at €100 per tonne of CO₂; no methodology exists for them yet, and they are excluded from the revenue projection. A further caution: manure-derived biomethane sold with its certificates into transport-fuel markets averaged about €103/MWh in 2025 against a TTF gas price of €37.7/MWh (ACER, Danish, Dutch and German markets), equal to about €1,590 per tonne of methane. Where biomethane can reach those markets, selling it earns more than splitting it at central prices; splitting is then justified by keeping the carbon solid, not by revenue alone.

### Carbon Black: Uses and Upgrading

Carbon black is a family of grades. Tyre and rubber grades (about €950 per tonne for N550) are the largest market today, but tyres are mostly burned at the end of their life, so that carbon counts only as avoided furnace black. Concrete and cement products, asphalt, soil and conductive concrete keep the carbon out of the air and count as removal. Plastics, pipes, cables and antistatic packaging replace furnace black too, but most are incinerated at the end of their life, so they count as avoided, like tyres and inks; activated carbon and metallurgy replace other materials and are not counted. Volume is the hard problem: splitting methane yields three kilograms of carbon per kilogram of hydrogen, so a full Flemish network would make about {{fl_carbon}} tonnes a year, and at global hydrogen scale the carbon would exceed all of today's carbon materials outside steel. Only construction materials can absorb that much, and they are also the uses that store the carbon. The plan is therefore to start with tyre and rubber grades, build concrete and asphalt outlets in parallel, use some activated carbon in the ERF itself (Section 4), and test higher grades as upside. The carbon can be upgraded into conductive additives for electric vehicle batteries. At battery-grade specifications, this material could command roughly €5,000 to €11,000 per tonne depending on purity—a meaningful future upside, though realizing it requires dedicated purification equipment and a supplier qualification process (typically 12 to 24 months) that this blueprint defers to a later operating phase once the base ERF is running and commodity-grade sales are established.

### Estimated Annual Revenue Projection ({{feed}}-Tonne Facility)

| Revenue Stream (rural urea site, central prices) | Annual Volume | Estimated Value |
|---|---|---|
| Green Urea Sales | {{urea}} tonnes at {{p_urea}} | €{{rural_rev_urea}}M |
| Carbon Black Sales | {{carbon_sold}} tonnes at {{p_cb}} | €{{rural_rev_cb}}M |
| Liquid fertiliser and other minor sales | Variable | €{{rural_rev_minor}}M |
| **Total Estimated Annual Revenue** | | **€{{rural_R}}M** |

<p class="note">Urea at €620/t (European urea traded at €605–745/t in early November 2026; by early December it had fallen to €540–545/t in France, UkrAgroConsult); carbon black at €950/t (N550 averaged about €0.93/kg FOB in Europe in Q1 2026), net of the 5% consumed as filtration media inside the ERF. Sites that feed a hydrogen pipeline sell about {{h2}} t of hydrogen (€{{port_rev_h2}}M at {{p_h2}}/kg) instead of urea, for total revenue of about €{{port_R}}M (port) or €{{park_R}}M (industrial park, including CO₂ sold to greenhouses). The first edition listed €18.2M, with urea at €500/t, biochar at €1.0M and 6,000 t of carbon black sold. Battery-grade conductive carbon black is a separate market with different specifications. Carbon credits and subsidies are not included.</p>

### Operating Costs and Profitability

The first edition gave no operating costs. The model (analysis/economics.py) now adds them for the three site types, at long-run prices. Grey hydrogen and fossil urea are both made from natural gas, so one gas price per case sets both: hydrogen at about one sixteenth of the gas price in euro per kilogram (a little over €2 with gas at €30–40, about €5 at €80), urea at about €240 plus five times the gas price per tonne (about €430 in 2025 with gas near €38; about €640 in November 2026 with gas near €80). The central case uses gas at {{p_gas}}/MWh, about what the market asked in December 2026 for gas delivered in summer 2027, giving hydrogen at {{p_h2}}/kg and urea at {{p_urea}}/t. Since December 2026 the base case also pays for ammonia stripping (Section 3). Capital is charged at 8% over 20 years.

| € million per year, central case | Port: pipeline + CO₂ storage | Rural: urea | Industrial park |
|---|---|---|---|
| Revenue (incl. net gate fees of €{{port_rev_gate}}M) | {{port_R}} | {{rural_R}} | {{park_R}} |
| Electricity (€100/MWh all-in) | {{port_cost_el}} | {{rural_cost_el}} | {{park_cost_el}} |
| Staff ({{staff}} FTE, 24/7 shifts) | {{port_cost_staff}} | {{rural_cost_staff}} | {{park_cost_staff}} |
| Maintenance 3%, insurance and overheads 1% of capital | {{port_cost_maint}} | {{rural_cost_maint}} | {{park_cost_maint}} |
| Membranes, chemicals, plasma consumables, laboratory | {{port_cost_cons}} | {{rural_cost_cons}} | {{park_cost_cons}} |
| Ammonia stripping ({{strip_eur_dig}} per t digestate) | {{port_cost_strip}} | {{rural_cost_strip}} | {{park_cost_strip}} |
| CO₂ transport and storage (€125/t) | {{port_cost_ccs}} | – | – |
| Solid digestate out, {{solids_t}} t at {{dig_price}}/t | {{port_cost_out}} | {{rural_cost_out}} | {{park_cost_out}} |
| **Cash margin (EBITDA)** | **{{port_ebitda}}** | **{{rural_ebitda}}** | **{{park_ebitda}}** |
| Capital charge (8%, 20 years) | {{port_capch}} | {{rural_capch}} | {{park_capch}} |
| **Profit after capital charge** | **{{port_profit}}** | **{{rural_profit}}** | **{{park_profit}}** |
| Simple pay-back | {{port_payback_y}} | {{rural_payback_y}} | {{park_payback_y}} |
| Low case / high case profit | {{port_low}} / {{port_high}} | {{rural_low}} / {{rural_high}} | {{park_low}} / {{park_high}} |

<p class="note">Low case: gas {{p_gas_lo}}/MWh (hydrogen {{p_h2_lo}}/kg, urea {{p_urea_lo}}/t), carbon black €400/t, electricity €130/MWh, top of the capital range, more staff, maintenance 4%, low biogas yield. High case: gas {{p_gas_hi}}/MWh ({{p_h2_hi}}/kg, {{p_urea_hi}}/t), carbon black €1,200/t, €75/MWh (renewable PPA), bottom of the capital range, fewer staff, 2.5%, high biogas yield. CO₂ transport and storage in the North Sea is estimated at €100–150/t (Table.Media, February 2026). Before tax and without subsidies. The farmers' trucking to the ERF is not an ERF cost; it is shown in the size analysis below.</p>

| € million per year after the 8% return | Gas {{p_gas_lo}} (about 2025) | Gas {{p_gas}} (long run) | Gas {{p_gas_today}} (late Dec 2026) | Gas {{p_gas_hi}} (early Dec 2026) | Breaks even at gas |
|---|---|---|---|---|---|
| Port | {{port_g_lo}} | **{{port_g_c}}** | {{port_g_today}} | {{port_g_hi}} | {{port_be_gas}} |
| Rural | {{rural_g_lo}} | **{{rural_g_c}}** | {{rural_g_today}} | {{rural_g_hi}} | {{rural_be_gas}} |
| Industrial park | {{park_g_lo}} | **{{park_g_c}}** | {{park_g_today}} | {{park_g_hi}} | {{park_be_gas}} |

<p class="note">Only the gas price changes between the columns, and with it hydrogen ({{p_h2_lo}} / {{p_h2}} / {{p_h2_today}} / {{p_h2_hi}} per kg) and urea ({{p_urea_lo}} / {{p_urea}} / {{p_urea_today}} / {{p_urea_hi}} per tonne). Alternatively, at long-run gas prices the sites break even with carbon black at {{port_be_cb}} (port), {{rural_be_cb}} (rural) and {{park_be_cb}} (park) a tonne instead of {{p_cb}}. In December 2026 urea was about €545 a tonne in France, a little below the rule.</p>

At long-run prices and with every form of support switched off, a rural site falls short of its 8% return by about €{{rural_loss_abs}} million a year, an industrial-park site by about €{{park_loss_abs}} million, and a port site by about €{{port_loss}} million, because storing CO₂ costs about €{{port_cost_ccs}} million a year without earning anything unless removal credits are sold. The largest new cost of the dry-feed design is the solid digestate: about {{solids_t}} tonnes a year that must be exported or composted, at about €{{port_cost_dig}} million. The range is wide: in the low case (cheap carbon black and hydrogen, expensive electricity) every site type loses {{low_loss_rng}} million a year; in the high case (dear products, cheap electricity) each earns {{high_gain_rng}} million. The swing factors are the hydrogen and carbon black prices, then the biogas yield and electricity. A further gate fee changes the picture: €15 per tonne more on all feed, still below what farmers pay today to export the thick fraction, raises profit by about €{{gate15}} million a year.

### How to Make It Pay

The central case already includes an 8% return on capital, and it switches every form of support off: feed on today's terms, no credits, no subsidies, long-run prices. Four ordinary levers turn it into a profit (€ million per year on top of the 8% return):

| Lever | Port | Rural | Industrial park |
|---|---|---|---|
| Central case, no support | {{port_profit}} | {{rural_profit}} | {{park_profit}} |
| Gate fee €15/t more on all feed | {{port_lev_gate}} | {{rural_lev_gate}} | {{park_lev_gate}} |
| Hydrogen {{p_h2_lever}}/kg (buyer shares its saved EU carbon permits, ~9 kg CO₂/kg) | {{port_lev_h2}} | – | {{park_lev_h2}} |
| Power €80/MWh via a wind or solar contract | {{port_lev_power}} | {{rural_lev_power}} | {{park_lev_power}} |
| BioCCS removal credits €200/t | {{port_lev_ccs}} | – | – |
| **All four levers** | **{{port_lev_all}} (pay-back {{port_lev_pb}} yr)** | **{{rural_lev_all}} ({{rural_lev_pb}} yr)** | **{{park_lev_all}} ({{park_lev_pb}} yr)** |
| … plus solid-carbon credits at €135/t, once a methodology exists | {{port_lev_sc}} | {{rural_lev_sc}} | {{park_lev_sc}} |

A green urea premium is a further lever for rural sites: urea made without fossil gas may fetch more than fossil urea. €50/t changes profit by {{up_50_gain}} million euros a year and €100/t by {{up_100_gain}} million (with the four levers and a €100 premium: {{up_100_lev}} million). It is a model setting, zero in the central case.

The single largest sensitivity is the carbon black price: each €100 per tonne is worth about €{{cb_price_lever}} million a year. A further, unproven upside is battery-grade conductive carbon at roughly €5,000–11,000 per tonne: every 500 tonnes sold that way instead of at commodity grade would add about €2–5 million a year before purification costs, although the battery market absorbs far smaller volumes than tyres and qualification takes 12–24 months. Subsidies (EU Innovation Fund, Flemish support, the Belgian biomethane premium) would come on top.

Seen per tonne of CO₂ removed, a port ERF sells about {{per_t_rev}} of products for every tonne it removes, and the products cover about {{per_t_share}} of all costs, capital included. The remaining gap before credits and gate fees is about {{per_t_gap}} per tonne removed, or about {{per_t_gap_net}} if the ERF's own emissions are first subtracted from the removal. Both figures assume all sold carbon fetches the carbon black price. If the half that goes into concrete, asphalt and soil only fetches filler prices (about {{fill_price}} a tonne), the gap rises to about {{fill_per_t_gap}} per tonne removed ({{fill_per_t_gap_net}} per net tonne), and the port site's result drops from {{port_profit}} to {{fill_port_profit}} million euros a year. Direct air capture suppliers report needing about $670 per tonne just to break even (CDR.fyi and OPIS durable CDR pricing survey, 2025), because they sell nothing else. About {{cb_dur}} of the {{port_rem}} tonnes removed is carbon in concrete and asphalt, which cannot yet earn credits.

### Why Port Sites Lose Money Without Credits

A port site sells almost exactly what an industrial-park site sells: hydrogen into a pipeline (€{{port_rev_h2}}M a year) and carbon black (€{{port_rev_cb}}M). The difference is the CO₂: the park site sells it to greenhouses, while the port site pays about €{{port_ccs_cost}} million a year to condition it and ship it to North Sea storage, with no income until removal credits are sold. The port site is thus the best for the climate (its stored CO₂ is permanent removal) and, without credits, the weakest commercially. Removal credits at €200 a tonne bring about €{{port_cred}} million a year, more than the storage bill.

### Five What-Ifs

- **Injecting gas when it is dear.** One tonne of methane sold as biomethane with an ordinary guarantee of origin (about €15/MWh) earns 15.4 MWh times the gas price plus that premium; split, it earns about {{flex_split_4}} with hydrogen at €4/kg and {{flex_split_5}} at €5/kg (central carbon black and power prices). Injection therefore pays more above about {{flex_ttf_4}}/MWh (hydrogen €4) or {{flex_ttf_5}}/MWh (hydrogen €5); in early December 2026 gas was near €79, and on 23 December near €68. Since grey hydrogen follows the gas price, the two move together; a gas-grid connection gives each site the option to switch. If government asks a site to stop urea production and deliver gas in a crisis, that service should be contracted and paid in advance; EU gas-security rules (Regulation (EU) 2017/1938) already foresee compensation when gas is redirected.
- **Crops with the manure.** With dry feed, grass or catch crops give about as much gas per tonne as the base mix ({{cc_gas_pct}} for one tenth of the feed): they add tonnes where manure solids are short, not richness, and would have to be bought. Dedicated energy crops on farmland are not proposed (land, food competition, fertiliser); catch crops, grass from nature management and roadsides, and crop residues are.
- **More rural sites.** Moving the network mix from 30/40/30 to 20/60/20 (port/rural/park) narrows the network's yearly shortfall before levers from about €{{mix_base_profit_abs}} million to €{{mix_rural_profit_abs}} million with almost the same net climate result ({{mix_base_net}} → {{mix_rural_net}} Mt), but less removal ({{mix_base_rem}} → {{mix_rural_rem}} Mt) and more urea (about {{mix_rural_urea}} t a year), which only helps if it replaces imported fertiliser.
- **Fossil gas in the torches when it is cheap.** At {{fg_gas}}/MWh gas the torches could make hydrogen from natural gas at about {{fg_h2_kg}} a kilo before capital (gas {{fg_gas_cost}}, electricity {{fg_power_cost}}, minus carbon black {{fg_cb_rev}} per tonne of methane), with no CO₂ from the split. It is not removal: the carbon is fossil and is booked separately from the biogenic ledger, and upstream methane leaks and gas lock-in count against it. At most a top-up when gas is cheap and the torches would otherwise idle.
- **Bigger torches, filled from the grid (research idea).** With 50% more torch capacity than its own digesters need, an ERF could split about {{gg_ch4}} t a year of methane drawn from the grid. Only the certified biogenic share counts as removal. Certified manure biomethane at about {{gg_price}}/MWh adds about {{gg_cert_port_rem}} t of removal but costs a port site {{gg_cert_port}} million euros a year (about {{gg_cert_eur_t}} per extra tonne removed): splitting earns only about {{split_eur_mwh}}/MWh before capital, and Dutch unsubsidised manure certificates alone reached €124/MWh in March 2026 [57]. Fossil gas at €40/MWh earns {{gg_fossil_port}} million euros a year at a port site but adds no removal. Worth designing for, not yet worth doing for the climate.

### Power Supply

A standard ERF draws about {{port_gwh}} GWh a year, roughly {{mw}} MW continuously: plasma torches {{plasma_gwh}} GWh, hydrogen compression {{compress_gwh}} GWh (pipeline sites; urea synthesis instead at urea sites), CO₂ conditioning {{co2cond_gwh}} GWh (port sites), other plant loads about {{other_gwh}} GWh (biogas upgrading, membrane filtration, pumps, mixers, separation and buildings) and a heat pump of about {{heatpump_gwh}} GWh. Covering this with on-site solar would need roughly 65 MW of panels, about 60 hectares, so the realistic supply is a high-voltage grid connection (in the capital list) with a power purchase agreement for new wind or solar capacity, rooftop and floating solar for part of the daytime load, and flexibility: a few hours of gas storage lets the torches follow power prices, which swung by €111/MWh within the average day in Belgium in 2025 (Electricity Maps). Contracted renewable power counts in the carbon ledger only if it is additional.

### The Carbon Credit Layer

Carbon credits are kept out of the base case and added as a separate layer. Only the removal box of the ledger (Section 8) can earn removal credits; each tonne is sold once; avoided emissions are not sold as credits, because the fossil hydrogen, carbon black and ammonia plants they replace are in the EU Emissions Trading System or CBAM, and farm methane is in Belgium's national inventory, so those tonnes already count elsewhere.

| Stream | Tonnes per year | Creditable? | Price used (low / central / high, €/t CO₂) |
|---|---|---|---|
| Biogenic CO₂ to geological storage (port sites) | ~{{ccs_credit_base}} net of conditioning electricity | Yes: EU CRCF BioCCS methodology (Delegated Regulation (EU) 2026/285); CO₂ sent to utilisation earns no permanent removal units | 100 / 200 / 350 |
| Solid carbon in durable uses | ~{{cb_dur}} | No approved methodology yet | 0 / 0 / 135 |
| Biochar (optional add-on only) | ~{{bc_removal}} | Yes: CRCF and voluntary standards | ~135 |
| Hydrogen, carbon black, urea replacing fossil products | ~{{port_avo_prod}}–{{rural_avo_prod}} | No (already counted in EU ETS / CBAM) | – |
| Manure methane avoided | ~{{av_ch4}} | No (national inventory; would double count) | – |

<p class="note">Indicative BioCCS credit prices €210–390/t (Senken, 2026); biochar about €135/t (Puro.earth index, August 2026). Offtake contracts for engineered removals fell from 24 million credits in January–August 2025 to 6 million in the same months of 2026, mainly because BioCCS demand fell (Argus Media, September 2026). EU allowance price about €81/t (OPIS, November 2026). Verification, registry fees and buffer contributions are deducted at €0.1M plus 10% of credit revenue.</p>

At €200 per tonne, BioCCS credits add about €{{port_cred}} million a year net to a port ERF. That covers the cost of storage, brings its pay-back to {{port_cred_pb}} years and, with a €15 gate fee, gives a profit of {{port_gate_cred_profit}} million euros a year after the capital charge. Rural and industrial-park sites earn no credits in the central case. If a methodology for solid carbon in durable uses appears at biochar-like prices, every site would gain about €{{solid_c_credit}} million a year. Because the removal market is thin and dominated by a few buyers, credits are treated as upside, not as the basis of the business case.

### Feedstock Price

Each feed stream has its own price (the table in Section 3): the thick fraction of pig slurry free (range: a €15 gate fee to paying €20), solid cattle manure bought at about €3.5 a tonne, poultry manure and cattle thick fraction free, green waste and roadside grass at gate fees of €15 and €12 a tonne, about half of what municipalities pay composters. On average the ERF is paid about €{{feed_price_abs}} a tonne for its feed. The extra price the ERF could pay per tonne, on top of these terms, while still earning 8% on its capital is:

| € per tonne of feed | Low | Central | High |
|---|---|---|---|
| Port: pipeline + CO₂ storage | {{port_maxf_low}} | {{port_maxf_central}} | {{port_maxf_high}} |
| Port, with removal credits | {{port_maxfc_low}} | {{port_maxfc_central}} | {{port_maxfc_high}} |
| Rural: urea | {{rural_maxf_low}} | {{rural_maxf_central}} | {{rural_maxf_high}} |
| Industrial park | {{park_maxf_low}} | {{park_maxf_central}} | {{park_maxf_high}} |

At long-run prices every site type needs a further gate fee rather than being able to pay more. Paying farmers for their waste, as collectors now pay for sorted plastic, becomes possible only with high carbon black and hydrogen prices ({{maxf_high_rng}} per tonne in the high case), or with removal credits for solid carbon.

### Facility Size

The machines have to be paid for, so size matters. Larger ERFs are cheaper per tonne, but every extra tonne has to be trucked from further away, and with dry feed about {{solids_out_pct}} of it goes back out as solid digestate. The model scales each module with its own exponent (Section 7), staff with the square root of size, and trucking at €2.5 per tonne plus €0.15 per tonne-km over a haul radius that grows with the square root of capacity, assuming about {{size_density}} t of ERF feed per km² a year (Flanders' {{avail_t}} million tonnes over 13,625 km²) and {{size_return}} of the tonnage trucked back out.

| Feed per year | Methane | Capital | Profit, no support | Profit, four levers | Trucking per t | Truckloads per working day |
|---|---|---|---|---|---|---|
| 100,000 t | {{sz_100k_ch4}} t | €{{sz_100k_capex}}M | {{sz_100k_base}} | {{sz_100k_lev}} | €{{sz_100k_trk}} | {{sz_100k_trucks}} |
| 200,000 t | {{sz_200k_ch4}} t | €{{sz_200k_capex}}M | {{sz_200k_base}} | {{sz_200k_lev}} | €{{sz_200k_trk}} | {{sz_200k_trucks}} |
| **400,000 t (standard)** | **{{sz_400k_ch4}} t** | **€{{sz_400k_capex}}M** | **{{sz_400k_base}}** | **{{sz_400k_lev}}** | **€{{sz_400k_trk}}** | **{{sz_400k_trucks}}** |
| 600,000 t | {{sz_600k_ch4}} t | €{{sz_600k_capex}}M | {{sz_600k_base}} | {{sz_600k_lev}} | €{{sz_600k_trk}} | {{sz_600k_trucks}} |
| 800,000 t | {{sz_800k_ch4}} t | €{{sz_800k_capex}}M | {{sz_800k_base}} | {{sz_800k_lev}} | €{{sz_800k_trk}} | {{sz_800k_trucks}} |

<p class="note">Port site, central prices, € million per year after an 8% return on capital. Four levers as in How to Make It Pay. Trucking is paid by farmers today and is shown here because it limits size, not as an ERF cost.</p>

Small ERFs do not pay: below about 200,000 tonnes the fixed costs eat the margin. Without support no site type pays at the standard size at long-run prices; a rural site would only get there at about a million tonnes a year. In Flanders feedstock is dense enough that trucking stays cheap as plants grow, so profit with the levers keeps rising with size, but more slowly beyond about 400,000 tonnes, while truck traffic, collection area, permits and concentration risk keep growing. The standard ERF is therefore {{feed}} tonnes a year, with an average haul of about {{haul_km}} km and about {{trucks_day}} truckloads a working day. Europe's largest manure biogas plant, Korskro in Denmark, already handles about 700,000 tonnes a year from some 100 farmers within 25 km, so the size is proven for digestion. Larger plants make sense where feedstock is very dense, smaller ones where it is sparse or as spokes of a hub. A single ERF in Antwerp for all of Flanders would need about {{giant_trucks}} truckloads per working day, cost some €{{giant_meur}} million a year in transport and emit about {{giant_co2}} t of CO₂ from trucks.

### Tier 1, Hub-and-Spoke: Move Gas, Not Manure

Since December 2026 this is the second tier of the network (Section 8). Local digesters of around 60,000 t (new, or existing biogas plants retrofitted) upgrade their biogas and inject biomethane into the gas grid; a central plasma hub in the Port of Antwerp withdraws the same quantity against green-gas certificates and splits it next to the existing hydrogen pipelines and the planned CO₂ network. The Flemish regulator has issued guarantees of origin for green gas since 2020, and Belgium's first direct injection into the Fluxys high-pressure network took place in 2025. A hub splitting 100,000 t of methane a year would be fed by about {{hub_spokes}} spokes, produce about 25,000 t of hydrogen and 75,000 t of carbon, need about {{hub_mw}} MW of power and cost about {{hub_capex}}.

At central prices splitting earns about {{hub_split}} per MWh of biomethane after electricity, against about {{hub_spoke}}/MWh to produce biomethane and move it through the grid (EU average production cost 2025: €61/MWh, ACER; Ifri puts the European average at €75–80/MWh) and about {{hub_cost}}/MWh for the hub's own capital and running costs: a thin chain margin of about {{hub_margin}}/MWh. The decisive risk is the certificate market. Manure biomethane with its certificates fetched about €103/MWh in transport-fuel markets in 2025; if spokes can sell there, the hub cannot match that price unless hydrogen or carbon prices are high. Further trade-offs: the biogenic CO₂ is separated at the spokes in small quantities and is vented unless liquefied and delivered to Antwerp, so the stored-CO₂ removal is lost; under mass balance the carbon at the hub physically derives from grid gas, which supports avoided-emission claims but is unlikely to support removal credits for the solid carbon; distribution grids saturate in summer and may need reverse-flow compression into the transmission grid (ENTSOG); and many small upgraders mean many sources of methane slip. The gains are no long-distance manure haulage, local digestate handling under local nutrient rules, faster deployment through existing plants, and scale where it matters: one plasma plant, one power connection, one carbon-black logistics site and direct access to hydrogen pipelines. In Flanders the stand-alone ERF hubs on dry feed come first; gas from farm digesters is added as it comes, and every ERF is designed to take it.

### Retrofitting Existing Biogas Plants

Flanders has dozens of agricultural and food-industry digesters that burn biogas in engines for green power. Their green-power certificates run for a fixed support period with extension options, and the Flemish government expects many biogas installations to reach the end of that period in the coming years; since September 2026 no certificates are awarded for hours with negative power prices. Adding gas upgrading and an injection cabin, in the order of €2–3.5 million for a 60,000-tonne plant, turns such a plant into a spoke, and in 2026 the Belgian gas sector federation offered an investment premium for biomethane installations, including those added to existing biogas plants. In December 2026 an existing biogas plant in Arendonk started injecting 735 Nm³ of biomethane an hour after such a retrofit, and it liquefies its CO₂ for sale [59]. These plants are the natural first customers of the hub-and-spoke model and the obvious hosts for the Phase 2 slipstream pilot.

### The Optional Biochar Add-On

Pyrolysis of the solid digestate remains available as a bolt-on. At the standard size and in the central case it would yield about {{bc_t}} t of biochar (€{{bc_sales}}M at €300/t) and about {{bc_removal}} t of removal credits (about €{{bc_credits}}M at €135/t), avoid part of the soil-improver export, and cost a pyrolysis unit and belt dryer (about €{{bc_capex}}M), electricity for a heat pump to close a heat gap of about {{bc_gap}} GWh, maintenance and staff. Net of its capital charge it earns about {{bc_net}} million euros a year (range {{bc_net_rng}} million): a modest gain at the larger size, worth adding where removal credit prices are higher, where solar drying is available, or where the solids cannot be exported, but not part of the base design.

## 11. Logistical Geography: The Flemish Deployment Model

Processing the {{avail_t}} million tonnes a year of dry feed takes about {{facilities}} ERFs at the {{feed}}-tonne standard size, rural and industrial-park sites first, but they need not be identical. Larger ERFs can serve regions with dense feedstock, or the network can be organised as hub-and-spoke around a port hub fed by existing biogas plants (Section 10). Smaller ERFs can serve areas with sparse feedstock, and only sites near suitable sludge add the optional sludge line.

- **Canals and ports:** bulk urea and carbon black travel more cheaply by barge than by road, so ERFs should sit in ports or along waterways such as the Albert Canal. Where the optional rock-weathering route is used, basalt could come from European quarries (for example in the German Eifel) over the Rhine, Meuse and Scheldt waterways.
- **Ammonia as barge fuel (option):** urea sites make ammonia on the way to urea. If ammonia-fuelled barges become available, such a site could supply part of its own transport fuel. This is a possibility, not part of the base design.
- **Return loads:** trucks that bring manure solids or green waste can take solid digestate, liquid fertiliser or soil improver back after washing. With dry feed the outgoing products are about {{size_return}} of the incoming tonnage, so return loads matter.

## 12. The Experimental Rollout: A Phased Integration Strategy

The rollout is phased so that each step is proven before the next one is paid for. It starts at existing Flemish biogas plants and needs equipment suppliers willing to provide test material and units:

- **Phase 1: Prove the Carbon Black.** The carbon decides the business case: every €100 per tonne on the carbon black price changes an ERF's yearly result by about €{{cb_price_lever}} million (Section 10). Phase 1 therefore answers four questions about plasma carbon black made from methane before any ERF is built, using commercial samples from existing plasma installations. (1) *Grade*: particle size, surface area, structure and purity, measured by an independent tyre or compound laboratory against furnace grades such as N550. (2) *Buyers*: which users (tyres and rubber, concrete and asphalt, batteries) would take it, in what volumes. (3) *Price*: letters of intent at a stated price range. (4) *Filtering*: whether it can remove siloxanes and other impurities from biogas in the ERF's own gas cleaning and, for sites with the optional sludge line, heavy metals, PFAS and pharmaceuticals from real Flemish sludge liquids, tested both as made and after CO₂ activation at 850–900 °C (Section 4), side by side with commercial activated carbon. If the carbon cannot filter, the ERF buys activated carbon and all the carbon is sold; the plan still works. If no buyer will pay a fair price, the business case is revised before capital is committed. If grade, buyers and price are confirmed, the project proceeds to Phase 2.
- **Phase 2: The Slipstream Micro-Pilot.** Once Phase 1 has confirmed the carbon black, a continuous pilot splitting one tonne of methane a day should be added to an existing Flemish biogas plant, ideally one whose green-power support is ending. Operating on a small biogas slipstream with containerised units—a biogas upgrading skid and a plasma torch, plus nitrogen and urea skids only where the site needs them—this phase will measure uptime, electricity use, carbon quality and methane losses before any larger investment. The total capital requirement is estimated at €4.5 million to €7.0 million (Class 5 engineering projection), a size that fits the EU Innovation Fund's call for small-scale projects by SMEs (capital €2.5–20 million; open since 4 December 2026, first deadline 23 March 2027).
- **Phase 3: Retrofits First, Then the First Facility.** Existing biogas plants add upgrading and supply biomethane, the cheapest and fastest step (Section 10). With pilot data, binding vendor quotes and a life-cycle assessment, the first full ERF or a port hub follows; the Innovation Fund's net-zero technologies call for small and medium-scale projects (capital €2.5–100 million) is the natural grant route. Grants go to the operating companies and research partners, not to Elementals Recycling itself.

## 13. Conclusion

Organic waste does not have to be a carbon source. Digest it, split its methane, keep the carbon solid and use the hydrogen where fossil hydrogen is used today, and a large share of its carbon stays out of the air: about {{gas_c_kept}} of all the carbon in the biogas at a port site, about {{port_rem}} tonnes of CO₂ a year per ERF booked as removal (the carbon-black part not yet certifiable), plus the fossil emissions its products replace. For the climate, splitting beats burning and, wherever the hydrogen replaces fossil hydrogen, it beats injecting biomethane into the gas grid; the digesters, nutrient recovery and clean water are worth building either way.

The numbers also show what is not yet true. No site type pays for itself without support at long-run prices; the nitrogen-rich dry feed needs ammonia stripping before it can be digested reliably; Flanders has feed for about {{facilities}} ERFs, not the 21 of earlier editions, removing about {{fl_rem}} million tonnes of CO₂ a year before farm gas is added; the carbon black from biomethane has not yet been qualified by buyers; the plasma units and the small ammonia and urea plants have no public prices; and certified removal credits for carbon in concrete, asphalt or soil do not exist yet. These are the questions Phase 1 and the pilot are designed to answer, in that order, before any full ERF is built.

Organic waste is not a problem. It is a resource waiting to be returned to its elemental form.

The component technologies exist. The integration is ready to be tested.

<p class="closing">Let's get to work!</p>

## References

1. IEA (2025), *Outlook for Biogas and Biomethane*: sustainable biogas potential. https://www.iea.org/reports/outlook-for-biogas-and-biomethane/key-findings
2. IEA (2024), *Global Hydrogen Review 2024*: emissions of unabated natural-gas hydrogen (10–12 kg CO₂e/kg). https://www.iea.org/reports/global-hydrogen-review-2024
3. IEA (2025), *Global Hydrogen Review 2025*: global hydrogen demand. https://www.iea.org/reports/global-hydrogen-review-2025/executive-summary
4. IPCC (2014), *Fifth Assessment Report*: GWP100 of methane (28) and nitrous oxide (265).
5. IPCC (2006), *Guidelines for National Greenhouse Gas Inventories*, Vol. 3: carbon black process emissions; IPCC (2019) Refinement, Vol. 4, Ch. 11: direct N₂O emission factor (1%).
6. TNO (2020), *Decarbonisation options for the Dutch carbon black industry* (about 3.3 t CO₂ per t at Cabot Rotterdam). https://publications.tno.nl/publication/34638339/Cj10rg/chikri-2020-decarbonisation.pdf
7. Rosner et al. (2023), *Journal of Cleaner Production*: carbon black life-cycle emissions. https://doi.org/10.1016/j.jclepro.2023.140224
8. ETRMA end-of-life tyre data, Europe 2017, via *European Rubber Journal*. https://www.european-rubber-journal.com/article/2068946/etrma-reports-steady-trend-in-tire-recycling-rates
9. Brienza et al. (2021), techno-economic assessment of a full-scale biogas refinery producing bio-based fertilisers (Ghent University). https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8216695/
10. VLM (2026), *Bemestingsnormen 2026* (nitrogen per tonne of manure); VLM, *Mestrapport*. https://www.vlaanderen.be/publicaties/mestrapport
11. Statistiek Vlaanderen, processing and export of animal manure. https://www.vlaanderen.be/statistiek-vlaanderen/milieu-en-natuur/verwerking-en-export-van-dierlijke-mest
12. Flemish government (2026), *VEKP-voortgangsrapport 2026*: emissions of the Flemish non-ETS sectors. https://www.vlaanderen.be/veka/vekp-voortgangsrapport-2026-uitstoot-vlaamse-esr-sectoren-22-lager-dan-in-2005
13. Statistiek Vlaanderen, *Broeikasgasemissies*. https://www.vlaanderen.be/statistiek-vlaanderen/milieu-en-natuur/broeikasgasemissies
14. Flemish government, measures to reduce nitrogen (Nitrogen Decree, 24 January 2024). https://www.vlaanderen.be/stikstof-in-vlaanderen/maatregelen-om-stikstof-terug-te-dringen
15. BESIX, Aquafin sludge mono-treatment plant, Ghent. https://www.besix.com/en/projects/aquafin-sludge-mono-treatment-plant
16. Environment Agency (UK) (2025), *Rapid evidence assessment of PFAS incineration and alternative remediation methods*. https://www.gov.uk/government/publications/rapid-evidence-assessment-of-pfas-incineration-and-alternative-remediation-methods
17. Korskro biogas plant (Nature Energy): Landbrugsavisen; World Biogas Association; Efacec. https://landbrugsavisen.dk/dronerne-floej-over-byggepladsen-verdens-stoerste-biogasanlaeg-holdt-rejsegilde-128346
18. CDR.fyi and OPIS (2025), *Durable CDR Market Pricing Survey*. https://www.cdr.fyi/blog/cdr-pricing-survey-jan-2025
19. Regulation (EU) 2024/3012 (CRCF) and Delegated Regulation (EU) 2026/285: certification methodologies for permanent removals. https://climate.ec.europa.eu/areas-action/carbon-removals-and-carbon-farming/certification-methodologies_en
20. ACER (2025), European hydrogen markets: cost of conventional hydrogen. https://acer.europa.eu/monitoring/European-hydrogen-markets-2025
21. ACER, biomethane production costs and prices. https://aegis.acer.europa.eu/chest/dataitems/1226/view
22. Table.Media (2026), CO₂ transport and storage costs. https://table.media/en/climate/news-en/ccs-transportation-and-storage-likely-to-be-even-more-expensive-than-expected
23. Electricity Maps, Belgium grid review 2025. https://www.electricitymaps.com/grid-in-review-2025/belgium
24. EU CBAM default emission intensities (urea). https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en
25. Procurement Resource, carbon black price trends (N550, Europe). https://www.procurementresource.com/resource-center/carbon-black-price-trends
26. *MRS Bulletin* (2022), markets for the carbon from methane pyrolysis. https://doi.org/10.1557/s43577-021-00118-z
27. Zhou et al. (2024), CO₂ activation of carbon black, *RSC Advances* 14, 15656. https://doi.org/10.1039/D4RA01486C
28. ICIS (2022), Monolith's Olive Creek methane pyrolysis plant. https://icis.com/explore/resources/news/2022/01/05/10722011/insight-us-monolith-to-expand-world-s-largest-methane-pyrolysis-plant
29. *The Chemical Engineer*, "Can HiiROC's zero-emission hydrogen pass the tyre test?". https://www.thechemicalengineer.com/features/can-hiiroc-s-zero-emission-hydrogen-pass-the-tyre-test/
30. Liebreich Associates (2023), *Clean Hydrogen Ladder, Version 5.0* (CC BY 4.0). https://mliebreich.substack.com/p/hydrogen-ladder-version-50
31. Energinet figures via Biogas Danmark (2026): biogas over 40% of Danish gas use in 2025. https://www.doi.dk/en/havenergi/artikel/biogas-stod-for-over-40-pct-af-danmarks-gasforbrug-i-2025-men-potentialet-er-stoerre
32. Saunois et al. (2025), *Global Methane Budget 2000–2020*, *Earth System Science Data* 17. https://doi.org/10.5194/essd-17-1873-2025
33. McBride et al. (2025), enhanced weathering field trial in Scotland, *Frontiers in Climate*. https://doi.org/10.3389/fclim.2025.1606574
34. Regulation (EU) 2017/1938 on security of gas supply. https://eur-lex.europa.eu/eli/reg/2017/1938/oj
35. ARENA, *The Hazer Process Commercial Demonstration Plant*. https://arena.gov.au/projects/the-hazer-process-commercial-demonstration-plant
36. United Utilities and Levidian (2022), *The sustainable biogas, graphene and hydrogen LOOP, Phase 1*, BEIS Hydrogen BECCS Innovation Programme. https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1165518/uu-ph1-redacted-report.pdf
37. Monolith (2026), *Olive Creek Expansion*, town hall handout, 25 February 2026. https://monolith-corp.com/storage/images/photos/town-hall-handouts---overview-2.25.2026.pdf
38. S&P Global Commodity Insights (29 July 2026), *Europe weighs firmer soybean meal prices amid Brazil's weakening processing margins* (European Commission data: Brazil 52% of EU soybean meal imports). https://www.spglobal.com/energy/en/news-research/latest-news/agriculture/072926-europe-weighs-firmer-soybean-meal-prices-amid-brazils-weakening-processing-margins
39. Protein Production Technology, *Manufacturing new frontiers*, citing researchers at the Swedish University of Agricultural Sciences. https://proteinproductiontechnology.com/features-posts/manufacturing-new-frontiers
40. Feedipedia (INRAE, CIRAD, AFZ, FAO), *Azolla (Azolla spp.), dried*: crude protein 21.5% of dry matter on average (10.7–31.8%). https://feedipedia.review.fao.org/node/12803
41. FAO (2009), *Use of algae and aquatic macrophytes as feed in small-scale aquaculture: a review*. https://fao.org/4/i1141e/i1141e02.pdf
42. Aquafin, *Nutrients from wastewater*, presentation including the Leuven struvite plant and its VLAREMA end-of-waste compliance. https://vb.nweurope.eu/media/8137/bsaerens.pdf ; Water Science & Technology, full-scale phosphorus recovery from digested sludge at Leuven. https://www.pubmed.gov/33288315/
43. ArcelorMittal Belgium, *Build started on plant recovering energy from wastewater of 4 million inhabitants from 2027*. https://belgium.arcelormittal.com/en/?p=4886 ; Belga News Agency, €200 million sludge processor. https://www.belganewsagency.eu/sludge-processor-to-recover-energy-from-wastewater-at-arcelormittal-ghent-site
44. P-REX, *Technical factsheets* (AirPrex: 7% of P in sludge input). https://zenodo.org/record/242550/files/Technical%20Factsheets.pdf ; struvite recovery efficiency 10–50%. https://par.nsf.gov/servlets/purl/10249594
45. Commission Delegated Regulation (EU) 2021/2086 (precipitated phosphate salts and derivates, CMC 12). https://eur-lex.europa.eu/eli/reg_del/2021/2086/oj/eng
46. Directive (EU) 2024/3019 on urban wastewater treatment (recast): European Parliament summary. https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1799240 ; EUR-Lex summary. https://eur-lex.europa.eu/EN/legal-content/summary/urban-wastewater-treatment-from-2027.html ; ESPP proposals on Article 20. https://phosphorusplatform.eu/images/Regulatory%20activities/ESPP%20proposals%20UWWT%20P%20reuse-recovery%20v18_1_25.pdf
47. Herzel, Aydin and Adam (2021), sewage sludge ash treated with potassium sulfate, *J. Material Cycles and Waste Management*. https://link.springer.com/article/10.1007/s10163-021-01288-3 ; University of Girona, potassium struvite from centrate after partial nitritation–anammox. https://dugi-doc.udg.edu/handle/10256/16605
48. Arcadis, *RWZI Deurne* (Aquafin sludge line, 10,000 t dry solids a year). https://www.arcadis.com/nl-be/projects/europe/belgium/rwzi-deurne
49. Flemish government, *PFAS in surface water and drinking water*. https://www.vlaanderen.be/pfas-vervuiling/pfas-in-oppervlaktewater-en-drinkwater
50. US Patent 12,528,698, *Plasma induced hydrogen production* ("Carbon black is virtually 97% or higher elemental carbon"). https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12528698
51. Coke and Chemistry (2022), carbon material from methane conversion in a UHF discharge plasma: 99.4 wt% carbon. https://link.springer.com/article/10.3103/S1068364X22030036
52. Pig Business, *Meer Vlaamse varkensmest naar Frankrijk* (thick fraction of Flemish pig slurry, 18 kg P₂O₅ per tonne after a centrifuge). https://www.pigbusiness.nl/artikel/137722-meer-vlaamse-varkensmest-naar-frankrijk
53. Feed prices: Varkensbedrijf, *Toekomst voor monomestvergisting op varkensbedrijven* (€17/t to export thick fraction). https://www.varkensbedrijf.nl/mest/mestvergisting/toekomst-voor-monomestvergisting-op-varkensbedrijven/ ; Boerderij, *Franse aanpak voor varkensmest stapje dichterbij* (Cooperl pays €20/t). https://www.boerderij.nl/franse-aanpak-voor-varkensmest-stapje-dichterbij ; IVAREM, tariff decision April 2024 (green waste €30.04/t, roadside grass €24.01/t). https://www.ivarem.be/sites/default/files/2024-06/242_20240419.pdf
54. Asam et al. (2011), how can we improve biomethane production per unit of feedstock in biogas plants?, *Applied Energy* (pressed fibre 161 L CH₄/kg VS). https://www.ucc.ie/en/media/research/hydromet/AsamPaper.2011.pdf ; Saxon State Office (LfULG), *Biogas* (gas yields of solid manure and poultry manure). https://opus4.kobv.de/opus4-slbp/files/1301/biogas06.pdf ; Price-Allison et al. (2020), road-verge grass for anaerobic digestion (222 mL CH₄/g VS). https://eprints.whiterose.ac.uk/160532
55. Pantelopoulos and Aronsson, two-step separation of pig slurry (14.4% of N and 73.8% of P to the solid fraction), SLU. https://pub.epsilon.slu.se/id/document/20364002
56. Dry anaerobic digestion economics, *Waste Management* 128 (2021) 122–131 (capital about $360 per tonne of yearly capacity at 300,000 t). https://par.nsf.gov/servlets/purl/10333147
57. S&P Global Platts (March 2026), Dutch unsubsidised manure biomethane GOs at €123.6/MWh. https://www.spglobal.com/energy/en/news-research/latest-news/agriculture/030526-dutch-ere-biotickets-trigger-strong-biomethane-gains
58. VLM, explanatory note on processing units (manure counts as processed when its nutrients no longer end up on Flemish farmland). https://www.vlm.be/nl/SiteCollectionDocuments/Mestbank/Formulieren/aangifte%20VLM/2024/Toelichting_aangifte_be(ver)werkingseenheid.pdf
59. gasworld (December 2026), *EnviTec starts Belgian biomethane production alongside CO₂ recovery* (Arendonk; 14 Belgian injection sites and 408.7 GWh in 2025, Gas.be). https://www.gasworld.com/story/envitec-starts-belgian-biomethane-production-alongside-co2-recovery/2266539.article/
60. Jiang et al. (2019), Ammonia inhibition and toxicity in anaerobic digestion: a critical review, *Journal of Water Process Engineering* 32, 100899. https://doi.org/10.1016/j.jwpe.2019.100899 ; high-solids digestion of chicken manure, *Energies* 16 (2023) 4675. https://mdpi.com/1996-1073/16/12/4675/htm
61. IPCC (2019), *Refinement to the 2006 Guidelines*, Vol. 4, Ch. 10, Table 10.21 (direct N₂O emission factors for manure management: solid storage 0.010, anaerobic digester 0.0006 kg N₂O-N per kg N); EU provisional CBAM benchmark for ammonia, 1.57 t CO₂e/t (Argus, November 2025). https://www.argusmedia.com/en/news-and-insights/latest-market-news/2755358-eu-cbam-draft-sets-dual-methods-for-free-allowances

All calculations: https://github.com/Elementals-Recycling/elementalsrecycling.org (analysis/ledger.py, economics.py, inject_vs_split.py, numbers.py). Further sources for individual figures are listed on the pages of elementalsrecycling.org.

## Research Priorities

To systematically derisk the capital investment and transition the ERF architecture from conceptual blueprint to physical infrastructure, the following critical empirical evaluations must be executed:

1. **Prove the carbon black (Phase 1):** establish its grade, buyers and price, and test its adsorption of siloxanes and, for the optional sludge line, of heavy metals, PFAS and pharmaceuticals from Flemish sludge as made and after CO₂ activation, against commercial activated carbon.
2. **Run the plasma unit continuously:** on a biogas side stream from mixed farm and municipal waste, measuring fouling and energy use.
3. **Measure nutrient recovery:** how much nitrogen, phosphorus and potassium each separation step recovers, and whether the liquid concentrate meets the RENURE criteria.
4. **Perform a Life-Cycle Assessment (LCA):** conduct a peer-reviewed LCA of the fully integrated system that validates each line of the Section 8 carbon ledger against measured pilot data, and adds the flows not yet counted (recovered nutrients replacing mineral fertiliser, nitrous oxide, rock weathering). The manure methane baseline (1.4 kg CH₄ per tonne avoided in storage) must be checked against Flemish manure types and storage practice.
5. **Techno-economic analysis (TEA):** check operating costs, gate fees and offtake contracts against pilot data, as a basis for financing.
6. **Check the legal status of the products:** test the fertilisers against the RENURE criteria and any vitrified residue against the VLAREMA leaching limits.
7. **Obtain vendor-specific FEED quotes:** secure preliminary front-end engineering design quotes from plasma, biogas upgrading, ammonia and urea synthesis vendors for the units in Section 7, to replace the scaled CAPEX estimates with binding figures.
8. **Choose the hydrogen pathway per site:** green urea, pipeline or on-site use, and check for each site that the hydrogen replaces fossil hydrogen (the one assumption that decides splitting against injecting biomethane).
9. **Measure the feed:** whether the nitrogen-rich dry mix can be digested without ammonia inhibition, and what removing ammonia costs; the gas yield of Flemish thick fractions (fresh and stored), how much thick fraction, solid cattle manure and poultry manure farmers will actually deliver and at what price, whether ERF products count for the Flemish manure-processing obligation (VLM), and the real cost of dry digestion and of moving the solid digestate on.

These priorities form the empirical basis for Phase 1 (proving the carbon black) and the Phase 2 slipstream micro-pilot outlined in Section 12.

## Annex A. Region 2: Denmark (first model, December 2026)

**What Denmark already has.** Denmark is the opposite case to Flanders. Biogas covered more than 40% of Danish gas use in 2025, and about 60 biogas plants feed the gas grid [A1, A2]. About {{dk_bm_twh}} TWh of biomethane was injected in the gas year to September 2025, roughly {{dk_bm_kt}},000 t of methane [A3]. Digesters take about a third of Danish slurry and manure, and the sector aims for 70% [A4]. Since September 2026, CO₂ from Danish biomethane plants can be shipped to Greensand, the first commercial CO₂ store in the EU (up to 400,000 t a year in phase 1) [A5]. The hydrogen pipeline to Germany is planned for the end of 2031 at the earliest [A6]. A nationwide measurement of 80 plants found an average methane loss of 2.8% of production [A7]. New plants receive a price premium per GJ injected for 20 years, and subsidised biomethane gets no guarantees of origin for export [A8].

**The Danish ERF: a split module.** Denmark does not need new digesters to start; it needs a reason to split the gas instead of injecting it. The Danish ERF is a split module beside a large existing plant: plasma torches, a urea unit and a grid connection. It takes the cleaned biomethane, splits it, and turns the hydrogen into green urea until the pipeline opens. The urea takes about {{dk_urea_co2}} t a year of the plant's own CO₂. At a plant that already ships its CO₂ to storage, that would be storage lost, so the first modules belong at plants that do not store their CO₂ yet.

**One module, central case.** For a plant the size of Korskro, about {{dk_ch4}} t of methane a year [A9]:

| Item | Central case |
|---|---|
| Investment (urea unit included) | about €{{dk_capex}}M (€{{dk_capex_pipe}}M once hydrogen can go by pipeline) |
| Sales: {{dk_urea}} t urea, {{dk_cb}} t carbon black | about €{{dk_rev}}M a year |
| Running costs ({{dk_gwh}} GWh at {{dk_power}}/MWh, staff, upkeep) | about €{{dk_opex}}M a year |
| Capital, 8% over 20 years | about €{{dk_capch}}M a year |
| Most it can pay for the biomethane | {{dk_be}}/MWh (range {{dk_be_rng}}) |
| Profit if the gas is worth €50 / €70 / €90 per MWh | {{dk_profit50}}M / {{dk_profit70}}M / {{dk_profit90}}M a year |

Machine prices are scaled from the Flemish ERF (Section 7) plus 15% for tie-in; Class 5 estimates. With urea at {{urea_dec}} a tonne (France, early December 2026) instead of {{p_urea}}, the most a module can pay falls to {{dk_be_urea_dec}}/MWh. Plants without subsidy, or whose premium is ending, are the first targets, because the newest subsidised plants earn more from injecting than a module can pay.

**The ledger, compared with injecting the same gas** (t CO₂e a year, GWP100). Removal: carbon in durable uses {{dk_l_rem}}. Avoided: fossil urea replaced {{dk_l_urea}}; furnace black, production {{dk_l_cbprod}} and end of life {{dk_l_cbeol}}. Emitted because of the split: fossil gas filling the gap in the grid {{dk_l_fill}}, its upstream leak {{dk_l_leak}}, electricity at {{dk_grid}} g/kWh {{dk_l_power}}. Net: about +{{dk_l_net}} t a year while fossil gas fills the gap, and about +{{dk_vs_2034}} t once Danish gas is all biogas. The digesters, the plant's methane loss and its other CO₂ happen either way and are left out. Splitting a quarter of Danish biomethane would take about {{dk_cty_mod}} modules and remove about {{dk_cty_rem}} Mt of CO₂ a year.

**Open questions.** What Danish plants really earn per MWh (gas, guarantee of origin and premium differ per plant); whether a plant could keep its premium when it splits instead of injects; Danish buyers for urea and carbon black. No Danish company or body has been asked or has agreed to anything.

**Annex A sources.** [A1] Biogas Danmark / Energinet, January 2026. [A2] DK Havenergi, "60 biogas plants now deliver gas to the grid", April 2026. [A3] Mordor Intelligence, Denmark renewable gas from waste market, citing Energinet. [A4] Irish Farmers Journal, "Danish AD plants buy manure from livestock farms". [A5] World Oil, "INEOS launches EU's first full-scale offshore CO₂ storage operation", 18 September 2026. [A6] Clean Energy Wire, "Danish-German hydrogen pipeline delayed by three years". [A7] Danish Energy Agency, methane emissions from Danish biogas plants, version 1.1, November 2025. [A8] Enerdata, EC approval of the Danish biomethane aid scheme; Danish Energy Agency, consultation note on GOs for subsidised biomethane. [A9] Landbrugsavisen, Korskro plant. Model: analysis/region_denmark.py.


## Annex B. Region 3: California (first model, December 2026)

**What California already has.** Dairy and livestock make more than half of California's methane emissions [B1]. Groups of dairy digesters send raw biogas through their own pipelines to one upgrading hub that feeds the utility gas grid: Aemetis, for example, runs 14 digesters at 17 dairies, about 600,000 MMBtu of gas a year, piped 36 miles to a hub at Keyes [B2, B3]. This is the Tier 1 "move gas, not manure" model of Section 10 in practice. Dairy gas sold as vehicle fuel earns federal D3 RINs (11.7 per MMBtu), state LCFS credits (about $88 a tonne in November 2026) and a federal tax credit, about $60–90 per MMBtu in total [B2, B4, B5]. The amended LCFS phases out avoided-methane crediting for biomethane used as a combustion fuel but keeps it for biomethane used to make renewable hydrogen; projects that break ground after 2029 stop earning credits after 2040 [B6]. Industrial electricity cost about 21.6 US cents per kWh in 2025 [B7] and the grid emits about {{ca_grid}} g CO₂e per kWh [B8]. California's first CO₂ store started injecting in May 2026 at Elk Hills, Kern County [B9]. The state's hydrogen hub, ARCHES, paused after federal funding ended in 2025 [B10].

**The California ERF: a split module at a dairy biogas hub,** with a urea unit for Central Valley farms. For a hub of about {{ca_ch4}} t of methane a year, central case: investment about €{{ca_capex}}M; sales of {{ca_urea}} t urea and {{ca_cb}} t carbon black about €{{ca_rev}}M a year; running costs about €{{ca_opex}}M ({{ca_gwh}} GWh at {{ca_power}}/MWh); capital about €{{ca_capch}}M a year. The module can pay at most about {{ca_be}}/MWh for the gas ({{ca_be_usd}}/MMBtu; range {{ca_be_rng}}), against {{ca_rng_eur}}/MWh that dairy gas earns with its credits. Matching that would cost about {{ca_profit_rng}}M a year.

**Climate, compared with injecting** (t CO₂e a year): removal {{ca_l_R}}; avoided {{ca_l_A}} (urea {{ca_l_urea}}, carbon black {{ca_l_cb}}); emitted {{ca_l_E}} (fossil gas filling the gap and its leak {{ca_l_fill}}, electricity {{ca_l_power}}); net about +{{ca_l_net}}, less than in Denmark because the power grid is dirtier.

**Conclusion and open question.** California is the hardest region so far: at today's credits the gas is worth far more as vehicle fuel than a split module can pay. Splitting pays there only if the credits follow the gas into the module, for instance if plasma hydrogen from dairy biomethane counts as renewable hydrogen under the LCFS. That question goes to CARB first, together with a solar power contract in place of grid power. No Californian company or body has been asked or has agreed to anything.

**Annex B sources.** [B1] CARB, Summary Report of Airborne Methane Plume Imaging Studies: Dairy Farms and Digesters, January 2026. [B2] Bioenergy International, "Aemetis brings two new digesters online", 2026. [B3] Bioenergy News, "Aemetis starts two new dairy digesters as California RNG network expands", 2026. [B4] CARB, Monthly LCFS Credit Transfer Activity Report, November 2026. [B5] The Bullvine, D3 RIN and LCFS revenue stack for dairy RNG, 2025 prices. [B6] CARB, LCFS amendments (November 2024); Los Angeles County summary of the adopted amendments. [B7] US Chamber of Commerce, 2025 electricity price map (EIA data). [B8] LowCarbonPower, California, September 2025 – August 2026. [B9] California Resources Corporation, Carbon TerraVault storage sites. [B10] ENR, "Two hydrogen hubs respond to sudden federal funding cuts", November 2025. Model: analysis/region_california.py.
