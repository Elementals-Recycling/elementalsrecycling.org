<div class="cover" markdown="1">

# Elementals Recycling

<p class="subtitle">Returning Waste to Its Elemental Form</p>

<p class="subsub">A Blueprint for Permanent Carbon Storage and Nutrient Recovery from Municipal, Industrial, and Agricultural Waste</p>

<p class="byline">Author: Danny Eskens | First published: July 9, 2026 | Revised draft: December 2026</p>

<p class="notice">Prepared for review. All mass-balance, equipment-sizing, and economic figures in this document are engineering projections (Class 5) pending pilot-scale validation as described in Section 12.</p>

</div>

<div class="abstract" markdown="1">

## Abstract

Municipal, agricultural, and industrial organic waste streams represent a significant, underutilized source of carbon and essential macronutrients—nitrogen, phosphorus, and potassium—that are currently lost to disposal, incineration, or unregulated land application. This paper presents the Elementals Recycling Facility (ERF), a closed-loop industrial architecture that processes the most difficult waste streams—sewage sludge, source-separated household organics, agro-industrial residues, and agricultural manure and crop residues—into six marketable products: green urea, carbon black, biochar, K-Struvite, concentrated liquid fertilizer, and vitrified aggregate.

The ERF's novelty lies not in inventing new unit processes, but in integrating mature and emerging technologies—anaerobic digestion, thermal plasma electrolysis, carbon black adsorption filtration, and membrane-based nutrient recovery—into a single facility capable of processing municipal sewage sludge alongside clean agricultural feedstocks without cross-contamination.

Modeled at a nominal scale of 200,000 tonnes of wet waste per year, the facility is projected to generate approximately €18 million in annual revenue against an estimated capital expenditure of €61.0 million to €89.3 million (Class 5 engineering projection). This 200,000-tonne metric serves purely as a standardized baseline to illustrate facility economics; the modular ERF architecture can be dynamically scaled up or down based on specific regional metabolic loads to optimize capital efficiency.

A carbon ledger that keeps permanent removal, avoided emissions and the facility's own emissions apart gives, for a port facility, about 30,000 tonnes of CO₂ permanently removed and 35,000 tonnes of CO₂e avoided per year, against about 9,000 tonnes emitted: a net benefit of about 56,000 tonnes CO₂e (range 33,000 to 76,000). These figures require validation through a full life-cycle assessment, planned as part of the phased pilot program described in Section 12.

Scaled across Flanders' estimated 8.44 million tonnes of annual organic waste, a network of strategically scaled facilities could address a meaningful share of the region's organic waste management and fertilizer import dependence. This paper presents the facility's process architecture, mass and carbon balances, capital and revenue projections, and a two-phase experimental rollout strategy to validate the core chemistry at pilot scale ahead of commercial deployment.

</div>

## 1. Introduction: Evolving Beyond Waste

Human civilization is built upon a profound metabolic rift: we extract vast quantities of essential nutrients from rural soils, ship them to urban centers as food, and concentrate them as toxic liabilities in municipal sewage systems, while burning fossil fuels to synthesize replacement fertilizers. This linear, degenerative architecture is not an immutable physical law of food production; it is a fundamental system design flaw.

For years, pioneering research from institutions like Ghent University, and specifically the Biorefine Cluster Europe, has laid the groundwork for correcting this flaw. They have proven that digestate is not a waste end product, but a profound reservoir of biobased fertilizers, recovered nitrogen, and clean water. The Elementals Recycling blueprint builds directly upon this scientific paradigm. It takes the foundational concepts of nutrient recovery championed by regional bioeconomy leaders and scales them through a highly profitable, 200,000-tonne Public-Private Partnership model.

This blueprint does not claim to invent plasma electrolysis, anaerobic digestion, membrane nutrient recovery, or continuous biomass pyrolysis. Its novelty lies in the integration of these mature and emerging technologies into a single, unified, closed-loop regional architecture. Crucially, this blueprint introduces a novel thermochemical mechanism—continuous plasma electrolysis combined with carbon black adsorption—to overcome the final, most stubborn barrier to total circularity: the PFAS, microplastic, and heavy metal toxicity of municipal sludge.

Flanders alone generates over 8.44 million tonnes of organic waste every year. That is not a waste problem; it is an economic and elemental feedstock. This paper presents a centralized Elementals Recycling Facility (ERF) that transforms this waste into commercial and elemental assets.

## 2. The Elementals Recycling Facility (ERF) Architecture

The ERF is a new class of centralized industrial infrastructure, operating as a large-scale Public-Private Partnership. Designed to operate dynamically alongside a renewable microgrid, the facility is supported by a behind-the-meter Battery Energy Storage System (BESS) to maintain continuous operations on clean energy.

To maintain regulatory compliance under VLAREMA—and critically, to avoid legally reclassifying clean agricultural feedstocks as toxic municipal waste—incoming waste streams are processed in structurally isolated, hydraulically independent containment zones using a modular four-digester configuration:

- **The Clean Line (190,000 tonnes per year):** This track utilizes three large, modular digesters to process safe, non-toxic organics—including agricultural manure, crop residues, source-separated household organics, and homogeneous agro-industrial byproducts (e.g., spoiled harvest batches, vegetable processing rejects). The three-digester setup provides critical operational redundancy; if one unit is taken offline for maintenance, the remaining two maintain continuous biomethane production for the plasma torches.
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
<tr><td>Hydrogen Offtake: Pipeline, Ammonia or Urea (with biogenic CO₂)</td><td>Pyrolysis &amp; Filtration</td></tr>
<tr><td>↓</td><td>↓</td></tr>
<tr><td><b>Hydrogen or Green Urea, Carbon Black &amp; Biogenic CO₂</b></td><td><b>Biochar, K-Struvite &amp; Clean Water</b></td></tr>
</table>
</div>

Raw Organic Waste Input flows into Anaerobic Digestion, which splits into two streams. The first is raw Biogas, which must pass through the Biogas Upgrading Train. This separates a concentrated stream of biogenic CO₂ from pure Biomethane. The biomethane flows to Plasma Electrolysis, producing Carbon Black and hydrogen. The hydrogen is sold into a pipeline or converted into ammonia or green urea, depending on the site (Section 6); the CO₂ goes to urea synthesis, permanent storage or other uses. The second stream is Wet Digestate, which flows to Mechanical Separation and then to Pyrolysis and Filtration, producing Biochar, K-Struvite, and Clean Water.

