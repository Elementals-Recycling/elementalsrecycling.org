<div class="cover" markdown="1">

# Elementals Recycling

<p class="subtitle">Returning Waste to Its Elemental Form</p>

<p class="subsub">A Blueprint for Permanent Carbon Storage and Nutrient Recovery from Municipal, Industrial, and Agricultural Waste</p>

<p class="byline">Author: Danny Eskens | First published: July 9, 2026 | Revised draft v1.6: December 2026</p>

<p class="notice">Prepared for review. All mass-balance, equipment-sizing, and economic figures in this document are engineering projections (Class 5) pending pilot-scale validation as described in Section 12.</p>

</div>

<div class="abstract" markdown="1">

## Abstract

Organic waste is usually a carbon source: when manure, crop residues and food waste rot, or when their biogas is burned, their carbon returns to the air. This paper describes how the same waste can become a carbon sink. Biogenic methane is too valuable to burn. The Elementals Recycling Facility (ERF) digests manure, crop residues, household organics and food-industry residues and, instead of burning the biogas, splits its methane into solid carbon and hydrogen by methane pyrolysis (CH₄ → C + 2H₂), here with plasma torches. The carbon is sold as carbon black or kept in concrete, asphalt and soil; the hydrogen becomes green urea at rural sites or goes by pipeline to industry; the biogas CO₂ is stored underground or bound in urea; and the nutrients in the digestate return to the land. A separate line digests sewage sludge and fits around Flanders' new sludge mono-incinerator.

A carbon ledger that keeps permanent removal, avoided emissions and the ERF's own emissions strictly apart gives, for a port ERF of {{feed}} tonnes of wet waste a year, about {{port_rem}} tonnes of CO₂ permanently removed and {{port_avo}} tonnes avoided, against {{port_emi}} tonnes emitted: a net benefit of about {{port_net}} tonnes CO₂e a year (range {{port_net_rng}}). About {{gas_c_kept}} of all the carbon in the biogas stays out of the air for good. Compared with injecting the same biomethane into the gas grid, splitting does better by about {{ivs_central}} tonnes CO₂e per tonne of methane when the hydrogen replaces fossil hydrogen ({{ivs_urea}} as green urea); it does worse ({{ivs_noadd}}) only if clean hydrogen would be made anyway while fossil gas remains in the grid.