### Mechanical Separation and the Nutrient Split

Following a 30 to 40 day retention time, the 190,000 tonnes of digestate from The Clean Line undergo mechanical separation via screw press or centrifuge. This yields two distinct fractions engineered for specific nutrient recovery pathways:

- **The Solid Fraction (approx. 15 to 20% by mass):** Rich in organic matter and structural phosphorus, this is dried and routed to the continuous pyrolysis unit (an estimated 40% yield on dry matter, about 3,360 tonnes of biochar a year) to become charged biochar.
- **The Liquid Fraction (approx. 80 to 85% by mass):** High in soluble ammonium and potassium, this is routed to the Ultrafiltration (UF) and Reverse Osmosis (RO) lines for concentration into potent liquid fertilizer.

Both The Clean Line and The Toxic Line capture and pool their biomethane into a centralized chemical upgrading process, but their solid and liquid digestates remain permanently separated.

## 3. Thermal Plasma Electrolysis and Thermal Symbiosis

### Pre-Conditioning: The Biogas Upgrading Train

Raw biogas emerging from the anaerobic digesters is saturated with moisture and laced with trace contaminants—like hydrogen sulfide (H₂S) and siloxanes. If fed directly into the plasma array, these impurities would corrode internal components, destabilize the plasma arc, and scale the machinery with glass-like silica.

To bridge the gap between biological digestion and thermochemical upgrading, the ERF utilizes a dedicated Biogas Upgrading Train. The gas is first chilled to condense and remove moisture, then passed through a biological trickling filter for desulfurization. Crucially, to strip out volatile organic compounds (VOCs) and siloxanes, the gas is pushed through a deep-bed adsorption filter utilizing the facility's own internally generated carbon black. This closed-loop synergy entirely eliminates the high operational expenditure of purchasing external activated carbon.

Finally, the clean gas passes through a membrane separation unit, stripping out the CO₂ (which is diverted to the urea synthesis loop) and yielding 98-99% pure biomethane—perfectly primed for the plasma torches.

The technological cornerstone that elevates this system from a standard biogas plant to a carbon-negative refinery is Thermal Plasma Electrolysis, developed and patented by the company HiiROC. Upgraded biomethane is routed into modular plasma torches, utilizing patented plasma technologies.

Operating at a continuous steady-state powered by the facility's renewable microgrid, these torches tear the methane apart at the molecular level into pure green hydrogen gas and solid, nanostructured carbon black:

<p class="equation">CH₄ → C(s) + 2H₂</p>

Crucially, no carbon dioxide is produced in this split. The extracted hydrogen flows forward into an adjacent synthesis loop, while the nanostructured carbon black functions as the primary operational currency for the facility's internal filtration requirements, soil remediation, and advanced material exports.

By mass, this reaction splits methane into approximately 75% solid carbon and 25% hydrogen, translating to approximately 6,000 tonnes per year of carbon black and 2,000 tonnes per year of green hydrogen from the facility's 8,000 tonnes per year of methane throughput.

### The Parasitic Energy Load and the Heat Balance

Splitting methane is endothermic: the reaction itself absorbs about 74.8 kJ per mole of methane, equivalent to roughly 5.2 kWh per kilogram of hydrogen. The plasma torches therefore draw a large, steady electrical load. At an assumed 12 kWh per kilogram of hydrogen (HiiROC states its process needs about one fifth of the electricity of water electrolysis), a facility producing 2,000 tonnes of hydrogen uses around 24 GWh of electricity a year for the split alone.

The part of that electricity that is not stored in the products leaves the torches as high-temperature heat, which is recovered by heat exchangers. A second heat source is the surplus gas from the pyrolysis unit, burned once the pyrolysis keeps itself hot. Together these must cover two demands: warming the digester feed to a steady mesophilic (37°C) or thermophilic (55°C) temperature, and drying the pressed solid digestate from roughly 28% to 90% dry matter before pyrolysis.

| Heat balance, GWh per year | Favourable | Central | Tough |
|---|---|---|---|
| Warming the digesters | 7.8 | 8.1 | 13.6 |
| Drying the solid digestate | 12.6 | 18.6 | 26.5 |
| **Heat needed** | **20.4** | **26.7** | **40.1** |
| Recoverable plasma heat (60% of losses) | 11.8 | 8.2 | 5.8 |
| Pyrolysis gas surplus | 9.0 | 7.6 | 6.3 |
| **Heat available** | **20.8** | **15.7** | **12.1** |
| **Gap** | **none** | **11.0** | **28.0** |

<p class="note">Favourable: 32% dry matter after pressing, 26,000 t wet solids, belt dryer at 0.75 MWh per tonne of water, 15 kWh/kg plasma. Central: 28% dry matter, 30,000 t, 0.90 MWh/t, 12 kWh/kg. Tough: thermophilic digestion, 25% dry matter, 35,000 t, 1.05 MWh/t, 10 kWh/kg. Digestate dry matter assumed at 13 GJ/t. Calculation: analysis/calc.py in the project repository.</p>

In the central case, recovered heat covers about 60% of the demand; the gap of around 11 GWh equals roughly 10% of the energy in the biogas. The earlier claim that waste heat completely eliminates external drying energy is therefore withdrawn. The gap can be narrowed by better mechanical dewatering, solar greenhouse drying in summer, heat pumps on low-grade heat from torch cooling and condensers, and staying mesophilic. As a last resort, burning about a tenth of the biogas closes it, at the cost of a tenth of the hydrogen and carbon output. When a site produces ammonia, the exothermic Haber-Bosch loop adds heat, but a urea section consumes most of that heat again as steam.

## 4. The Carbon Black Adsorption Engine

Municipal sewage sludge contains the exact phosphorus and potassium that resource recovery initiatives seek to valorize, but they are locked behind a barrier of toxicity. The ERF uses the carbon black generated by its own plasma torches to create a closed-loop Adsorption Engine, safely unlocking these municipal nutrients. Carbon black is deployed in three distinct, critical stages within The Toxic Line:

1. **Liquid Digestate Filtration:** The liquid fraction of the toxic digestate passes through an internal carbon black filter bed, which binds heavy metals, PFAS, microplastics, and pharmaceutical complexes. This yields a pristine liquid stream safe for multi-stage membrane concentration.
2. **Flue Gas Capture:** Building upon the high-temperature heavy metal volatilization principles demonstrated by the European DreiSATS project, heavily contaminated toxic solids are dried and incinerated off-site at a minimum of 1,000°C with a residence time exceeding 2 seconds to ensure complete PFAS mineralization. Instead of relying on expensive, degrading ceramic filters for gas purification, the exhaust is directed through a high-temperature carbon black filter, capturing volatilized heavy metal vapors, furans, and gaseous PFAS.
3. **Acid Wash Filtration:** The resulting incinerator ash is treated with a mild acid to dissolve the phosphorus, potassium, and heavy metals. This solution passes through a final carbon black filter that selectively binds the heavy metals, leaving a clean, nutrient-rich liquid solution ready for K-Struvite precipitation.

### Regeneration and Vitrification

The spent, toxic carbon black from these filtration steps is regenerated through a dual-stage industrial reactivation process. First, a concentrated acid wash dissolves and strips the inorganic heavy metal cations (zinc, copper, lead, trace gold) into a concentrated solution for industrial recycling. Second, a thermal reactivation stage decomposes any trapped organic pollutants. Because the nanostructured carbon is chemically resilient, it can withstand approximately 6 to 8 regeneration cycles before its micropores become irreversibly occluded or structurally degraded.

Once exhausted, this final solid residue is transported to an off-site slagging unit operating above 1,200°C, vitrifying the toxins into a completely inert, non-leachable crystalline matrix.

This vitrified aggregate complies with the strict heavy metal leaching thresholds of VLAREMA, allowing its legal classification and sale as a secondary green aggregate for the Flemish construction sector. However, public and regulatory perception of utilizing formerly contaminated municipal sludge for building materials demands a proactive communications strategy. The ERF will implement an open-book policy, publishing continuous independent third-party leach testing data and engaging local community boards to ensure complete transparency regarding the total inertness and safety of the vitrified aggregate.

## 5. Closing the Loops: Strict Regulatory Alignment

Once the waste streams are stripped of toxins, the ERF concentrates the materials into six high-value bio-commodities. These products are rigorously engineered to exceed the strict European RENURE criteria, achieving a mineral-to-total nitrogen ratio of over 90%, legally permitting farmers to substitute synthetic inputs with these biobased options:

- **Green Urea:** The green hydrogen from the plasma torches is combined with atmospheric nitrogen to create ammonia. This is instantly reacted with the biogenic CO₂ from the digesters to synthesize granular green urea, displacing fossil-derived fertilizers. Urea is one of three offtake options for the hydrogen (Section 6) and is best suited to rural sites without a hydrogen pipeline.
- **Carbon Black:** Solid nanostructured carbon captured from plasma electrolysis, sold at commodity grade with a future upgrade pathway to battery-grade conductive carbon.
- **Biochar:** Pyrolyzed agricultural solid digestate acting as a permanent carbon sink. Prior to field distribution, it is blended with crushed volcanic basalt rock dust and concentrated liquid fertilizer, 'charging' the biochar with living beneficial bacteria and soluble nutrients. Beyond enabling Enhanced Rock Weathering for permanent carbon drawdown, the basalt acts as a highly effective mineral fertilizer, continuously remineralizing the soil with essential magnesium and calcium while naturally buffering soil acidity.
- **K-Struvite:** The clean acid solution from the municipal ash wash is treated with magnesium to precipitate both phosphorus and potassium as high-value, slow-release K-Struvite (potassium magnesium phosphate).
- **Concentrated Liquid Fertilizer:** Soluble ammonium nitrogen and potassium are recovered from the liquid digestate fractions via Ultrafiltration (UF) and Reverse Osmosis (RO).
- **Vitrified Aggregate:** The inert, non-leachable crystalline matrix generated from exhausted carbon black in the slagging unit, legally classified and sold as a secondary green aggregate for the construction sector.

### The Clean Water Loop

The Reverse Osmosis step yields pure permeate water. A portion is re-channeled internally to maintain digester hydration balances, while the remainder is stored in large regional buffer ponds covered by floating solar arrays to block evaporative loss. These ponds serve as a crucial regional climate buffer, giving local agricultural sectors guaranteed irrigation access during severe summer droughts.

Furthermore, the floating solar panels benefit from the cooling effect of the water beneath them, operating at a higher electrical efficiency. Meanwhile, any residual suspended solids slowly precipitate to the bottom of the pond, where they are periodically recovered as an additional nutrient fraction.

## 6. The Biogenic Carbon Reality and Adaptive Deployment

The architecture of the ERF is designed to keep as much biogenic carbon as possible out of the atmosphere. The methane carbon is turned into solid carbon black via plasma electrolysis, which stays stored where it goes into durable uses. The solid agricultural carbon is fixed into stable biochar. Biogenic CO₂ is stored permanently only where it reaches geological storage. CO₂ bound in green urea is not stored: it is released within weeks of field application, so urea's climate gain is the fossil urea it replaces (Section 8).

The pure CO₂ stream isolated via the membrane separation unit in the biogas upgrading train is highly concentrated and easily captured. With a realistic biogas composition of 55 percent methane and 45 percent CO₂, the stoichiometry of the ERF remains highly efficient. The plasma torches produce two molecules of hydrogen for every molecule of methane split. Synthesizing solid urea requires three molecules of hydrogen per molecule of CO₂.

Operating strictly on the hydrogen generated internally by the plasma torches, the facility can successfully convert approximately 81.5 percent of the biogenic biogas CO₂ directly into premium green urea. The remaining unreacted CO₂—representing roughly 8.3 percent of the total biogas volume—is highly concentrated and easily diverted to the permanent BioCCS pathway or local commercial displacement networks, ensuring zero feedstock waste and near-total atomic efficiency.

Rather than forcing a rigid deployment model, the facility customizes its carbon and thermal utilization based on local geography through six distinct operational pathways:

1. **Urea Maximization:** Converting the full CO₂ stream into urea requires additional hydrogen production via a high-efficiency electrolyzer. This is only viable if electricity costs are low and electrolyzer efficiency is high.
2. **Commercial Displacement:** In urban industrial zones, the pure CO₂ is liquefied and sold to the beverage industry, displacing fossil fuel byproducts.
3. **Agricultural Symbiosis:** In rural hubs, the facility pumps pure CO₂ and low-grade thermal energy directly into commercial greenhouses, accelerating plant growth and eliminating the need for natural gas heaters.
4. **Permanent Geological Storage:** Facilities zoned within deep water port authorities simply tap into emerging offshore pipelines, permanently burying the carbon to generate carbon removal credits.
5. **Single-Cell Protein Production:** CO₂ is fed into precision fermentation units to produce protein-rich animal feed, displacing imported soy.
6. **Azolla Enhancement:** CO₂ is pumped into floating solar-shaded ponds to boost the growth of Azolla, a fast-growing aquatic fern that produces 25 to 30 percent protein per dry mass, fixes its own nitrogen, and can be harvested for animal feed or fed directly into the digesters.

### Hydrogen Offtake Pathways

The ERF does not need to convert its hydrogen into fertilizer. Each facility produces about 2,000 tonnes of hydrogen a year (5.5 tonnes a day), and the hydrogen can leave the plant at three levels of processing. Each additional step adds equipment, capital and value.

| Pathway | Extra equipment | Extra capital | Sales per year | Net per year | Value per kg H₂ |
|---|---|---|---|---|---|
| Hydrogen to pipeline | Compressor, connection | €0.5M to €1.5M | €6.0M to €10.0M | €5.3M to €9.3M | €3.00 to €5.00 |
| Ammonia (11,260 t) | PSA nitrogen unit, Haber-Bosch loop | €8.1M to €12.6M | €6.2M to €8.4M | €4.2M to €6.4M | €3.10 to €4.20 |
| Urea (19,860 t) | PSA, Haber-Bosch, urea reactor and granulator | €22.1M to €30.4M | €10.9M to €13.9M | €6.6M to €9.6M | €5.50 to €7.00 |

<p class="note">Prices: hydrogen €3–5/kg, ammonia €550–750/t, urea €550–700/t (European urea traded at €605–745/t in early November 2026). Net equals sales minus extra electricity at €100/MWh, capital recovery at 10% a year and 3% maintenance; plasma electricity, shared by all pathways, is excluded. Extra capital uses the Section 7 estimates.</p>

Three conclusions follow. First, selling hydrogen directly earns roughly as much as converting it to urea, while saving €20–30 million of capital, about a third of the facility budget. Second, ammonia on its own is the weakest pathway: it requires most of the urea equipment, yields €3–4 per kilogram of hydrogen, and is a toxic liquid to store and ship, so it suits only sites with an ammonia buyer next door or as fuel for the facility's own barges. Third, urea earns the most per kilogram of hydrogen because it also sells the biogenic CO₂, but it carries the largest capital need and adds newly fixed nitrogen to a region with a nitrogen surplus; its output should replace imported fertilizer.

The ERF is therefore designed modularly: every site shares the same core of digesters, gas cleaning and plasma splitting, and the hydrogen pathway is chosen per location. Port and industrial sites in Antwerp, Ghent, Rotterdam and the Belgian–Dutch border region feed existing hydrogen pipelines and send their CO₂ to permanent storage. Rural sites produce urea for surrounding farms or supply compressed hydrogen to nearby industry. Sites in industrial parks sell hydrogen over the fence to factories replacing natural gas. These pipelines largely exist already: Belgium has about 613 km of hydrogen pipelines around the ports of Antwerp and Ghent, built mainly by Air Liquide since the 1960s and connected to its cross-border network from northern France to Rotterdam. The Netherlands opened the first 32 km of its new national hydrogen network in Rotterdam in May 2026, and Fluxys is developing an open-access network in Belgium. Access terms for third-party producers on private networks must be negotiated per site.

When urea is not produced, the entire biogenic CO₂ stream is available for the operational pathways listed above, notably permanent geological storage.

### The Azolla-Solar Synergy

The buffer ponds already serve as water storage and are covered with floating solar panels. These panels provide the ideal 30 to 50 percent shade that Azolla needs for optimal growth. The water beneath the panels keeps them cool, increasing their electrical efficiency by up to 10 percent. The Azolla thrives in this shaded environment, doubling its biomass every 2 to 5 days. Harvested Azolla is fed directly into the anaerobic digesters, where its carbon is converted into biogas and ultimately into solid carbon black or biochar. This creates a closed loop: CO₂ from the ERF grows Azolla, Azolla feeds the digester, and the digester produces more biogas for the plasma torches. The carbon never returns to the atmosphere; it is permanently stored as solid carbon.

### The DAC Critique

This localized carbon capture bypasses the economic inefficiencies of Direct Air Capture technologies. DAC relies on constructing billion-euro industrial installations to mechanically force vast volumes of ambient air through chemical filters just to extract trace parts per million of CO₂. By intercepting the organic waste from agricultural crops—which naturally pull millions of tonnes of CO₂ from the atmosphere via photosynthesis—the ERF achieves atmospheric carbon removal comparable to a DAC facility at a fraction of the capital cost.

Not all carbon is stored. Biogenic carbon leaves the facility as pyrolysis and vitrification exhaust, as CO₂ that is vented or used in greenhouses, as urea applied to fields, and as carbon black that is eventually burned in tyres. This carbon is short-cycle and adds no fossil CO₂, but it is not removal. In addition the facility causes real emissions from electricity, methane losses and transport. Section 8 books each of these flows.

## 7. Fully Loaded Capital Economics

To transition from conceptual mass balances to physical infrastructure, the capital expenditure (CAPEX) must reflect a fully loaded, 200,000-tonne greenfield facility. This includes the extensive civil engineering baseline, the biological digestion engines, and the modular, skid-mounted chemical synthesis architectures. These capital requirement metrics represent engineered projections based on currently available market information and technology baselines, subject to change upon final site-specific vendor scoping.

Unlike legacy petrochemical mega-plants, the chemical upgrading loops are decentralized mini-plants explicitly designed to operate dynamically alongside a renewable microgrid. By incorporating the Battery Energy Storage System (BESS) directly into the facility's civil works budget, the ERF maintains a continuous, steady-state baseload that maximizes chemical yield and prolongs the lifespan of the synthesis machinery.