The ERF needs an estimated {{capex_all_rng}} of capital (Class 5) and earns €{{port_R}}–{{rural_R}} million a year from its products at central prices. With every form of support switched off, no site type covers an 8% return on capital (port {{port_profit}}, rural {{rural_profit}}, industrial park {{park_profit}} million euros a year). Four ordinary levers (a modest gate fee, a hydrogen price that shares the buyer's saved carbon permits, a renewable power contract and, at port sites, removal credits) turn this into a profit of {{lev_all_rng}} million a year. Per tonne of CO₂ removed, a port ERF still needs about {{per_t_gap}} after product sales ({{fill_per_t_gap}} if the carbon for concrete, asphalt and soil only fetches filler prices), against about $670 for direct air capture.

The decisive unknown is the carbon: its grade, buyers and price. Phase 1 therefore proves the carbon black before any plant is built; Phase 2 is a pilot splitting one tonne of methane a day at an existing biogas plant. All figures are early engineering projections, computed in open code, and require pilot data and a full life-cycle assessment.

</div>

## 1. Introduction: From Carbon Source to Carbon Sink

Plants take CO₂ from the air. When the plants, or the manure and food waste made from them, rot or are burned, that carbon goes back. Biogas plants capture part of it as methane, but in nearly every case the methane is then burned, for heat, power or as biomethane in the gas grid, and its carbon returns to the air within days. This blueprint starts from a different idea: biogenic methane is too valuable to burn. Split it, keep the carbon solid, use the hydrogen where fossil hydrogen is used today, and return the nutrients to the land.

The nutrient side builds on years of work by Ghent University and the Biorefine Cluster Europe, who showed that digestate is a source of bio-based fertiliser, recovered nitrogen and clean water. The carbon side builds on methane pyrolysis, a reaction known for a century that several companies now run with electricity: thermal plasma (HiiROC in the UK, Monolith in the United States, Graforce in Germany), microwave plasma (Levidian in the UK, Aurora Hydrogen in Canada), an iron-ore catalyst (Hazer in Australia), electrically heated reactors (BASF with ExxonMobil) and molten metal or salt (Molten Industries, Graphitic Energy). None of them works with us. This blueprint uses thermal plasma as its reference because carbon black has the largest existing market, but it does not depend on one supplier.

Nothing here is a new invention. What the blueprint adds is the combination, digestion, gas cleaning, methane splitting, nutrient recovery and CO₂ handling in one ERF, and an honest account of what it does for the climate and what it costs. That account keeps three boxes apart: carbon removed from the air for a century or more, fossil emissions avoided, and the ERF's own emissions. Only the first can ever earn a removal credit.

Flanders is the first region worked out. It has a large manure nitrogen surplus, a dense gas and hydrogen network, a port with CO₂ storage plans and industrial hydrogen users, and an estimated 8.44 million tonnes of organic waste a year, a figure checked from below in Section 8. Section 2 describes the ERF, Sections 3–6 the processes, Section 7 the capital costs, Section 8 the carbon ledger and the comparison with injecting biomethane, Section 10 the economics, and Section 12 the phased rollout. Every number in this paper is produced by code that anyone can read and run.

## 2. The Elementals Recycling Facility (ERF) Architecture

The ERF is a new class of centralized industrial infrastructure, operating as a large-scale Public-Private Partnership. Designed to operate dynamically alongside a renewable microgrid, the ERF is supported by a behind-the-meter Battery Energy Storage System (BESS) to maintain continuous operations on clean energy.

To maintain regulatory compliance under VLAREMA—and critically, to avoid legally reclassifying clean agricultural feedstocks as toxic municipal waste—incoming waste streams are processed in structurally isolated, hydraulically independent containment zones using a modular four-digester configuration:

- **The Clean Line ({{clean_feed}} tonnes per year):** This track utilizes several large, modular digesters to process safe, non-toxic organics—including agricultural manure, crop residues, source-separated household organics, and homogeneous agro-industrial byproducts (e.g., spoiled harvest batches, vegetable processing rejects). The multi-digester setup provides critical operational redundancy; if one unit is taken offline for maintenance, the others maintain continuous biomethane production for the plasma torches.
- **The Toxic Line (10,000 tonnes per year):** This track utilizes one smaller, physically isolated digester dedicated exclusively to concentrated municipal sewage sludge. To overcome the poor Carbon-to-Nitrogen ratio of pure sludge and prevent ammonia toxicity, the sludge is co-fed with low-grade structural greens (e.g., roadside grass clippings). The 10,000-tonne annual capacity reflects this combined biological ratio. If this digester requires maintenance, sludge tanker fleets are dynamically rerouted to the nearest active ERF in the regional network.

<div class="flow">
<p class="flow-title">ERF Process &amp; Mass Flow Diagram</p>
<p class="flow-top">Raw Organic Waste → Anaerobic Digestion</p>
<table class="flowtab">
<tr><td>Biogas (CH₄ &amp; CO₂)</td><td>Wet Digestate</td></tr>
<tr><td>↓</td><td>↓</td></tr>
<tr><td>Biogas Upgrading Train</td><td>Mechanical Separation</td></tr>
<tr><td>↓</td><td>↓</td></tr>
<tr><td>Plasma Electrolysis</td><td>Solid &amp; Liquid Fractions</td></tr>
<tr><td>↓</td><td>↓</td></tr>
<tr><td>Hydrogen Offtake: Pipeline, Ammonia or Urea (with biogenic CO₂)</td><td>Composting &amp; Filtration</td></tr>
<tr><td>↓</td><td>↓</td></tr>
<tr><td><b>Hydrogen or Green Urea, Carbon Black &amp; Biogenic CO₂</b></td><td><b>Soil Improver, K-Struvite &amp; Clean Water</b></td></tr>
</table>
</div>

Raw Organic Waste Input flows into Anaerobic Digestion, which splits into two streams. The first is raw Biogas, which must pass through the Biogas Upgrading Train. This separates a concentrated stream of biogenic CO₂ from pure Biomethane. The biomethane flows to Plasma Electrolysis, producing Carbon Black and hydrogen. The hydrogen is sold into a pipeline or converted into ammonia or green urea, depending on the site (Section 6); the CO₂ goes to urea synthesis, permanent storage or other uses. The second stream is Wet Digestate, which flows to Mechanical Separation and then to composting and membrane filtration, producing a soil improver, liquid fertilizer, K-Struvite, and Clean Water.

### Mechanical Separation and the Nutrient Split

Following a 30 to 40 day retention time, the digestate from The Clean Line undergo mechanical separation via screw press or centrifuge. This yields two distinct fractions engineered for specific nutrient recovery pathways:

- **The Solid Fraction (approx. 15 to 20% by mass):** About {{solids_t}} tonnes a year at roughly 28% dry matter, rich in organic matter and structural phosphorus. Because Flanders has a phosphorus surplus, it is hygienised and composted into a soil improver for export to regions short of organic matter. Phosphorus recovery and hydrothermal carbonisation are options; pyrolysis to biochar (about {{bc_t}} tonnes a year) is an optional add-on, no longer part of the base design (December 2026; see Section 3 and Section 10).
- **The Liquid Fraction (approx. 80 to 85% by mass):** High in soluble ammonium and potassium, this is routed to the Ultrafiltration (UF) and Reverse Osmosis (RO) lines for concentration into potent liquid fertilizer.

Both The Clean Line and The Toxic Line capture and pool their biomethane into a centralized chemical upgrading process, but their solid and liquid digestates remain permanently separated.

## 3. Plasma Methane Splitting and the Heat Balance

### Pre-Conditioning: The Biogas Upgrading Train

Raw biogas emerging from the anaerobic digesters is saturated with moisture and laced with trace contaminants—like hydrogen sulfide (H₂S) and siloxanes. If fed directly into the plasma array, these impurities would corrode internal components, destabilize the plasma arc, and scale the machinery with glass-like silica.

To bridge the gap between biological digestion and thermochemical upgrading, the ERF utilizes a dedicated Biogas Upgrading Train. The gas is first chilled to condense and remove moisture, then passed through a biological trickling filter for desulfurization. Crucially, to strip out volatile organic compounds (VOCs) and siloxanes, the gas is pushed through a deep-bed adsorption filter utilizing the ERF's own internally generated carbon black. If the pilot shows that plasma carbon black performs well enough here, this could reduce the cost of buying activated carbon; if not, activated carbon is used.

Finally, the clean gas passes through a membrane separation unit, stripping out the CO₂ (which is diverted to the urea synthesis loop) and yielding 98-99% pure biomethane—perfectly primed for the plasma torches.

The step that turns a biogas plant into a carbon sink is methane pyrolysis. The reference design uses modular plasma torches; HiiROC calls its version Thermal Plasma Electrolysis, and other suppliers use microwave plasma, catalysts or electrically heated reactors (Section 1). The ERF needs a splitting unit, not a particular brand.

Two facts from the developers matter most for the ERF. First, biogas from sewage sludge has already been split: Hazer's demonstration plant near Perth runs on it, sized for 100 tonnes of hydrogen a year [35], and Levidian tested its microwave unit on United Utilities' sludge biogas in 2022 [36]. Both are at demonstration scale. Second, Monolith, the only plant making carbon black from methane at commercial scale, switched its feed from natural gas to carbon black oil in 2025 and dropped its planned ammonia plant [37]. Making carbon black of the grade buyers want from methane alone is the hard part, which is why Phase 1 tests the carbon's grade before anything is built. The website keeps a dated table of all developers and where they stand.

Running on electricity, the torches split the methane into hydrogen gas and solid carbon black:

<p class="equation">CH₄ → C(s) + 2H₂</p>

Crucially, no carbon dioxide is produced in this split. The extracted hydrogen flows forward into an adjacent synthesis loop, while the nanostructured carbon black functions as the primary operational currency for the ERF's internal filtration requirements, soil remediation, and advanced material exports.

By mass, this reaction splits methane into approximately 75% carbon and 25% hydrogen: about {{carbon}} tonnes of carbon a year and {{h2}} tonnes of green hydrogen from the ERF's {{ch4}} tonnes of methane. Carbon black is not pure carbon; we assume 97% carbon (IPCC default), so the carbon makes about {{cb_made}} tonnes of carbon black. About 5% is used in the ERF's own filters, leaving about {{carbon_sold}} tonnes to sell. The carbon ledger always counts tonnes of carbon (converted to CO₂ at 44/12); prices always apply to tonnes of carbon black.

### How Much Gas Is in a Tonne of Waste?

The first edition assumed about 100 m³ of biogas per tonne of feed. Real feedstocks differ by a factor of ten: liquid pig slurry gives roughly 11–36 m³ per tonne, cattle slurry 16–25, household food and garden waste about 120, and food waste about 220. The model now derives the yield from the feed mix ({{manure_pct}} manure, 45% crop residues and organics, 5% sludge), which gives about {{biogas_per_t}} m³ per tonne (range {{biogas_per_t_lo}}–{{biogas_per_t_hi}}) and {{ch4}} tonnes of methane at the standard size. Europe's largest manure biogas plant, Korskro in Denmark, confirms the order of magnitude: it processes about 708,000 tonnes a year, three quarters of it slurry, into about 37 million m³ of biogas, roughly 52 m³ per tonne. The correction lowered methane per tonne by about 29%, and every figure in this edition uses the lower value.

The yield can be raised with known practice: collecting manure fresh, before it loses gas in barn pits (which also cuts methane emissions); delivering the fibre-rich solid fraction of separated slurry rather than its water; co-digesting energy-rich residues such as food waste, fats and glycerine, as Korskro does; mechanical, thermal or steam pretreatment of straw-rich manure and grass; longer retention with a covered after-digester; and stable temperature, trace elements and steady feeding. Together these can lift the yield towards the top of the range. The economics use the central value.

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

## 4. The Sludge Line: Fitting Around Ghent

Municipal sewage sludge holds phosphorus and potassium, but also heavy metals, PFAS, pharmaceuticals and microplastics. Flanders' answer to the sludge problem is being built now: from 2027 a mono-incinerator in the port of Ghent (Aquafin with BESIX and Indaver) will take about two thirds of Flemish sewage sludge and plans to recover phosphorus from its ash. The ERF therefore does not build its own incinerator. Its sludge line works around Ghent:

1. **Separate digestion.** Sludge is digested in its own, physically isolated digester, co-fed with roadside grass to balance its carbon-to-nitrogen ratio. Its biogas joins the clean line's gas for upgrading and splitting; its digestate never mixes with the clean line's.
2. **Liquid filtration.** The liquid fraction of the sludge digestate is filtered before membrane concentration. Whether plasma carbon black, as made or after CO₂ activation, can do this job, or whether commercial activated carbon is needed, is a Phase 1 test (below).
3. **Solids to mono-incineration.** The dewatered solids go to the Ghent mono-incinerator or a similar plant. EU rules require at least 850 °C for two seconds; the UK Environment Agency's 2025 review found more than 99.99% destruction of PFAS foams at about 1,100 °C with two to three seconds' residence time. Flue-gas cleaning is the incinerator's task; carbon black cannot be a hot filter, because it would burn.
4. **Option: own ash treatment.** Only where no mono-incinerator with phosphorus recovery is within reach, the ERF could treat ash itself: a mild acid dissolves phosphorus, potassium and metals, a filter removes the metals, and magnesium precipitates K-struvite.

Which sludge is left for an ERF once Ghent runs (the remaining third, or industrial sludges) and at what processing fee is still open.

### Can Plasma Carbon Black Be a Filter?

Activated carbon works because it is full of micropores; carbon black as it leaves the torches consists of small solid spheres with far less internal surface. It can adsorb some pollutants from liquids at ambient temperature, but less per kilogram, and it cannot serve as a filter in hot, oxygen-containing gas, where it burns. It can be activated on site: heating it to about 850–900 °C in CO₂ or steam gasifies part of the carbon (C + CO₂ → 2 CO), opening pores and raising the surface area; studies of carbon black treated in CO₂ at 850 °C report such an increase. The ERF has both ingredients, pure biogenic CO₂ and high-temperature heat, and the carbon monoxide can be burned for heat. The price is carbon: activation typically burns off a fifth to a half of the material, so it pays only where it replaces purchased activated carbon. Chemical activation with potassium hydroxide gives higher surface areas but needs chemicals and washing water. The ledger assumes 5% of all carbon is consumed inside the ERF (range 0–15%). Phase 1 must compare plasma carbon black, as made and after CO₂ activation, with commercial activated carbon on real Flemish sludge liquids. If it falls short, the ERF buys activated carbon and sells all of its carbon black; the business case does not depend on the internal filter.

### Spent Filter Carbon

Filter carbon loaded with metals and organic pollutants can be regenerated a limited number of times: an acid wash strips the metals for recycling, and thermal reactivation destroys trapped organics. How many cycles plasma carbon survives must be measured in Phase 1. Exhausted filter carbon goes to licensed high-temperature treatment, for example vitrification above 1,200 °C. A vitrified residue can only be sold as construction aggregate if independent leaching tests show that it meets the VLAREMA limits; until then it is treated as waste, and the economics do not count on its sale.

## 5. Closing the Loops: Strict Regulatory Alignment

Once the waste streams are stripped of toxins, the ERF concentrates the materials into a set of bio-based products. These products are rigorously engineered to exceed the strict European RENURE criteria, achieving a mineral-to-total nitrogen ratio of over 90%, legally permitting farmers to substitute synthetic inputs with these biobased options:

- **Green Urea:** The green hydrogen from the plasma torches is combined with atmospheric nitrogen to create ammonia. This is instantly reacted with the biogenic CO₂ from the digesters to synthesize granular green urea, displacing fossil-derived fertilizers. Urea is one of three offtake options for the hydrogen (Section 6) and is best suited to rural sites without a hydrogen pipeline.
- **Carbon Black:** Solid nanostructured carbon captured from plasma electrolysis, sold at commodity grade with a future upgrade pathway to battery-grade conductive carbon.
- **Soil Improver:** The hygienised, composted solid fraction of the clean-line digestate, exported to regions short of organic matter. Its carbon is not counted as removal, because most of it returns to the air within years. Optionally, crushed basalt rock dust can be supplied with it, or spread separately, for Enhanced Rock Weathering; the basalt also supplies magnesium and calcium and buffers soil acidity. Rock weathering is not part of the base design or the carbon ledger until field measurements show how much CO₂ is actually removed. (The first edition proposed charged biochar here; biochar is now an optional add-on, see Section 10.)
- **K-Struvite (option):** Only where the ERF treats sludge ash itself (Section 4): the clean acid solution is treated with magnesium to precipitate phosphorus and potassium as slow-release K-Struvite.
- **Concentrated Liquid Fertilizer:** Soluble ammonium nitrogen and potassium are recovered from the liquid digestate fractions via Ultrafiltration (UF) and Reverse Osmosis (RO).
- **Vitrified Aggregate (option):** Exhausted filter carbon treated above 1,200 °C; sold as construction aggregate only if independent leaching tests meet the VLAREMA limits (Section 4). The economics do not count on it.

### Manure Nitrogen: Out of the Surplus

A standard ERF takes about {{manure_t}} t of manure carrying roughly {{manure_n}} t of nitrogen ({{manure_n_rng}} t; VLM standard values), of which about {{nh4_n}} t is ammonium after digestion. It can leave as membrane concentrate (a RENURE candidate), as ammonium sulphate by side-stream stripping (57% recovery at €5.8 per tonne of digestate at full scale; Brienza et al., 2021), giving about {{strip_n}} t N or {{strip_as}} t of ammonium sulphate, or, as an unproven idea, as urea from manure ammonia (about {{strip_urea}}–{{nh4_urea}} t, small next to the {{urea}} t of air-nitrogen urea at a rural site). Flanders' Nitrogen Decree (January 2024) targets 40% less ammonia by the end of 2030 compared with 2015, and agriculture causes 96% of Flemish ammonia emissions. Rapid digestion in sealed tanks shortens open storage, but digestate can lose more ammonia when spread; the ERF only lowers ammonia if its nitrogen leaves as a product. Ammonia and nitrous oxide are not yet in the ledger. Struvite is made on the sludge line because the phosphorus there ends up dissolved from ash; in manure digestate most phosphorus stays in the pressed solids, so clean-line recovery means acid treatment of the solids, not struvite from the liquid.

### The Clean Water Loop

The Reverse Osmosis step yields pure permeate water. A portion is re-channeled internally to maintain digester hydration balances, while the remainder is stored in large regional buffer ponds covered by floating solar arrays to block evaporative loss. These ponds form a regional water buffer for nearby farms in dry summers. Flanders needs one: together with Brussels it ranks fourth lowest of all OECD regions in water available per inhabitant, below Spain and Portugal, and in recent dry summers farmers in West Flanders, East Flanders and Antwerp were barred from pumping from rivers and ditches. One standard ERF can release about {{water_m3}} m³ of clean water a year, enough to irrigate roughly {{water_ha}} hectares in a dry summer. A network of {{facilities}} ERFs would hold about {{fl_water}} million m³ a year spread over the farming regions, enough for {{fl_water_ha}} hectares: a real regional resource in a drought, though not enough to secure water for all of Flemish agriculture.

Furthermore, the floating solar panels benefit from the cooling effect of the water beneath them, operating at a higher electrical efficiency. Meanwhile, any residual suspended solids slowly precipitate to the bottom of the pond, where they are periodically recovered as an additional nutrient fraction.

## 6. The Biogenic Carbon Reality and Adaptive Deployment

The architecture of the ERF is designed to keep as much biogenic carbon as possible out of the atmosphere. The methane carbon is turned into solid carbon black via plasma electrolysis, which stays stored where it goes into durable uses. Biogenic CO₂ is stored permanently only where it reaches geological storage. CO₂ bound in green urea is not stored: it is released within weeks of field application, so urea's climate gain is the fossil urea it replaces (Section 8).

The pure CO₂ stream isolated via the membrane separation unit in the biogas upgrading train is highly concentrated and easily captured. With a realistic biogas composition of 55 percent methane and 45 percent CO₂, the stoichiometry of the ERF remains highly efficient. The plasma torches produce two molecules of hydrogen for every molecule of methane split. Synthesizing solid urea requires three molecules of hydrogen per molecule of CO₂.

Operating strictly on the hydrogen generated internally by the plasma torches, the ERF can successfully convert approximately 81.5 percent of the biogenic biogas CO₂ directly into premium green urea. The remaining unreacted CO₂—representing roughly 8.3 percent of the total biogas volume—is highly concentrated and easily diverted to the permanent BioCCS pathway or local commercial displacement networks, ensuring zero feedstock waste and near-total atomic efficiency.

Rather than forcing a rigid deployment model, the ERF customizes its carbon and thermal utilization based on local geography through six distinct operational pathways:

1. **Urea Maximization:** Converting the full CO₂ stream into urea requires additional hydrogen production via a high-efficiency electrolyzer. This is only viable if electricity costs are low and electrolyzer efficiency is high.
2. **Commercial Displacement:** In urban industrial zones, the pure CO₂ is liquefied and sold to the beverage industry, displacing fossil fuel byproducts.
3. **Agricultural Symbiosis:** In rural hubs, the ERF pumps pure CO₂ and low-grade thermal energy directly into commercial greenhouses, accelerating plant growth and eliminating the need for natural gas heaters.
4. **Permanent Geological Storage:** ERFs zoned within deep water port authorities simply tap into emerging offshore pipelines, permanently burying the carbon to generate carbon removal credits.
5. **Single-Cell Protein Production:** CO₂ is fed into precision fermentation units to produce protein-rich animal feed, displacing imported soy.
6. **Azolla:** the buffer ponds can grow Azolla, a fast-growing aquatic fern that produces 25 to 30 percent protein per dry mass, fixes its own nitrogen, and can be harvested for animal feed or fed into the digesters. Azolla floats and takes its CO₂ from the air, so pumping CO₂ into the ponds does little; this is a protein and feedstock option, not a CO₂ outlet.

### Hydrogen Offtake Pathways

The ERF does not need to convert its hydrogen into fertilizer. Each standard ERF produces about {{h2}} tonnes of hydrogen a year ({{h2_day}} tonnes a day), and the hydrogen can leave the ERF at three levels of processing. Each additional step adds equipment, capital and value.

| Pathway | Extra equipment | Extra capital | Sales per year | Net per year | Value per kg H₂ |
|---|---|---|---|---|---|
| Hydrogen to pipeline | Compressor, connection | {{rt_pipe_capex}} | {{rt_pipe_rev}} | {{rt_pipe_net}} | {{rt_pipe_kg}} |
| Ammonia ({{nh3}} t) | PSA nitrogen unit, Haber-Bosch loop | {{rt_nh3_capex}} | {{rt_nh3_rev}} | {{rt_nh3_net}} | {{rt_nh3_kg}} |
| Urea ({{urea}} t) | PSA, Haber-Bosch, urea reactor and granulator | {{rt_urea_capex}} | {{rt_urea_rev}} | {{rt_urea_net}} | {{rt_urea_kg}} |

<p class="note">Prices: hydrogen €3–5/kg, ammonia €550–750/t, urea €550–700/t (European urea traded at €605–745/t in early November 2026). Net equals sales minus extra electricity at €100/MWh, capital recovery at 10% a year and 3% maintenance; plasma electricity, shared by all pathways, is excluded. Extra capital uses the Section 7 estimates.</p>

Three conclusions follow. First, selling hydrogen directly earns roughly as much as converting it to urea, while saving {{urea_capex_save}} of capital, roughly a quarter of the ERF budget. Second, ammonia on its own is the weakest pathway: it requires most of the urea equipment, yields €3–4 per kilogram of hydrogen, and is a toxic liquid to store and ship, so it suits only sites with an ammonia buyer next door or as fuel for the ERF's own barges. Third, urea earns the most per kilogram of hydrogen because it also sells the biogenic CO₂, but it carries the largest capital need and adds newly fixed nitrogen to a region with a nitrogen surplus; its output should replace imported fertilizer.

The ERF is therefore designed modularly: every site shares the same core of digesters, gas cleaning and plasma splitting, and the hydrogen pathway is chosen per location. Port and industrial sites in Antwerp, Ghent, Rotterdam and the Belgian–Dutch border region feed existing hydrogen pipelines and send their CO₂ to permanent storage. Rural sites produce urea for surrounding farms or supply compressed hydrogen to nearby industry. Sites in industrial parks sell hydrogen over the fence to factories replacing natural gas. These pipelines largely exist already: Belgium has about 613 km of hydrogen pipelines around the ports of Antwerp and Ghent, built mainly by Air Liquide since the 1960s and connected to its cross-border network from northern France to Rotterdam. The Netherlands opened the first 32 km of its new national hydrogen network in Rotterdam in May 2026, and Fluxys is developing an open-access network in Belgium. Access terms for third-party producers on private networks must be negotiated per site.

When urea is not produced, the entire biogenic CO₂ stream is available for the operational pathways listed above, notably permanent geological storage.

### The Azolla-Solar Synergy

The buffer ponds already serve as water storage and are covered with floating solar panels. These panels provide the ideal 30 to 50 percent shade that Azolla needs for optimal growth. The water beneath the panels keeps them cool, increasing their electrical efficiency by up to 10 percent. The Azolla thrives in this shaded environment, doubling its biomass every 2 to 5 days. Harvested Azolla is fed directly into the anaerobic digesters, where its carbon is converted into biogas and ultimately into solid carbon black. Azolla is thus extra feedstock grown on the site: its carbon follows the same paths as all other feedstock carbon (part of it into carbon black, part into CO₂ that is stored, used or vented) and is booked in the same ledger, without any separate storage claim.

### Compared with Direct Air Capture

Direct air capture (DAC) filters CO₂ from ambient air, where it is about 0.04% of the gas, and needs a lot of energy to do so; suppliers report needing about $670 per tonne to break even [18]. An ERF starts from carbon that plants have already concentrated. Per tonne of CO₂ removed, a port ERF still needs about {{per_t_gap}} after selling its products. The comparison is not like for like: DAC is limited by energy and money, an ERF by the amount of waste, and only the carbon that is stored for a century or more counts as removal in either case.

Not all carbon is stored. Biogenic carbon leaves the ERF as vitrification exhaust, as the slowly decomposing soil improver, as CO₂ that is vented or used in greenhouses, as urea applied to fields, and as carbon black that is eventually burned in tyres. This carbon is short-cycle and adds no fossil CO₂, but it is not removal. In addition the ERF causes real emissions from electricity, methane losses and transport. Section 8 books each of these flows.

## 7. Fully Loaded Capital Economics

To transition from conceptual mass balances to physical infrastructure, the capital expenditure (CAPEX) must reflect a fully loaded, {{feed}}-tonne greenfield facility. This includes the extensive civil engineering baseline, the biological digestion engines, and the modular, skid-mounted chemical synthesis architectures. These capital requirement metrics represent engineered projections based on currently available market information and technology baselines, subject to change upon final site-specific vendor scoping.

Unlike legacy petrochemical mega-plants, the chemical upgrading loops are decentralized mini-plants explicitly designed to operate dynamically alongside a renewable microgrid. By incorporating the Battery Energy Storage System (BESS) directly into the ERF's civil works budget, the ERF maintains a continuous, steady-state baseload that maximizes chemical yield and prolongs the lifespan of the synthesis machinery.

### Estimated Facility Capital Expenditure

| Infrastructure & Machinery Module | Operational Capacity / Scope | Estimated CAPEX |
|---|---|---|
| *Core, every site* | | |
| Industrial Anaerobic Digesters | {{feed}} tonnes per year wet waste | {{cx_dig}} |
| Civil Works, Buffer Ponds & BESS | Site prep, ATEX piping, battery | {{cx_civil}} |
| Mechanical Separation & Membrane Array | Decanters, UF, and RO water purification | {{cx_sep}} |
| Biogas Conditioning & Upgrading Array | {{upgrading_nm3h}} Nm³/h purification & membrane upgrading | {{cx_upg}} |
| Plasma Methane Splitting Array (reference: HiiROC) | {{ch4}} tonnes per year of methane | {{cx_plasma}} |
| Grid Connection and Substation | ~{{mw}} MW high-voltage connection | {{cx_grid}} |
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

Every capital line is a Class 5 estimate on the AACE scale: suitable for screening, with an expected range from about half to about double the final cost. The starting points are the first edition's module prices for a 200,000-tonne ERF (the author's estimates, not vendor quotes), scaled per module to {{feed}} tonnes (analysis/economics.py). One public cross-check exists for the digestion side: Denmark's Korskro plant (Nature Energy, 2019, roughly 500,000–700,000 t a year) cost about DKK 230 million (≈ €31 million) for its first phase (Landbrugsavisen), while the World Biogas Association estimates DKK 165 million for the plant and DKK 145 million for its extension. The model's digesters and gas upgrading come to {{cx_dig_upg}} for {{feed}} t, in the same range or somewhat higher; Korskro has no membranes, buffer ponds or sludge line. No public price exists for a commercial plasma unit on biomethane, so the plasma line ({{cx_plasma}}) is the weakest number in the model and the first vendor quote to obtain.