### Estimated Facility Capital Expenditure

| Infrastructure & Machinery Module | Operational Capacity / Scope | Estimated CAPEX |
|---|---|---|
| Industrial Anaerobic Digesters (x4) | 200,000 tonnes per year wet waste | €18.0M to €24.0M |
| Civil Works, Buffer Ponds & BESS | Site prep, ATEX piping, microgrid battery | €6.0M to €10.0M |
| Mechanical Separation & Membrane Array | Decanters, UF, and RO water purification | €4.5M to €7.0M |
| Biogas Conditioning & Upgrading Array | 2,300 Nm³/h purification & membrane upgrading | €2.5M to €4.5M |
| HiiROC Thermal Plasma Electrolysis Array | 8,000 tonnes per year plasma electrolysis | €6.0M to €9.0M |
| Continuous Biomass Pyrolysis Unit | 94 tonnes per day solid digestate | €1.9M to €4.4M |
| Pressure Swing Adsorption Unit | 28 tonnes per day nitrogen extraction | €0.9M to €1.6M |
| Modular Haber-Bosch Reactor | 34 tonnes per day ammonia synthesis | €7.2M to €11.0M |
| Urea Reactor and Granulator | 60 tonnes per day solid urea production | €14.0M to €17.8M |
| **Total Fully Loaded Capital Expenditure** | **Complete 200,000-tonne ERF node** | **€61.0M to €89.3M** |

<p class="note">*All CAPEX figures are Class 5 engineering projections based on scaled vendor estimates. Final costs require vendor-specific quotes. The Haber-Bosch and urea synthesis train in particular is operating below the scale where industry cost curves are well established, which increases the uncertainty on those two line items relative to the rest of the table.</p>

## 8. The Carbon Ledger

The ledger follows every tonne of carbon through the facility and books it in one of three boxes that are never mixed. **Removal** is carbon that plants took from the air and that is now stored for at least a century: biochar in soil, solid carbon in durable uses, and biogenic CO₂ sent to geological storage. **Avoided emissions** are fossil emissions that no longer happen because a product replaces a fossil one (grey hydrogen, oil-based carbon black, fossil urea) or because manure no longer emits methane in open storage. **Emissions** are what the facility itself causes: electricity, methane losses and transport. The net climate benefit is removal plus avoided minus emitted; only the removal box can ever back removal credits. Figures use GWP100 values from IPCC AR5 (methane = 28), as in EU and Belgian inventory reporting. All values are modelled, and must be measured and independently audited during the Phase 2 micro-pilot.

### Single Facility Mass Balance (200,000 tonnes wet waste per year)

| Metric | Value |
|---|---|
| Wet Organic Waste Input | 200,000 tonnes per year |
| Biogas Yield (55% CH₄, 45% CO₂) | ~20,000,000 Nm³ per year |
| Methane (CH₄) Mass | 8,000 tonnes per year |
| Biogenic CO₂ in the biogas | ~17,800 tonnes per year |
| Hydrogen (H₂) from Plasma | ~2,000 tonnes per year |
| Carbon Black Generated | ~6,000 tonnes per year |
| Biochar Output | ~3,360 tonnes per year (3,300 to 3,500) |
| Green Urea (urea sites only) | ~19,860 tonnes per year |
| K-Struvite Produced | ~250 tonnes per year |
| Vitrified Slag | ~1,500 tonnes per year |

<p class="note">The first edition listed 13,200 tonnes of biochar by applying the 40% pyrolysis yield to wet digestate; the yield applies to dry matter, which gives about 3,360 tonnes (analysis/calc.py). Urea is produced only at sites that choose the urea pathway (Section 6).</p>

### The Ledger for One Port Facility

A port facility sends its hydrogen into a pipeline and its biogenic CO₂ to geological storage. Central values, with a low and high case that move every uncertain factor in the same direction (tonnes CO₂e per year):

| Line | Basis | Central | Range |
|---|---|---|---|
| *Removal* | | | |
| Biochar in soil | 3,360 t × 38% C × 80% persisting after 100 years × 44/12 | 3,700 | 2,400 to 5,700 |
| Carbon black in durable uses | 6,000 t C, 5% lost in internal filters, half sold into concrete, asphalt, soil and durable plastics | 10,400 | 9,300 to 11,000 |
| Biogenic CO₂ to storage | 17,800 t CO₂, 90% stored after capture, conditioning and shipping | 16,000 | 15,100 to 16,900 |
| **Total removal** | | **30,200** | **26,600 to 33,600** |
| *Avoided* | | | |
| Hydrogen replacing grey hydrogen | 2,000 t at 11 kg CO₂e per kg (IEA: 10 to 12) | 22,100 | 20,100 to 24,100 |
| Carbon black replacing furnace black | Other half of sold carbon at 3.3 t CO₂ per t | 9,400 | 4,800 to 12,000 |
| Manure methane | 100,000 t manure, 1.4 kg CH₄ per t no longer emitted in storage | 3,900 | 1,100 to 7,600 |
| **Total avoided** | | **35,400** | **26,100 to 43,700** |
| *Emitted* | | | |
| Electricity | 43 GWh at 150 g CO₂e/kWh (0 to 300) | 6,400 | 0 to 13,800 |
| Methane losses | 1% of methane (0.5 to 2.5%) | 2,200 | 1,100 to 5,600 |
| Trucking | 200,000 t over 25 km | 400 | 300 to 700 |
| **Total emitted** | | **9,100** | **1,400 to 20,100** |
| **Net climate benefit** | | **56,500** | **32,800 to 75,900** |

<p class="note">Electricity: plasma torches 24 GWh (12 kWh/kg H₂), heat pump 3.7 GWh, hydrogen compression 6 GWh, CO₂ conditioning 2 GWh, other plant loads about 7 GWh (to be confirmed in the techno-economic analysis). Carbon black is booked either as removal (durable uses) or as avoided furnace black (tyres and rubber, which are usually burned at end of life), never both; the split changes the box but hardly the total of about 20,000 t. No approved removal methodology yet exists for plasma carbon black; biochar and stored biogenic CO₂ are covered by the EU Carbon Removal Certification Framework and voluntary standards. Pyrolysis and vitrification exhaust is biogenic carbon that is simply not stored, and is therefore not booked as removal. Calculation: analysis/ledger.py.</p>

### Site Types

The hydrogen and CO₂ pathways chosen per site (Section 6) change the ledger. Urea binds most of the CO₂, but releases it again within weeks of field application, so urea counts only as avoided fossil fertiliser and never as storage. CO₂ sold to greenhouses or the drinks industry is counted as zero.

| Site type | Removal | Avoided | Emitted | Net |
|---|---|---|---|---|
| Port: hydrogen pipeline + CO₂ storage | 30,200 | 35,400 | 9,100 | **56,500** |
| Rural: urea, remaining CO₂ vented | 14,200 | 43,300 | 9,300 | **48,200** |
| Industrial park: hydrogen sold, CO₂ to greenhouses | 14,200 | 35,400 | 8,800 | **40,800** |

### Split Rather Than Burn: the Climate Side

A conventional biogas plant that burns its 8,000 tonnes of methane for heat replaces natural gas and avoids about 24,100 tonnes of CO₂ a year. Splitting the same methane removes or avoids about 37,400 tonnes after plasma and compression electricity on the Belgian grid, and about 41,900 tonnes on renewable power: roughly 55 to 75% more climate benefit from the same gas.

### The Regional Blueprint: Flanders Integration

| Metric | Value |
|---|---|
| Total Organic Waste in Flanders | ~8.44 million tonnes per year (source to be confirmed) |
| ERFs Required (at 200k base scale) | ~42 (fewer with scaled-up nodes) |
| Assumed site mix | 30% port, 40% rural, 30% industrial park |
| Permanent removal | ~0.8 million tonnes CO₂ per year (0.7 to 0.9) |
| Avoided emissions | ~1.6 million tonnes CO₂e per year (1.2 to 2.1) |
| Facility emissions | ~0.4 million tonnes CO₂e per year (0.1 to 0.8) |
| **Net climate benefit** | **~2.0 million tonnes CO₂e per year (1.0 to 3.0)** |
| Share of Flemish Region emissions (66.4 Mt, 2024) | ~3% (1.5 to 4.4%) |

<p class="note">The first edition stated about 90,000 tonnes CO₂e per facility and 3.78 million tonnes for Flanders (5.8%). That figure was not derived line by line, counted urea as carbon storage, used a biochar tonnage four times too high, and did not subtract the facility's own emissions; it is withdrawn and replaced by the ledger above. Not yet counted: enhanced rock weathering (field-measured rates are far below the theoretical maximum), mineral fertiliser replaced by recovered nutrients, and nitrous oxide from storage and fields. These will be added with the nitrogen analysis and the formal Life-Cycle Assessment (Research Priorities, Item 4).</p>

### Global Consolidated Carbon Mitigation

<p class="note">Under revision: this first-edition table predates the ledger above and is not consistent with it (see Section 8 notes). It will be removed and rebuilt from regional data in the international phase.</p>

Calculated based on intercepting global agricultural waste loops and municipal streams.

| Component | Realistic Scaled Impact (CO₂e Gt/yr) | Theoretical Max Potential (CO₂e Gt/yr)* |
|---|---|---|
| Methane Capture | 2.5 to 3.5 | 14.3 |
| Green Urea Synthesis | 0.15 to 0.25 | 4.5 |
| Solid Carbon Storage | 0.8 to 1.2 | 3.5 |
| BioCCS (Excess CO₂) | 0.5 to 1.0 | 1.5 |
| **Total Core System** | **4.0 to 6.0** | **23.8** |
| ERW (Additional) | 2.5 to 5.0 (global geological limit) | 2.5 to 5.0 (global geological limit) |
| **Total with ERW** | **6.5 to 11.0** | **26.3 to 28.8** |

<p class="note">*The 23.8 Gt CO₂e figure represents a maximum theoretical potential assuming complete global collection of all organic waste, perfect processing efficiency, and full displacement of associated industries, without accounting for logistical energy losses. The realistic scaled impact is constrained by IPCC AR6 biogenic ceilings and practical logistical boundaries. ERW figures are based on UNDO's verified field data of 0.25 tonnes CO₂ per tonne of basalt.</p>

## 9. Industrial Waste and the Feed Trade-Off

Industrial organic waste streams currently used as animal feed present a complex trade-off. Diverting these streams to the ERF would require replacement feed production. The net climate benefit depends entirely on what replaces them. If replaced with imported soy—specifically from regions like Brazil, which supplies roughly half of EU soybean meal imports and is linked to Amazon deforestation—emissions would likely increase. Soy production has a significant carbon footprint, primarily from land-use change, transport, and the associated deforestation in South America.

However, emerging technologies offer alternatives. Precision fermentation and single-cell proteins provide the potential to produce locally grown, low-impact animal feed with dramatically lower land-use and carbon footprints. Precision fermentation can produce protein with up to 1,700 times less land than US-grown soy and over 50% lower emissions than Brazilian soybean meal. Single-cell protein technologies convert CO₂ directly into feed-grade protein powder, offering a route to turn the ERF's biogenic CO₂ into a valuable agricultural input without requiring hydrogen transport.

Azolla, a fast-growing aquatic fern, fixes its own nitrogen, produces 25 to 30 percent protein per dry mass, and grows on water surfaces, requiring no arable land and minimal water consumption. For this reason, the ERF model prioritizes waste streams that are not currently valorised as feed: agricultural manure, sewage sludge, source-separated organics, green waste, and crop residues. Future iterations may incorporate industrial streams as replacement feed technologies mature and scale. The ideal scenario is not a choice between feed and carbon removal; it is a system where both happen in parallel, reinforcing each other.

## 10. Commercial Viability and the Nutrient Exchange Model

The economic engine of the ERF is anchored in a diversified revenue model operating as a Public-Private Partnership. Unlike traditional petrochemical fertilizer plants that rely solely on commodity sales, the ERF generates foundational income while restructuring the regional agricultural supply chain.

Municipalities and wastewater utilities currently face intense regulatory costs to dispose of toxic sludge cake. The ERF charges a premium municipal processing fee to handle these liabilities. The agricultural side operates on a strategic nutrient exchange. Instead of charging farmers to dispose of their manure, the ERF acquires this highly valuable feedstock at zero cost, liberating farmers from their current disposal fees. In return, the farmers receive a preferred discount on the outgoing biobased fertilizers.