## 8. The Carbon Ledger

The ledger follows every tonne of carbon through the ERF and books it in one of three boxes that are never mixed. **Removal** is carbon that plants took from the air and that is now stored for at least a century: solid carbon in durable uses and biogenic CO₂ sent to geological storage (and biochar in soil, where the optional pyrolysis add-on is used). **Avoided emissions** are fossil emissions that no longer happen because a product replaces a fossil one (grey hydrogen, oil-based carbon black, fossil urea) or because manure no longer emits methane in open storage. **Emissions** are what the ERF itself causes: electricity, methane losses and transport. The net climate benefit is removal plus avoided minus emitted; only the removal box can ever back removal credits. Figures use GWP100 values from IPCC AR5 (methane = 28), as in EU and Belgian inventory reporting. All values are modelled, and must be measured and independently audited during the Phase 2 micro-pilot.

### Single Facility Mass Balance ({{feed}} tonnes wet waste per year)

| Metric | Value |
|---|---|
| Wet Organic Waste Input | {{feed}} tonnes per year |
| Biogas Yield (55% CH₄, 45% CO₂) | ~{{biogas_m3}} million Nm³ per year ({{biogas_per_t}} m³ per tonne) |
| Methane (CH₄) Mass | {{ch4}} tonnes per year |
| Biogenic CO₂ in the biogas | ~{{co2}} tonnes per year |
| Hydrogen (H₂) from Plasma | ~{{h2}} tonnes per year |
| Carbon Black Generated | ~{{carbon}} tonnes per year |
| Solid Digestate (soil improver) | ~{{solids_t}} tonnes per year wet, ~28% dry matter |
| Green Urea (urea sites only) | ~{{urea}} tonnes per year |
| K-Struvite Produced | ~250 tonnes per year (from the 10,000 t sludge line) |
| Vitrified Slag | ~1,500 tonnes per year |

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
| Trucking | {{feed}} t over {{haul_km}} km average haul | {{em_truck}} | {{em_truck_rng}} |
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