This creates a powerful economic incentive for farmers to stop spreading raw manure on their land, directly addressing the regional nitrogen crisis, while binding them to the ERF as a loyal client base for the Green Urea. The secondary revenue stream is the high-value commodity export: selling premium Green Urea, charged Biochar, carbon black, and clean construction aggregates. This structure insulates the facility from global fertilizer price volatility and supports a rapid return on investment.

### Why Split Rather Than Burn: The Value of a Tonne of Methane

Conventional biogas plants burn their gas for heat, generate electricity in a combined heat and power unit, or upgrade it to biomethane for the gas grid. In every case the carbon returns to the atmosphere. Splitting the same methane yields 0.25 tonnes of hydrogen and 0.75 tonnes of solid carbon per tonne, keeping 2.75 tonnes of CO₂ out of the air.

| Value per tonne of methane | Gas €40/MWh | Gas €80/MWh (Dec 2026) | Gas €80, low-grade carbon |
|---|---|---|---|
| Burn for heat (replaces natural gas) | €616 | €1,232 | €1,232 |
| Combined heat and power | €626 | €681 | €681 |
| Biomethane to the grid, with certificate | €847 | €1,463 | €1,463 |
| **Split: hydrogen + carbon black, after electricity** | **€1,192** | **€1,662** | **€1,250** |
| Split, with removal credits at €100/t CO₂ | €1,468 | €1,938 | €1,525 |

<p class="note">Hydrogen valued at €3/kg (gas €40) and €5/kg (gas €80); carbon black at €950/t, or €400/t in the low-grade case; plasma electricity 12 kWh/kg H₂ at €90–100/MWh; biomethane certificate €15/MWh; methane 15.4 MWh/t (HHV) for gas sales and 13.9 MWh/t (LHV) for CHP at 40% electrical and 45% thermal efficiency, heat sold at €20/MWh. Per facility (8,000 t methane), splitting earns €9.5M (gas €40) to €13.3M (gas €80) against €6.8M to €11.7M for biomethane.</p>

Splitting earns the most in both price scenarios, by 40% over biomethane when gas is cheap and by about 14% when gas is expensive, and it roughly doubles the value of burning biogas for heat at normal gas prices. The decisive variable is the price of the carbon: if plasma carbon black sells only as a low-grade filler at about €400 per tonne, splitting merely matches burning for heat and falls behind biomethane. Proving carbon black quality and finding buyers is therefore a first-order commercial priority alongside the adsorption tests of Phase 1. Removal credits for solid carbon placed in durable uses would add a further €275 per tonne of methane at €100 per tonne of CO₂; they are excluded from the revenue projection.

### Excess Carbon Black Upgrading

While the carbon black is primarily used internally as a filtration engine, the facility generates a substantial surplus. This elemental carbon can be upgraded into conductive additives for electric vehicle batteries. At battery-grade specifications, this material could command roughly €5,000 to €11,000 per tonne depending on purity—a meaningful future upside, though realizing it requires dedicated purification equipment and a supplier qualification process (typically 12 to 24 months) that this blueprint defers to a later operating phase once the base facility is running and commodity-grade sales are established.

### Estimated Annual Revenue Projection (200,000-Tonne Facility)

| Revenue Stream | Annual Volume | Estimated Value |
|---|---|---|
| Toxic Line Municipal Processing Fees | 10,000 tonnes at €100 | €1.0M |
| Green Urea Sales | 20,000 tonnes at €500 | €10.0M |
| Biochar Sales | 3,360 tonnes at €300 | €1.0M |
| Carbon Black Sales | 6,000 tonnes at €950 | €5.7M |
| K-Struvite, Liquid Fertilizer & Aggregate | Variable | €0.5M |
| **Total Estimated Annual Revenue** | | **€18.2M** |