### Split Rather Than Burn: the Climate Side

A conventional biogas plant that burns {{ch4}} tonnes of methane for heat replaces natural gas and avoids about {{burn}} tonnes of CO₂ a year. Splitting the same methane removes or avoids about {{split_grid}} tonnes after plasma and compression electricity on the Belgian grid, and about {{split_ren}} tonnes on renewable power: roughly {{split_pct}} more climate benefit from the same gas.

### Inject or Split? The Fossil Gas That Fills the Gap

The hardest objection to splitting is that biomethane could instead be injected into the gas grid, where it replaces fossil gas. If it is split, the grid burns fossil gas in its place, with the methane that leaks on the way from the well. Comparing the two worlds directly, per tonne of methane, the fossil gas is counted once: as an emission of the split case. In the central case (fossil gas fills the whole gap, 1% upstream leak, GWP100, Belgian grid), splitting does better than injecting by about {{ivs_central}} tonnes of CO₂e per tonne of methane. The result holds for leaks up to 2.2% (also on GWP20), for grid power up to 300 g/kWh, and in the low case ({{ivs_low}}). It grows to about {{ivs_nofossil}} tonnes once no fossil gas is left in the grid, as in Denmark, where biomethane already supplies around two fifths of grid gas.

One assumption flips it: whether the hydrogen replaces fossil hydrogen. If the same hydrogen would otherwise come from clean electrolysis or cheap natural hydrogen, injecting does better ({{ivs_noadd}} tonnes) while fossil gas remains in the grid; once fossil gas has gone, splitting still wins by about {{ivs_nofossil_noadd}} tonnes on the carbon alone. Digesters, nutrient recovery, clean water and CO₂ capture from the biogas are the same in both cases and cancel out: they are the no-regret part of the ERF. Calculation, sources and sensitivities: analysis/inject_vs_split.py.

### What to Do After the Split

Because the climate case rests on the hydrogen replacing fossil hydrogen, what happens to the hydrogen matters as much as the split itself. In order of preference:

1. **Green urea (rural sites, and anywhere without hydrogen infrastructure).** Fossil urea is made from grey hydrogen, so green urea replaces fossil hydrogen by definition. It binds most of the biogas CO₂ for the weeks until field use, and it is a dry solid that can be stored and trucked. Per tonne of methane it gives the largest climate gain of any use tested, about {{ivs_urea}} tonnes of CO₂e better than injecting. Fertiliser sits near the top of the Hydrogen Ladder, and in fertiliser-importing regions local urea from local waste adds supply security. The weak point is cost: small ammonia and urea units have no public price yet and are the second most uncertain capital line (Section 7).
2. **Hydrogen by pipeline to industry (port and industrial clusters).** About {{ivs_central}} tonnes better than injecting, where the buyer would otherwise use grey hydrogen (refining, ammonia, and in future steel).
3. **On-site use, as a fallback.** Where nobody buys the hydrogen: burn the hydrogen and keep the carbon. Hydrogen can dry digestate for an optional biochar unit, heat the digesters (about {{ivs_heat}} tonnes better than injecting), or run the plasma torches through a fuel cell. A fuel cell returns about 16.7 kWh per kilogram of hydrogen and the torches need about 12, so roughly 70% of the hydrogen can power the ERF itself. This is not perpetual motion: the energy comes from the methane, and the ERF gives up the energy of the carbon, which is kept solid. A self-powered plant is about {{ivs_self}} tonnes better than injecting while fossil gas remains, and about {{ivs_self_nofossil}} tonnes once it has gone.

### The Regional Blueprint: Flanders Integration

| Metric | Value |
|---|---|
| Total Organic Waste in Flanders | ~8.44 million tonnes per year (order of magnitude; no published source; checked from below: manure alone ~{{fl_manure_wet}} million tonnes from 122.5 million kg N in 2023, VLM) |
| ERFs required (at the {{feed}}-tonne standard size) | ~{{facilities}} (more, smaller ERFs where feedstock is sparse) |
| Assumed site mix | 30% port, 40% rural, 30% industrial park |
| Permanent removal | ~{{fl_rem}} million tonnes CO₂ per year ({{fl_rem_rng}}) |
| Avoided emissions | ~{{fl_avo}} million tonnes CO₂e per year ({{fl_avo_rng}}) |
| ERF emissions | ~{{fl_emi}} million tonnes CO₂e per year ({{fl_emi_rng}}) |
| **Net climate benefit** | **~{{fl_net}} million tonnes CO₂e per year ({{fl_net_rng}})** |
| Share of Flemish Region emissions (66.4 Mt, 2024) | {{fl_share_round}} ({{fl_share}}; {{fl_share_rng}}) |

<p class="note">Version 1.3 lowered the regional figure from about 3% to about 2% because the biogas yield was corrected from about 100 to {{biogas_per_t}} m³ per tonne (Section 3); ERF size does not change the regional total. The first edition stated about 90,000 tonnes CO₂e per ERF and 3.78 million tonnes for Flanders (5.8%). That figure was not derived line by line, counted urea as carbon storage, used a biochar tonnage four times too high (biochar has since left the base design), and did not subtract the ERF's own emissions; it is withdrawn and replaced by the ledger above. Not yet counted: enhanced rock weathering (field-measured rates are far below the theoretical maximum), mineral fertiliser replaced by recovered nutrients, and nitrous oxide from storage and fields. These will be added with the nitrogen analysis and the formal Life-Cycle Assessment (Research Priorities, Item 4).</p>

<p class="note">The first edition's global table (up to 28.8 Gt CO₂e a year) has been removed: it was not consistent with the ledger, and its methane line exceeded all human methane emissions. A global estimate will be rebuilt region by region, from data, in the international phase.</p>

## 9. Industrial Waste and the Feed Trade-Off

Industrial organic waste streams currently used as animal feed present a complex trade-off. Diverting these streams to the ERF would require replacement feed production. The net climate benefit depends entirely on what replaces them. If replaced with imported soy—specifically from regions like Brazil, which supplies roughly half of EU soybean meal imports and is linked to Amazon deforestation—emissions would likely increase. Soy production has a significant carbon footprint, primarily from land-use change, transport, and the associated deforestation in South America.

However, emerging technologies offer alternatives. Precision fermentation and single-cell proteins provide the potential to produce locally grown, low-impact animal feed with dramatically lower land-use and carbon footprints. Precision fermentation can produce protein with up to 1,700 times less land than US-grown soy and over 50% lower emissions than Brazilian soybean meal. Single-cell protein technologies convert CO₂ directly into feed-grade protein powder, offering a route to turn the ERF's biogenic CO₂ into a valuable agricultural input without requiring hydrogen transport.

Azolla, a fast-growing aquatic fern, fixes its own nitrogen, produces 25 to 30 percent protein per dry mass, and grows on water surfaces, requiring no arable land and minimal water consumption. For this reason, the ERF model prioritizes waste streams that are not currently valorised as feed: agricultural manure, sewage sludge, source-separated organics, green waste, and crop residues. Future iterations may incorporate industrial streams as replacement feed technologies mature and scale. The ideal scenario is not a choice between feed and carbon removal; it is a system where both happen in parallel, reinforcing each other.

## 10. Commercial Viability and the Nutrient Exchange Model

The economic engine of the ERF is anchored in a diversified revenue model operating as a Public-Private Partnership. Unlike traditional petrochemical fertilizer plants that rely solely on commodity sales, the ERF generates foundational income while restructuring the regional agricultural supply chain.

Municipalities and wastewater utilities currently face intense regulatory costs to dispose of toxic sludge cake. The ERF charges a municipal processing fee to handle these liabilities. The agricultural side operates on a nutrient exchange. The first edition assumed the ERF takes manure at zero cost, sparing farmers their current processing fees, with farmers receiving a discount on the outgoing bio-based fertilizers. The feedstock price is now a setting in the model (see Feedstock Price below), because whether the ERF can take manure for free, needs a gate fee, or could one day pay for it is one of the main economic questions.

The product revenue comes from hydrogen or green urea, carbon black, sludge fees and smaller nutrient and aggregate streams. Their prices, above all carbon black and hydrogen, decide whether an ERF is profitable; the operating cost model below shows that at central prices and with all support switched off an ERF falls a little short of an 8% return, and How to Make It Pay shows the levers that close the gap.

### Why Split Rather Than Burn: The Value of a Tonne of Methane

Conventional biogas plants burn their gas for heat, generate electricity in a combined heat and power unit, or upgrade it to biomethane for the gas grid. In every case the carbon returns to the atmosphere. Splitting the same methane yields 0.25 tonnes of hydrogen and 0.75 tonnes of solid carbon per tonne, keeping 2.75 tonnes of CO₂ out of the air.

| Value per tonne of methane | Gas €40/MWh | Gas €80/MWh (Dec 2026) | Gas €80, low-grade carbon |
|---|---|---|---|
| Burn for heat (replaces natural gas) | {{val_heat_a}} | {{val_heat_b}} | {{val_heat_c}} |
| Combined heat and power | {{val_chp_a}} | {{val_chp_b}} | {{val_chp_c}} |
| Biomethane to the grid, with certificate | {{val_bm_a}} | {{val_bm_b}} | {{val_bm_c}} |
| **Split: hydrogen + carbon black, after electricity** | **{{val_split_a}}** | **{{val_split_b}}** | **{{val_split_c}}** |
| Split, with removal credits at €100/t CO₂ on durable carbon | {{val_cred_a}} | {{val_cred_b}} | {{val_cred_c}} |

<p class="note">Hydrogen valued at €3/kg (gas €40) and €5/kg (gas €80); carbon black at €950/t, or €400/t in the low-grade case; plasma electricity 12 kWh/kg H₂ at €90–100/MWh; biomethane certificate €15/MWh; methane 15.4 MWh/t (HHV) for gas sales and 13.9 MWh/t (LHV) for CHP at 40% electrical and 45% thermal efficiency, heat sold at €20/MWh. Per standard ERF ({{ch4}} t methane) at gas €80, splitting earns about {{fac_split}} against {{fac_biomethane}} for biomethane and {{fac_heat}} for heat.</p>