<p class="note">Carbon black pricing reflects Q1 2026 European market rates (N550 commodity grade, FOB). Battery-grade conductive carbon black pricing is a separate market with different specifications and qualification requirements. Urea, biochar, and carbon black volumes correspond to the mass balance in Section 8 and the equipment specified in Section 7. The carbon black line assumes the full 6,000 tonnes per year output is sellable—the true externally saleable volume depends on how much is consumed as filtration media within the facility (both in the Toxic Line's Adsorption Engine and the Biogas Upgrading Train), which should be quantified during empirical testing.<br>Note: Carbon credits and subsidies are not included in this projection.</p>

## 11. Logistical Geography: The Flemish Deployment Model

Scaling to the processing capacity required for Flanders' estimated 8.44 million tonnes of organic waste demands localized sizing and waterway integration. The network will not consist of 42 identical footprints. Mega-ERFs will serve the high-density metabolic loads of Antwerp, Ghent, and the Brussels periphery. Standard 200,000-tonne ERFs will serve medium-size cities. Rural, agriculture-heavy regions will host Ag-skewed ERFs featuring maximum bio-track capacities with minimal toxic sludge infrastructure.

- **The Canal and Port Imperative:** Road transport is impractical for the mass import of crushed basalt rock dust and the export of bulk Green Urea. Every ERF must be zoned within existing port infrastructure or along the primary inland waterway backbone like the Albert Canal. To secure the mineral supply chain for Enhanced Rock Weathering, the facility will establish long-term bulk procurement contracts with existing European basalt quarries (for example, the Eifel region in Germany), leveraging the extensive Rhine-Meuse-Scheldt canal network to guarantee low-emission, uninterrupted mineral delivery.
- **Ammonia-Powered Barges:** Because the ERFs inherently produce clean, green ammonia as the immediate precursor to urea, the logistics network can decarbonize its own transport. Inland barges running on the facility's own green ammonia will reduce the Scope 3 emissions of regional waste and fertilizer transport.
- **Zero-Empty-Kilometer Agricultural Transport:** While bulk commodity export utilizes the canal network, regional agricultural logistics operate on a highly efficient backhaul system. Trucks delivering liquid manure or crop residues to the ERF do not return to the farming hubs empty. Instead, they are immediately washed and reloaded with concentrated liquid fertilizer, K-Struvite, or biochar. This dual-purpose transport loop effectively cuts regional agricultural road traffic and its associated transport emissions in half.

## 12. The Experimental Rollout: A Phased Integration Strategy

To derisk the capital investment and prove the chemistry at an industrial scale, the Elementals Recycling blueprint relies on a two-phase experimental rollout utilizing existing Flemish biogas infrastructure and strategic manufacturer partnerships:

- **Phase 1: Laboratory Proof of Concept.** To bypass the prohibitive capital risk of constructing a full facility without empirical proof of filtration, a targeted laboratory proof of concept must be executed. For this initial validation, researchers should procure a commercial batch of HiiROC's existing carbon black—produced from their established UK installations. A prototype filtration bed must be constructed to test its capacity to capture heavy metals, PFAS, microplastics, and pharmaceuticals directly from a slipstream of active Flemish municipal sludge. If the carbon black fails to meet the VLAREMA purification thresholds, the facility can dynamically substitute the filtration media by purchasing commercially available activated carbon, funded by selling the facility's pristine carbon black on the open market. This ensures the project remains viable even if the internal filtration loop requires modification. If successful, the project proceeds to Phase 2.
- **Phase 2: The Slipstream Micro-Pilot.** After filtration validation, a continuous, 1-tonne-per-day pilot plant should be constructed and bolted directly onto an existing Flemish agricultural digester. By operating on a small biogas slipstream and utilizing containerized, modular units—micro-biogas upgrading skid, plasma torch, PSA nitrogen generator, and Haber-Bosch/urea skids—this phase will prove the autonomous closed-loop system in the real world before scaling up to a larger commercial facility. The total capital requirement for this integrated micro-pilot is estimated at €4.5 million to €7.0 million (Class 5 engineering projection).

## 13. Conclusion

Elementals Recycling proves that urban waste and agriculture do not need to exist in opposition. By combining advanced plasma electrolysis with rigorous carbon black adsorption, we can safely unlock the phosphorus and potassium trapped in municipal sludge without spreading PFAS or heavy metals onto our food-producing soils. This model delivers what the modern bioeconomy demands: absolute carbon containment, clean water recovery, total nutrient valorization, and strong commercial viability.

For decades, we have treated organic byproducts and municipal sludge as expensive disposal liabilities. The ERF architecture flips this paradigm, proving that with the correct integration of biological and thermochemical processes, these streams are highly profitable assets. Scaling this Public-Private Partnership model will permanently sever our reliance on imported synthetic fertilizers and eliminate the environmental threat of legacy pollutants.

Organic waste is not a problem. It is a resource waiting to be returned to its elemental form, the building blocks of life.

The component technologies are proven. The integration is ready to be tested. The clock is ticking.

<p class="closing">Let's get to work!</p>

## Key Frameworks and Literature

This blueprint is grounded in the following established scientific and regulatory frameworks:

- **Biorefine Cluster Europe (Ghent University):** Pioneering research on nutrient recovery from digestate and biobased fertilizers (RENURE criteria).
- **HiiROC:** Patented thermal plasma electrolysis technology for methane splitting into hydrogen and solid carbon black.
- **DreiSATS Project (Germany):** Demonstration of decentralized sewage sludge incineration with ceramic hot gas filters for heavy metal capture.
- **Enhanced Rock Weathering (ERW):** Verified field data (UNDO) showing 0.25 tonnes CO₂ captured per tonne of basalt applied to soils.
- **VLAREMA (Flemish Waste Regulations):** Regulatory framework for waste processing and heavy metal leaching thresholds.
- **European Nitrates Directive:** 170 kg N/ha manure application limit, driving the need for manure processing.
- **Precision Fermentation and Single-Cell Proteins:** Emerging technologies for converting CO₂ into protein-rich animal feed.
- **Azolla (Aquatic Fern):** Nitrogen-fixing, protein-rich biomass that can be grown on water surfaces with minimal inputs.
- **Carbon Black Adsorption:** Demonstrated capacity to bind PFAS, heavy metals, and microplastics from liquid and gas streams.

For a comprehensive reference list, please refer to the underlying research from the institutions and projects cited above.

## Research Priorities

To systematically derisk the capital investment and transition the ERF architecture from conceptual blueprint to physical infrastructure, the following critical empirical evaluations must be executed:

1. **Validate carbon black adsorption capacity:** rigorously test commercial carbon black against Flemish municipal sludge to quantify binding efficiencies for heavy metals, PFAS, microplastics, and pharmaceutical complexes.
2. **Demonstrate continuous plasma operation:** operate plasma electrolysis at a steady-state utilizing a synthesized biogas slipstream representative of mixed agricultural and municipal organic waste to evaluate fouling and energy scaling.
3. **Optimize nutrient recovery efficiencies:** fine-tune the stoichiometry of the chemical separation lines to maximize high-purity Nitrogen (Green Urea) and Phosphorus/Potassium (K-Struvite) yields across the full process chain.
4. **Perform a Life-Cycle Assessment (LCA):** conduct a peer-reviewed, cradle-to-gate LCA of the fully integrated system to validate the modeled atmospheric carbon mitigation and carbon negativity metrics, including a recalculation of the Section 8 Total Carbon Mitigation figure against the corrected component outputs.
5. **Conduct a Techno-Economic Analysis (TEA):** execute a high-resolution TEA at the pilot scale to validate operational expenditures, municipal processing fee structures, and commercial offtake viability to secure Series A infrastructure financing.
6. **Evaluate regulatory pathways:** streamline the legal classification parameters for the resulting biobased fertilizers against European RENURE criteria and validate the vitrified aggregate against VLAREMA heavy metal leaching thresholds.
7. **Obtain vendor-specific FEED quotes:** secure preliminary front-end engineering design quotes from ammonia and urea synthesis vendors and from pyrolysis equipment vendors for the upsized units in Section 7, to replace the scaled CAPEX estimates with binding figures.

8. **Qualify the carbon black and choose hydrogen pathways per site:** establish the grade and market price of plasma carbon black from biomethane, which decides whether splitting outperforms biomethane sales, and select the hydrogen offtake pathway (pipeline, ammonia or urea) for each candidate location.

These priorities form the empirical basis for the Phase 1 laboratory validations and the Phase 2 slipstream micro-pilot outlined in Section 12.