Splitting earns the most in both price scenarios, by {{val_vs_bm_a}} over biomethane when gas is cheap and by about {{val_vs_bm_b}} when gas is expensive, and it roughly doubles the value of burning biogas for heat at normal gas prices. The decisive variable is the price of the carbon: if plasma carbon black sells only as a low-grade filler at about €400 per tonne, splitting merely matches burning for heat and falls behind biomethane. Proving carbon black quality and finding buyers is therefore a first-order commercial priority alongside the adsorption tests of Phase 1. Removal credits for solid carbon placed in durable uses (about half of sales, net of the 5% used in the ERF's own filters) would add about €131 per tonne of methane at €100 per tonne of CO₂; no methodology exists for them yet, and they are excluded from the revenue projection. A further caution: manure-derived biomethane sold with its certificates into transport-fuel markets averaged about €103/MWh in 2025 against a TTF gas price of €37.7/MWh (ACER, Danish, Dutch and German markets), equal to about €1,590 per tonne of methane. Where biomethane can reach those markets, selling it earns more than splitting it at central prices; splitting is then justified by keeping the carbon solid, not by revenue alone.

### Carbon Black: Uses and Upgrading

Carbon black is a family of grades. Tyre and rubber grades (about €950 per tonne for N550) are the largest market today, but tyres are mostly burned at the end of their life, so that carbon counts only as avoided furnace black. Concrete and cement products, asphalt, soil and conductive concrete keep the carbon out of the air and count as removal. Plastics, pipes, cables and antistatic packaging replace furnace black too, but most are incinerated at the end of their life, so they count as avoided, like tyres and inks; activated carbon and metallurgy replace other materials and are not counted. Volume is the hard problem: splitting methane yields three kilograms of carbon per kilogram of hydrogen, so a full Flemish network would make about {{fl_carbon}} tonnes a year, and at global hydrogen scale the carbon would exceed all of today's carbon materials outside steel. Only construction materials can absorb that much, and they are also the uses that store the carbon. The plan is therefore to start with tyre and rubber grades, build concrete and asphalt outlets in parallel, use some activated carbon in the ERF itself (Section 4), and test higher grades as upside. The carbon can be upgraded into conductive additives for electric vehicle batteries. At battery-grade specifications, this material could command roughly €5,000 to €11,000 per tonne depending on purity—a meaningful future upside, though realizing it requires dedicated purification equipment and a supplier qualification process (typically 12 to 24 months) that this blueprint defers to a later operating phase once the base ERF is running and commodity-grade sales are established.

### Estimated Annual Revenue Projection ({{feed}}-Tonne Facility)

| Revenue Stream (rural urea site, central prices) | Annual Volume | Estimated Value |
|---|---|---|
| Toxic Line Municipal Processing Fees | 10,000 tonnes at €100 | €{{rural_rev_sludge}}M |
| Green Urea Sales | {{urea}} tonnes at €620 | €{{rural_rev_urea}}M |
| Carbon Black Sales | {{carbon_sold}} tonnes at €950 | €{{rural_rev_cb}}M |
| K-Struvite, Liquid Fertilizer & Aggregate | Variable | €{{rural_rev_minor}}M |
| **Total Estimated Annual Revenue** | | **€{{rural_R}}M** |

<p class="note">Urea at €620/t (European urea traded at €605–745/t in early November 2026); carbon black at €950/t (N550 averaged about €0.93/kg FOB in Europe in Q1 2026), net of the 5% consumed as filtration media inside the ERF. Sites that feed a hydrogen pipeline sell about {{h2}} t of hydrogen (€{{port_rev_h2}}M at €4/kg) instead of urea, for total revenue of about €{{port_R}}M (port) or €{{park_R}}M (industrial park, including CO₂ sold to greenhouses). The first edition listed €18.2M, with urea at €500/t, biochar at €1.0M and 6,000 t of carbon black sold. Battery-grade conductive carbon black is a separate market with different specifications. Carbon credits and subsidies are not included.</p>

### Operating Costs and Profitability

The first edition gave no operating costs. The model (analysis/economics.py) now adds them for the three site types, at central December 2026 prices but with hydrogen at €4/kg rather than the current €5/kg, since a 20-year ERF should not rely on the current gas price spike. Capital is charged at 8% over 20 years.

| € million per year, central case | Port: pipeline + CO₂ storage | Rural: urea | Industrial park |
|---|---|---|---|
| Revenue | {{port_R}} | {{rural_R}} | {{park_R}} |
| Electricity (€100/MWh all-in) | {{port_cost_el}} | {{rural_cost_el}} | {{park_cost_el}} |
| Staff ({{staff}} FTE, 24/7 shifts) | {{port_cost_staff}} | {{rural_cost_staff}} | {{park_cost_staff}} |
| Maintenance 3%, insurance and overheads 1% of capital | {{port_cost_maint}} | {{rural_cost_maint}} | {{park_cost_maint}} |
| Membranes, chemicals, plasma consumables, laboratory | {{port_cost_cons}} | {{rural_cost_cons}} | {{park_cost_cons}} |
| CO₂ transport and storage (€125/t) | {{port_cost_ccs}} | – | – |
| Solid digestate export, sludge-solids incineration | {{port_cost_out}} | {{rural_cost_out}} | {{park_cost_out}} |
| **Cash margin (EBITDA)** | **{{port_ebitda}}** | **{{rural_ebitda}}** | **{{park_ebitda}}** |
| Capital charge (8%, 20 years) | {{port_capch}} | {{rural_capch}} | {{park_capch}} |
| **Profit after capital charge** | **{{port_profit}}** | **{{rural_profit}}** | **{{park_profit}}** |
| Simple pay-back | {{port_payback}} years | {{rural_payback}} years | {{park_payback}} years |
| Low case / high case profit | {{port_low}} / {{port_high}} | {{rural_low}} / {{rural_high}} | {{park_low}} / {{park_high}} |

<p class="note">Low case: hydrogen €3/kg, carbon black €400/t, urea €550/t, electricity €130/MWh, top of the capital range, more staff, maintenance 4%, low biogas yield. High case: €5.5/kg, €1,200/t, €700/t, €75/MWh (renewable PPA), bottom of the capital range, fewer staff, 2.5%, high biogas yield. CO₂ transport and storage in the North Sea is estimated at €100–150/t (Table.Media, February 2026). Before tax and without subsidies. The farmers' trucking to the ERF is not an ERF cost; it is shown in the size analysis below.</p>

At central prices and with every form of support switched off, no site type quite earns its 8% return: rural and industrial-park sites fall short by about €1–2 million a year, and port sites by about €{{port_loss}} million, because storing CO₂ costs about €{{port_cost_ccs}} million a year without earning anything unless removal credits are sold. The range is wide: in the low case (cheap carbon black and hydrogen, expensive electricity) every site type loses {{low_loss_rng}} million a year; in the high case (dear products, cheap electricity) each earns {{high_gain_rng}} million. The swing factors are the hydrogen and carbon black prices, then the biogas yield and electricity. A gate fee from farmers changes the picture: at €15 per tonne of clean-line feed, below the €19–23 per tonne that separating pig slurry costs today (Wageningen research), profit rises by about €{{gate15}} million a year and pay-back for rural and park sites falls to about 7 years.

### How to Make It Pay

The central case already includes an 8% return on capital, and it switches every form of support off: free manure, no credits, no subsidies, hydrogen below today's price. Four ordinary levers turn it into a profit (€ million per year on top of the 8% return):

| Lever | Port | Rural | Industrial park |
|---|---|---|---|
| Central case, no support | {{port_profit}} | {{rural_profit}} | {{park_profit}} |
| Gate fee €15/t on clean feed | {{port_lev_gate}} | {{rural_lev_gate}} | {{park_lev_gate}} |
| Hydrogen €4.70/kg (buyer shares its saved EU carbon permits, ~9 kg CO₂/kg) | {{port_lev_h2}} | – | {{park_lev_h2}} |
| Power €80/MWh via a wind or solar contract | {{port_lev_power}} | {{rural_lev_power}} | {{park_lev_power}} |
| BioCCS removal credits €200/t | {{port_lev_ccs}} | – | – |
| **All four levers** | **{{port_lev_all}} (pay-back {{port_lev_pb}} yr)** | **{{rural_lev_all}} ({{rural_lev_pb}} yr)** | **{{park_lev_all}} ({{park_lev_pb}} yr)** |
| … plus solid-carbon credits at €135/t, once a methodology exists | {{port_lev_sc}} | {{rural_lev_sc}} | {{park_lev_sc}} |

A green urea premium is a further lever for rural sites: urea made without fossil gas may fetch more than fossil urea. A premium of {{up_breakeven}} per tonne brings a rural site to break-even without other support; €50/t changes profit by {{up_50_gain}} million euros a year and €100/t by {{up_100_gain}} million (with the four levers and a €100 premium: {{up_100_lev}} million). It is a model setting, zero in the central case.

The single largest sensitivity is the carbon black price: each €100 per tonne is worth about €{{cb_price_lever}} million a year. A further, unproven upside is battery-grade conductive carbon at roughly €5,000–11,000 per tonne: every 500 tonnes sold that way instead of at commodity grade would add about €2–5 million a year before purification costs, although the battery market absorbs far smaller volumes than tyres and qualification takes 12–24 months. Subsidies (EU Innovation Fund, Flemish support, the Belgian biomethane premium) would come on top.

Seen per tonne of CO₂ removed, a port ERF sells about {{per_t_rev}} of products for every tonne it removes, and the products cover about {{per_t_share}} of all costs, capital included. The remaining gap before credits and gate fees is about {{per_t_gap}} per tonne removed, or about {{per_t_gap_net}} if the ERF's own emissions are first subtracted from the removal. Both figures assume all sold carbon fetches the carbon black price. If the half that goes into concrete, asphalt and soil only fetches filler prices (about {{fill_price}} a tonne), the gap rises to about {{fill_per_t_gap}} per tonne removed ({{fill_per_t_gap_net}} per net tonne), and the port site loses about {{fill_port_profit}} million euros a year instead of {{port_profit}} million. Direct air capture suppliers report needing about $670 per tonne just to break even (CDR.fyi and OPIS durable CDR pricing survey, 2025), because they sell nothing else. About {{cb_dur}} of the {{port_rem}} tonnes removed is carbon in concrete and asphalt, which cannot yet earn credits.

### Why Port Sites Lose Money Without Credits

A port site sells almost exactly what an industrial-park site sells: hydrogen into a pipeline (€{{port_rev_h2}}M a year) and carbon black (€{{port_rev_cb}}M). The difference is the CO₂: the park site sells it to greenhouses, while the port site pays about €{{port_ccs_cost}} million a year to condition it and ship it to North Sea storage, with no income until removal credits are sold. The port site is thus the best for the climate (its stored CO₂ is permanent removal) and, without credits, the weakest commercially. Removal credits at €200 a tonne bring about €{{port_cred}} million a year, more than the storage bill.

### Four What-Ifs

- **Injecting gas when it is dear.** One tonne of methane sold as biomethane with an ordinary guarantee of origin (about €15/MWh) earns 15.4 MWh times the gas price plus that premium; split, it earns about {{flex_split_4}} with hydrogen at €4/kg and {{flex_split_5}} at €5/kg (central carbon black and power prices). Injection therefore pays more above about {{flex_ttf_4}}/MWh (hydrogen €4) or {{flex_ttf_5}}/MWh (hydrogen €5); in early December 2026 gas was near €79. Since grey hydrogen follows the gas price, the two move together; a gas-grid connection gives each site the option to switch. If government asks a site to stop urea production and deliver gas in a crisis, that service should be contracted and paid in advance; EU gas-security rules (Regulation (EU) 2017/1938) already foresee compensation when gas is redirected.
- **Crops with the manure.** Replacing one tenth of the feed by grass or catch crops raises methane by about {{cc_gas_pct}} and removal to about {{cc_rem}} t a year. Dedicated energy crops on farmland are not proposed (land, food competition, fertiliser); catch crops, grass from nature management and roadsides, and crop residues are.
- **More rural sites.** Moving the network mix from 30/40/30 to 20/60/20 (port/rural/park) narrows the network's yearly shortfall before levers from about €{{mix_base_profit_abs}} million to €{{mix_rural_profit_abs}} million with almost the same net climate result ({{mix_base_net}} → {{mix_rural_net}} Mt), but less permanent removal ({{mix_base_rem}} → {{mix_rural_rem}} Mt) and more urea (about {{mix_rural_urea}} t a year), which only helps if it replaces imported fertiliser.
- **Fossil gas in the torches when it is cheap.** At {{fg_gas}}/MWh gas the torches could make hydrogen from natural gas at about {{fg_h2_kg}} a kilo before capital (gas {{fg_gas_cost}}, electricity {{fg_power_cost}}, minus carbon black {{fg_cb_rev}} per tonne of methane), with no CO₂ from the split. It is not removal: the carbon is fossil and is booked separately from the biogenic ledger, and upstream methane leaks and gas lock-in count against it. At most a top-up when gas is cheap and the torches would otherwise idle.

### Power Supply

A standard ERF draws about {{port_gwh}} GWh a year, roughly {{mw}} MW continuously: plasma torches {{plasma_gwh}} GWh, hydrogen compression {{compress_gwh}} GWh (pipeline sites; urea synthesis instead at urea sites), CO₂ conditioning {{co2cond_gwh}} GWh (port sites), other plant loads about {{other_gwh}} GWh (biogas upgrading, membrane filtration, pumps, mixers, separation and buildings) and a heat pump of about {{heatpump_gwh}} GWh. Covering this with on-site solar would need roughly 65 MW of panels, about 60 hectares, so the realistic supply is a high-voltage grid connection (in the capital list) with a power purchase agreement for new wind or solar capacity, rooftop and floating solar for part of the daytime load, and flexibility: a few hours of gas storage lets the torches follow power prices, which swung by €111/MWh within the average day in Belgium in 2025 (Electricity Maps). Contracted renewable power counts in the carbon ledger only if it is additional.

### The Carbon Credit Layer

Carbon credits are kept out of the base case and added as a separate layer. Only the removal box of the ledger (Section 8) can earn removal credits; each tonne is sold once; avoided emissions are not sold as credits, because the fossil hydrogen, carbon black and ammonia plants they replace are in the EU Emissions Trading System or CBAM, and farm methane is in Belgium's national inventory, so those tonnes already count elsewhere.

| Stream | Tonnes per year | Creditable? | Price used (low / central / high, €/t CO₂) |
|---|---|---|---|
| Biogenic CO₂ to geological storage (port sites) | ~{{ccs_credit_base}} net of conditioning electricity | Yes: EU CRCF BioCCS methodology (Delegated Regulation (EU) 2026/285); CO₂ sent to utilisation earns no permanent removal units | 100 / 200 / 350 |
| Solid carbon in durable uses | ~{{cb_dur}} | No approved methodology yet | 0 / 0 / 135 |
| Biochar (optional add-on only) | ~{{bc_removal}} | Yes: CRCF and voluntary standards | ~135 |
| Hydrogen, carbon black, urea replacing fossil products | ~45,000–56,000 | No (already counted in EU ETS / CBAM) | – |
| Manure methane avoided | ~{{av_ch4}} | No (national inventory; would double count) | – |

<p class="note">Indicative BioCCS credit prices €210–390/t (Senken, 2026); biochar about €135/t (Puro.earth index, August 2026). Offtake contracts for engineered removals fell from 24 million credits in January–August 2025 to 6 million in the same months of 2026, mainly because BioCCS demand fell (Argus Media, September 2026). EU allowance price about €81/t (OPIS, November 2026). Verification, registry fees and buffer contributions are deducted at €0.1M plus 10% of credit revenue.</p>

At €200 per tonne, BioCCS credits add about €{{port_cred}} million a year net to a port ERF. That covers the cost of storage, cuts its pay-back from {{port_payback}} to {{port_cred_pb}} years and, with a €15 gate fee, gives a profit of {{port_gate_cred_profit}} million euros a year after the capital charge. Rural and industrial-park sites earn no credits in the central case. If a methodology for solid carbon in durable uses appears at biochar-like prices, every site would gain about €{{solid_c_credit}} million a year. Because the removal market is thin and dominated by a few buyers, credits are treated as upside, not as the basis of the business case.

### Feedstock Price

The feedstock price is a setting: negative values are gate fees paid by farmers, positive values are payments to farmers. The maximum price the ERF can pay per tonne of clean-line feed while still earning 8% on its capital is:

| € per tonne of feed | Low | Central | High |
|---|---|---|---|
| Port: pipeline + CO₂ storage | {{port_maxf_low}} | {{port_maxf_central}} | {{port_maxf_high}} |
| Port, with removal credits | {{port_maxfc_low}} | {{port_maxfc_central}} | {{port_maxfc_high}} |
| Rural: urea | {{rural_maxf_low}} | {{rural_maxf_central}} | {{rural_maxf_high}} |
| Industrial park | {{park_maxf_low}} | {{park_maxf_central}} | {{park_maxf_high}} |

At central prices an ERF needs a small gate fee rather than taking manure for free: a few euros per tonne at rural and park sites, more at port sites without credits. Farmers in Flanders already pay more than that to process surplus manure. Paying farmers for their waste, as collectors now pay for sorted plastic, becomes possible only with high carbon black and hydrogen prices ({{maxf_high_rng}} per tonne in the high case), or with removal credits for solid carbon.

### Facility Size

The machines have to be paid for, so size matters. Larger ERFs are cheaper per tonne, but manure is mostly water and every extra tonne has to be trucked from further away. The model scales each module with its own exponent (Section 7), staff with the square root of size, and trucking at €2.5 per tonne plus €0.15 per tonne-km over a haul radius that grows with the square root of capacity, assuming 250 t of collectable feedstock per km² a year and 20% of the tonnage trucked back out.

| Feed per year | Methane | Capital | Profit, no support | Profit, four levers | Trucking per t | Truckloads per working day |
|---|---|---|---|---|---|---|
| 100,000 t | {{sz_100k_ch4}} t | €{{sz_100k_capex}}M | {{sz_100k_base}} | {{sz_100k_lev}} | €{{sz_100k_trk}} | {{sz_100k_trucks}} |
| 200,000 t | {{sz_200k_ch4}} t | €{{sz_200k_capex}}M | {{sz_200k_base}} | {{sz_200k_lev}} | €{{sz_200k_trk}} | {{sz_200k_trucks}} |
| **400,000 t (standard)** | **{{sz_400k_ch4}} t** | **€{{sz_400k_capex}}M** | **{{sz_400k_base}}** | **{{sz_400k_lev}}** | **€{{sz_400k_trk}}** | **{{sz_400k_trucks}}** |
| 600,000 t | {{sz_600k_ch4}} t | €{{sz_600k_capex}}M | {{sz_600k_base}} | {{sz_600k_lev}} | €{{sz_600k_trk}} | {{sz_600k_trucks}} |
| 800,000 t | {{sz_800k_ch4}} t | €{{sz_800k_capex}}M | {{sz_800k_base}} | {{sz_800k_lev}} | €{{sz_800k_trk}} | {{sz_800k_trucks}} |

<p class="note">Port site, central prices, € million per year after an 8% return on capital. Four levers as in How to Make It Pay. Trucking is paid by farmers today and is shown here because it limits size, not as an ERF cost.</p>

Small ERFs do not pay: below about 200,000 tonnes the fixed costs eat the margin even with all four levers. In Flanders feedstock is dense enough that trucking stays cheap as plants grow, so profit with the levers keeps rising with size, but more slowly beyond about 400,000 tonnes, while truck traffic, collection area, permits and concentration risk keep growing. The standard ERF is therefore {{feed}} tonnes a year, with an average haul of about {{haul_km}} km and about {{trucks_day}} truckloads a working day. Europe's largest manure biogas plant, Korskro in Denmark, already handles about 700,000 tonnes a year from some 100 farmers within 25 km, so the size is proven for digestion. Larger plants make sense where feedstock is very dense, smaller ones where it is sparse or as spokes of a hub. A single ERF in Antwerp for all of Flanders would need about {{giant_trucks}} truckloads per working day, cost some €{{giant_meur}} million a year in transport and emit about {{giant_co2}} t of CO₂ from trucks.

### Hub-and-Spoke: Move Gas, Not Manure

An alternative layout was explored. Local digesters of around 60,000 t (new, or existing biogas plants retrofitted) upgrade their biogas and inject biomethane into the gas grid; a central plasma hub in the Port of Antwerp withdraws the same quantity against green-gas certificates and splits it next to the existing hydrogen pipelines and the planned CO₂ network. The Flemish regulator has issued guarantees of origin for green gas since 2020, and Belgium's first direct injection into the Fluxys high-pressure network took place in 2025. A hub splitting 100,000 t of methane a year would be fed by about {{hub_spokes}} spokes, produce about 25,000 t of hydrogen and 75,000 t of carbon, need about 48 MW of power and cost about €100 million.

At central prices splitting earns about {{hub_split}} per MWh of biomethane after electricity, against about {{hub_spoke}}/MWh to produce biomethane and move it through the grid (EU average production cost 2025: €61/MWh, ACER; Ifri puts the European average at €75–80/MWh) and about {{hub_cost}}/MWh for the hub's own capital and running costs: a thin chain margin of about {{hub_margin}}/MWh. The decisive risk is the certificate market. Manure biomethane with its certificates fetched about €103/MWh in transport-fuel markets in 2025; if spokes can sell there, the hub cannot match that price unless hydrogen or carbon prices are high. Further trade-offs: the biogenic CO₂ is separated at the spokes in small quantities and is vented unless liquefied and delivered to Antwerp, so the stored-CO₂ removal is lost; under mass balance the carbon at the hub physically derives from grid gas, which supports avoided-emission claims but is unlikely to support removal credits for the solid carbon; distribution grids saturate in summer and may need reverse-flow compression into the transmission grid (ENTSOG); and many small upgraders mean many sources of methane slip. The gains are no long-distance manure haulage, local digestate handling under local nutrient rules, faster deployment through existing plants, and scale where it matters: one plasma plant, one power connection, one carbon-black logistics site and direct access to hydrogen pipelines. Hub-and-spoke is presented as an explored option; the stand-alone ERF remains the base design.

### Retrofitting Existing Biogas Plants

Flanders has dozens of agricultural and food-industry digesters that burn biogas in engines for green power. Their green-power certificates run for a fixed support period with extension options, and the Flemish government expects many biogas installations to reach the end of that period in the coming years; since September 2026 no certificates are awarded for hours with negative power prices. Adding gas upgrading and an injection cabin, in the order of €2–3.5 million for a 60,000-tonne plant, turns such a plant into a spoke, and in 2026 the Belgian gas sector federation offers an investment premium for biomethane installations, including those added to existing biogas plants. These plants are the natural first customers of the hub-and-spoke model and the obvious hosts for the Phase 2 slipstream pilot.

### The Optional Biochar Add-On

Pyrolysis of the solid digestate remains available as a bolt-on. At the standard size and in the central case it would yield about {{bc_t}} t of biochar (€{{bc_sales}}M at €300/t) and about {{bc_removal}} t of removal credits (about €{{bc_credits}}M at €135/t), avoid part of the soil-improver export, and cost a pyrolysis unit and belt dryer (about €{{bc_capex}}M), electricity for a heat pump to close a heat gap of about {{bc_gap}} GWh, maintenance and staff. Net of its capital charge it earns about {{bc_net}} million euros a year (range {{bc_net_rng}} million): a modest gain at the larger size, worth adding where removal credit prices are higher, where solar drying is available, or where the solids cannot be exported, but not part of the base design.

## 11. Logistical Geography: The Flemish Deployment Model

Scaling to the processing capacity required for Flanders' estimated 8.44 million tonnes of organic waste demands localized sizing and waterway integration. At the {{feed}}-tonne standard size that is about {{facilities}} ERFs, but the network will not consist of identical footprints. Larger ERFs will serve regions with dense feedstock, or the network can be organised as hub-and-spoke around a port hub fed by existing biogas plants (Section 10). Smaller ERFs will serve areas with sparse feedstock. Rural, agriculture-heavy regions will host Ag-skewed ERFs featuring maximum bio-track capacities with minimal toxic sludge infrastructure.

- **The Canal and Port Imperative:** Road transport is impractical for the export of bulk Green Urea and carbon black and for any import of crushed basalt rock dust. ERFs should therefore be zoned within existing port infrastructure or along the primary inland waterway backbone like the Albert Canal. Where the optional Enhanced Rock Weathering route is used, the ERF can establish long-term bulk procurement contracts with existing European basalt quarries (for example, the Eifel region in Germany), leveraging the extensive Rhine-Meuse-Scheldt canal network to guarantee low-emission, uninterrupted mineral delivery.
- **Ammonia-Powered Barges:** Because the ERFs inherently produce clean, green ammonia as the immediate precursor to urea, the logistics network can decarbonize its own transport. Inland barges running on the ERF's own green ammonia will reduce the Scope 3 emissions of regional waste and fertilizer transport.
- **Zero-Empty-Kilometer Agricultural Transport:** While bulk commodity export utilizes the canal network, regional agricultural logistics operate on a highly efficient backhaul system. Trucks delivering liquid manure or crop residues to the ERF do not return to the farming hubs empty. Instead, they are immediately washed and reloaded with concentrated liquid fertilizer, K-Struvite, or soil improver. This reduces empty return trips, but the saving is modest: the outgoing products are roughly a fifth of the incoming tonnage, so most trucks still return empty.

## 12. The Experimental Rollout: A Phased Integration Strategy

To derisk the capital investment and prove the chemistry at an industrial scale, the Elementals Recycling blueprint relies on a phased rollout utilizing existing Flemish biogas infrastructure and strategic manufacturer partnerships:

- **Phase 1: Prove the Carbon Black.** The carbon decides the business case: every €100 per tonne on the carbon black price changes an ERF's yearly result by about €{{cb_price_lever}} million (Section 10). Phase 1 therefore answers four questions about plasma carbon black made from methane before any ERF is built, using commercial samples from existing plasma installations. (1) *Grade*: particle size, surface area, structure and purity, measured by an independent tyre or compound laboratory against furnace grades such as N550. (2) *Buyers*: which users (tyres and rubber, concrete and asphalt, batteries) would take it, in what volumes. (3) *Price*: letters of intent at a stated price range. (4) *Filtering*: whether it captures heavy metals, PFAS and pharmaceuticals from a slipstream of real Flemish sludge, tested both as made and after CO₂ activation at 850–900 °C (Section 4), side by side with commercial activated carbon. The sludge filter test is one test within this phase. If the carbon cannot filter, the sludge line buys activated carbon and all the carbon is sold; the plan still works. If no buyer will pay a fair price, the business case is revised before capital is committed. If grade, buyers and price are confirmed, the project proceeds to Phase 2.
- **Phase 2: The Slipstream Micro-Pilot.** Once Phase 1 has confirmed the carbon black, a continuous, 1-tonne-per-day pilot plant should be bolted onto an existing Flemish biogas plant, ideally one whose green-power support is ending. Operating on a small biogas slipstream with containerized units—a biogas upgrading skid and a plasma torch, plus nitrogen and urea skids only where the site needs them—this phase will measure uptime, electricity use, carbon quality and methane losses before any larger investment. The total capital requirement is estimated at €4.5 million to €7.0 million (Class 5 engineering projection), a size that fits the EU Innovation Fund's call for small-scale projects by SMEs (capital €2.5–20 million; first round December 2026 to March 2027).
- **Phase 3: Retrofits First, Then the First Facility.** Existing biogas plants add upgrading and supply biomethane, the cheapest and fastest step (Section 10). With pilot data, binding vendor quotes and a life-cycle assessment, the first full ERF or a port hub follows; the Innovation Fund's net-zero technologies call for small and medium-scale projects (capital €2.5–100 million) is the natural grant route. Grants go to the operating companies and research partners, not to Elementals Recycling itself.

## 13. Conclusion

Organic waste does not have to be a carbon source. Digest it, split its methane, keep the carbon solid and use the hydrogen where fossil hydrogen is used today, and a large share of its carbon stays out of the air: about {{gas_c_kept}} of all the carbon in the biogas at a port site, about {{port_rem}} tonnes of CO₂ a year per ERF, plus the fossil emissions its products replace. For the climate, splitting beats burning and, wherever the hydrogen replaces fossil hydrogen, it beats injecting biomethane into the gas grid; the digesters, nutrient recovery and clean water are worth building either way.

The numbers also show what is not yet true. No site type pays for itself without support at today's prices; the carbon black from biomethane has not yet been qualified by buyers; the plasma units and the small ammonia and urea plants have no public prices; and certified removal credits for carbon in concrete, asphalt or soil do not exist yet. These are the questions Phase 1 and the pilot are designed to answer, in that order, before any full ERF is built.

Organic waste is not a problem. It is a resource waiting to be returned to its elemental form.

The component technologies exist. The integration is ready to be tested.

<p class="closing">Let's get to work!</p>

## References

1. IEA (2025), *Outlook for Biogas and Biomethane*: sustainable biogas potential. https://www.iea.org/reports/outlook-for-biogas-and-biomethane/key-findings
2. IEA (2024), *Global Hydrogen Review 2024*: emissions of unabated natural-gas hydrogen (10–12 kg CO₂e/kg). https://www.iea.org/reports/global-hydrogen-review-2024
3. IEA (2025), *Global Hydrogen Review 2025*: global hydrogen demand. https://www.iea.org/reports/global-hydrogen-review-2025/executive-summary
4. IPCC (2014), *Fifth Assessment Report*: GWP100 of methane (28) and nitrous oxide (265).
5. IPCC (2006), *Guidelines for National Greenhouse Gas Inventories*, Vol. 3: carbon black process emissions and carbon content; IPCC (2019) Refinement, Vol. 4, Ch. 11: direct N₂O emission factor (1%).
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

All calculations: https://github.com/Elementals-Recycling/elementalsrecycling.org (analysis/ledger.py, economics.py, inject_vs_split.py, numbers.py). Further sources for individual figures are listed on the pages of elementalsrecycling.org.

## Research Priorities

To systematically derisk the capital investment and transition the ERF architecture from conceptual blueprint to physical infrastructure, the following critical empirical evaluations must be executed:

1. **Prove the carbon black (Phase 1):** establish its grade, buyers and price, and test its adsorption of heavy metals, PFAS and pharmaceuticals from Flemish sludge as made and after CO₂ activation, against commercial activated carbon.
2. **Demonstrate continuous plasma operation:** operate plasma electrolysis at a steady-state utilizing a synthesized biogas slipstream representative of mixed agricultural and municipal organic waste to evaluate fouling and energy scaling.
3. **Optimize nutrient recovery efficiencies:** fine-tune the stoichiometry of the chemical separation lines to maximize high-purity Nitrogen (Green Urea) and Phosphorus/Potassium (K-Struvite) yields across the full process chain.
4. **Perform a Life-Cycle Assessment (LCA):** conduct a peer-reviewed LCA of the fully integrated system that validates each line of the Section 8 carbon ledger against measured pilot data, and adds the flows not yet counted (recovered nutrients replacing mineral fertilizer, nitrous oxide, rock weathering).
5. **Conduct a Techno-Economic Analysis (TEA):** execute a high-resolution TEA at the pilot scale to validate operational expenditures, municipal processing fee structures, and commercial offtake viability to secure Series A infrastructure financing.
6. **Evaluate regulatory pathways:** streamline the legal classification parameters for the resulting biobased fertilizers against European RENURE criteria and validate the vitrified aggregate against VLAREMA heavy metal leaching thresholds.
7. **Obtain vendor-specific FEED quotes:** secure preliminary front-end engineering design quotes from plasma, biogas upgrading, ammonia and urea synthesis vendors for the units in Section 7, to replace the scaled CAPEX estimates with binding figures.
8. **Choose the hydrogen pathway per site:** green urea, pipeline or on-site use, and check for each site that the hydrogen replaces fossil hydrogen (the one assumption that decides splitting against injecting biomethane).

These priorities form the empirical basis for Phase 1 (proving the carbon black) and the Phase 2 slipstream micro-pilot outlined in Section 12.
