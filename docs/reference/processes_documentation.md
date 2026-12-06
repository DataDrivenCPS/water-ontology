# Process Vocabulary

Treatment activities (`watr:Process-*`) asserted with `watr:hasProcess`. See the [Processes and Treatment Objectives map](process_objective_map.md) for the full tree view.

## Activated Sludge

**Term:** `watr:Process-ActivatedSludge`

**Description:** Suspended-growth biological treatment in which biomass is aerated and subsequently separated from the treated water.

**Superclasses:** `watr:Process-BiologicalProcess`

**Implies objective:** `watr:TreatmentObjective-OrganicsRemoval`

**Includes steps:** `watr:Process-Aeration`, `watr:Process-SolidLiquidSeparation`

## Adsorption

**Term:** `watr:Process-Adsorption`

**Description:** A process by which substances bind to a surface.

**Superclasses:** `watr:Process-PhysicalProcess`

**Implies objective:** `watr:TreatmentObjective-ConstituentRemoval`

## Advanced Oxidation Process (AOP)

**Term:** `watr:Process-AdvancedOxidation`

**Description:** Processes combining UV light with oxidants (e.g., UV-AOP) to destroy contaminants.

**Superclasses:** `watr:Process-Oxidation`

## Aeration

**Term:** `watr:Process-Aeration`

**Description:** A unit process that aerates (i.e., transfers oxygen into water).

**Superclasses:** `watr:Process-GasTransfer`

## Aerobic Digestion

**Term:** `watr:Process-AerobicDigestion`

**Description:** A biological process that breaks down organic matter in the presence of oxygen.

**Superclasses:** `watr:Process-Digestion`

## Air Scouring

**Term:** `watr:Process-AirScouring`

**Description:** A cleaning process that uses injected air to dislodge accumulated foulants or solids from filter media or membrane surfaces.

**Superclasses:** `watr:Process-Cleaning`

## Anaerobic Digestion

**Term:** `watr:Process-AnaerobicDigestion`

**Description:** A biological process that breaks down organic matter in the absence of oxygen.

**Superclasses:** `watr:Process-Digestion`

## Anaerobic-Anoxic-Oxic (A2O)

**Term:** `watr:Process-A2O`

**Description:** Anaerobic-anoxic-aerobic process for simultaneous biological nitrogen and phosphorus removal.

**Superclasses:** `watr:Process-ActivatedSludge`

**Implies objective:** `watr:TreatmentObjective-NitrogenRemoval`, `watr:TreatmentObjective-PhosphorusRemoval`

**Includes steps:** `watr:Process-Denitrification`, `watr:Process-EnhancedBiologicalPhosphorusRemoval`, `watr:Process-Nitrification`, `watr:Process-Recirculation`

## Anoxic-Aerobic

**Term:** `watr:Process-AO`

**Description:** Two-stage process with anoxic zone followed by aerobic zone for biological nitrogen removal.

**Superclasses:** `watr:Process-ActivatedSludge`

**Implies objective:** `watr:TreatmentObjective-NitrogenRemoval`

**Includes steps:** `watr:Process-Denitrification`, `watr:Process-Nitrification`

## Backwashing

**Term:** `watr:Process-Backwashing`

**Description:** A cleaning process in which water, and sometimes air, is driven backward through a filter or membrane system to remove accumulated solids.

**Superclasses:** `watr:Process-Cleaning`

## Biofiltration

**Term:** `watr:Process-Biofiltration`

**Description:** A filtration method that uses biological processes to remove contaminants.

**Superclasses:** `watr:Process-BiologicalProcess`, `watr:Process-Filtration`

## Biological Process

**Term:** `watr:Process-BiologicalProcess`

**Description:** A unit process that utilizes biological activity for water treatment.

**Superclasses:** `watr:Process`

## Biologically Active Filtration (BAF)

**Term:** `watr:Process-BiologicallyActiveFiltration`

**Description:** A biologically activated filtration column.

**Superclasses:** `watr:Process-Biofiltration`

## BiosolidsDisposal (deprecated)

**Term:** `watr:Process-BiosolidsDisposal`

**Deprecated:** Replaced by `watr:TreatmentObjective-BiosolidsDisposal`.

**Description:** Deprecated designation; use TreatmentObjective-BiosolidsDisposal. The replacement distinguishes treatment mechanism from objective.

## Centrifugation

**Term:** `watr:Process-Centrifugation`

**Description:** A process that uses centrifugal force to separate substances of different densities.

**Superclasses:** `watr:Process-SolidLiquidSeparation`

## Chemical Precipitation

**Term:** `watr:Process-ChemicalPrecipitation`

**Description:** Addition of a reagent that converts a dissolved constituent into an insoluble solid, so that it can be separated from the water. This process implies general constituent removal. Which constituent it targets depends on the reagent, so the modeler states the specific removal objective on the equipment.

**Superclasses:** `watr:Process-ChemicalProcess`

**Implies objective:** `watr:TreatmentObjective-ConstituentRemoval`

## Chemical Process

**Term:** `watr:Process-ChemicalProcess`

**Description:** A unit process that uses chemical reaction, chemical addition, or both to achieve a desired effect.

**Superclasses:** `watr:Process`

## Chemical Reduction

**Term:** `watr:Process-Reduction`

**Description:** Mechanism by which contaminants are transformed through the gain of electrons.

**Superclasses:** `watr:Process-ChemicalProcess`

## ChemicalAddition (deprecated)

**Term:** `watr:Process-ChemicalAddition`

**Deprecated:** Replaced by `watr:Process-Dosing`.

**Description:** Deprecated process designation; use Process-Dosing.

**Superclasses:** `watr:Process-Dosing`

## Chlorination

**Term:** `watr:Process-Chlorination`

**Description:** Dosing chlorine or a chlorine compound into water with contact time designed for disinfection. The intended objective is disinfection; actual performance depends on dose, contact time and water quality.

**Superclasses:** `watr:Process-Dosing`

**Implies objective:** `watr:TreatmentObjective-Disinfection`

## ChlorineDosing (deprecated)

**Term:** `watr:Process-ChlorineDosing`

**Deprecated:** Replaced by `watr:Process-Chlorination`.

**Description:** Deprecated designation; use Process-Chlorination. The replacement distinguishes treatment mechanism from objective.

## Cleaning

**Term:** `watr:Process-Cleaning`

**Description:** A maintenance-oriented process that removes accumulated solids, foulants, or residual materials from water treatment equipment.

**Superclasses:** `watr:Process-PhysicalProcess`

**Implies objective:** `watr:TreatmentObjective-EquipmentCleaning`

## Closed Circuit Reverse Osmosis (CCRO)

**Term:** `watr:Process-ClosedCircuitReverseOsmosis`

**Description:** Reverse osmosis operated as a batch, with the concentrate recirculated to the feed side of the same module until a target recovery is reached and then displaced, rather than run as a once-through stage.

**Superclasses:** `watr:Process-ReverseOsmosis`

## Coagulation

**Term:** `watr:Process-Coagulation`

**Description:** A unit process that adds chemicals to water to cause small particles to clump together.

**Superclasses:** `watr:Process-Dosing`

## Cogeneration

**Term:** `watr:Process-Cogeneration`

**Description:** A process that combusts biosolids or biogas to produce electricity and heat simultaneously.

**Superclasses:** `watr:Process-Combustion`

## Combustion

**Term:** `watr:Process-Combustion`

**Description:** A process that combusts biosolids or biogas.

**Superclasses:** `watr:Process-ChemicalProcess`, `watr:Process-PhysicalProcess`

## Comminution

**Term:** `watr:Process-Comminution`

**Description:** Process of reducing solid materials into smaller particles through mechanical forces such as crushing, grinding, impact, shear, or compression.

**Superclasses:** `watr:Process-PhysicalProcess`

## Composting

**Term:** `watr:Process-Composting`

**Description:** Biological degradation of organic materials under controlled aerobic conditions.

**Superclasses:** `watr:Process-BiologicalProcess`

**Implies objective:** `watr:TreatmentObjective-BiosolidsDisposal`, `watr:TreatmentObjective-Stabilization`

## Condensation

**Term:** `watr:Process-Condensation`

**Description:** A process of turning a vapor into a liquid.

**Superclasses:** `watr:Process-PhysicalProcess`

## Crystallization

**Term:** `watr:Process-Crystallization`

**Description:** A process of forming solid crystals from a solution.

**Superclasses:** `watr:Process-Solidification`

## Dechlorination (deprecated)

**Term:** `watr:Process-Dechlorination`

**Deprecated:** Replaced by `watr:TreatmentObjective-ChlorineResidualRemoval`.

**Description:** Deprecated designation; use TreatmentObjective-ChlorineResidualRemoval. The replacement distinguishes treatment mechanism from objective.

## Denitrification

**Term:** `watr:Process-Denitrification`

**Description:** Process by which nitrate is deoxidized to nitrogen gas and nitrogen oxides.

**Superclasses:** `watr:Process-BiologicalProcess`

**Implies objective:** `watr:TreatmentObjective-NitrogenRemoval`

## Dewatering (deprecated)

**Term:** `watr:Process-Dewatering`

**Deprecated:** Replaced by `watr:TreatmentObjective-Dewatering`.

**Description:** Deprecated designation; use TreatmentObjective-Dewatering. The replacement distinguishes treatment mechanism from objective.

## Digestion

**Term:** `watr:Process-Digestion`

**Description:** A biological process that breaks down organic matter over a long duration in a tank.

**Superclasses:** `watr:Process-BiologicalProcess`

**Implies objective:** `watr:TreatmentObjective-Stabilization`

## Disinfection (deprecated)

**Term:** `watr:Process-Disinfection`

**Deprecated:** Replaced by `watr:TreatmentObjective-Disinfection`.

**Description:** Deprecated designation; use TreatmentObjective-Disinfection. The replacement distinguishes treatment mechanism from objective.

## Dosing

**Term:** `watr:Process-Dosing`

**Description:** Metered addition of a reagent to water, such as chlorine, coagulant, polymer, acid, base, or sulfite.

**Superclasses:** `watr:Process-ChemicalProcess`

## Drying (deprecated)

**Term:** `watr:Process-Drying`

**Deprecated:** Replaced by `watr:TreatmentObjective-Drying`.

**Description:** Deprecated designation; use TreatmentObjective-Drying. The replacement distinguishes treatment mechanism from objective.

## Electro-Dialytic Crystallization (EDC)

**Term:** `watr:Process-ElectroDialyticCrystallization`

**Description:** A novel integrated process combining electrodialysis and crystallization for energy-efficient Zero-Liquid Discharge (ZLD) by maintaining a saturated brine stream.

**Superclasses:** `watr:Process-Crystallization`, `watr:Process-Electrodialysis`

## Electrocoagulation (EC)

**Term:** `watr:Process-Electrocoagulation`

**Description:** An electrified pretreatment technology using sacrificial anodes to release coagulant precursors for contaminant removal.

**Superclasses:** `watr:Process-Coagulation`, `watr:Process-PhysicalProcess`

## Electrodialysis

**Term:** `watr:Process-Electrodialysis`

**Description:** A process that uses ion-exchange membranes and an electric potential to separate ions from water.

**Superclasses:** `watr:Process-ChemicalProcess`, `watr:Process-MembraneProcess`, `watr:Process-Separation`

## Electrolysis

**Term:** `watr:Process-Electrolysis`

**Description:** A process that uses a direct electric current to drive an otherwise non-spontaneous chemical reaction.

**Superclasses:** `watr:Process-ChemicalProcess`

## Electrooxidation (EO)

**Term:** `watr:Process-Electrooxidation`

**Description:** Oxidation of contaminants at the surface of an anode, and by oxidants generated there, under an applied electric current rather than by a dosed reagent.

**Superclasses:** `watr:Process-Oxidation`, `watr:Process-PhysicalProcess`

## Elutriation

**Term:** `watr:Process-Elutriation`

**Description:** A process that uses a stream of fluid flowing upward to separate a mixture of particles based on their size, shape, and density.

**Superclasses:** `watr:Process-Separation`

## Enhanced Biological Phosphorus Removal (EBPR)

**Term:** `watr:Process-EnhancedBiologicalPhosphorusRemoval`

**Description:** Uptake of phosphorus into biomass beyond ordinary metabolic requirements, achieved by cycling the biomass through anaerobic and aerobic conditions.

**Superclasses:** `watr:Process-BiologicalProcess`

**Implies objective:** `watr:TreatmentObjective-PhosphorusRemoval`

## Evaporation

**Term:** `watr:Process-Evaporation`

**Description:** A process of turning a liquid into a vapor.

**Superclasses:** `watr:Process-PhysicalProcess`

## Feed Reversal Reverse Osmosis (FRRO)

**Term:** `watr:Process-FeedReversalReverseOsmosis`

**Description:** Reverse osmosis in which the direction of feed flow through the train is periodically reversed, so that the elements which saw the most concentrated water see the feed next and scale that has begun to form is redissolved.

**Superclasses:** `watr:Process-ReverseOsmosis`

## Filtration

**Term:** `watr:Process-Filtration`

**Description:** Separation of constituents by passing liquid water through a filter or membrane. Includes media filtration and membrane filtration such as microfiltration, ultrafiltration and reverse osmosis; membrane use alone does not imply filtration.

**Superclasses:** `watr:Process-Separation`

## Five-Stage BARDENPHO (BARnard DENitrification and PHOsphorus removal)

**Term:** `watr:Process-FiveStageBardenpho`

**Description:** A five-stage biological nutrient removal process specifically designed for nitrogen and phosphorus.

**Superclasses:** `watr:Process-ActivatedSludge`

**Implies objective:** `watr:TreatmentObjective-NitrogenRemoval`, `watr:TreatmentObjective-PhosphorusRemoval`

**Includes steps:** `watr:Process-Denitrification`, `watr:Process-EnhancedBiologicalPhosphorusRemoval`, `watr:Process-Nitrification`, `watr:Process-Recirculation`

## Flocculation

**Term:** `watr:Process-Flocculation`

**Description:** A unit process that gently mixes water to allow coagulated particles to form larger clumps.

**Superclasses:** `watr:Process-ChemicalProcess`, `watr:Process-Mixing`

## Flotation

**Term:** `watr:Process-Flotation`

**Description:** A unit process that uses buoyancy to separate solids from water, often using air bubbles.

**Superclasses:** `watr:Process-SolidLiquidSeparation`

## Fluidized Bed Incineration

**Term:** `watr:Process-FluidizedBedIncineration`

**Description:** A process that combusts a constantly moving bed of biosolids.

**Superclasses:** `watr:Process-Combustion`

**Implies objective:** `watr:TreatmentObjective-BiosolidsDisposal`

## Four-Stage BARDENPHO (BARnard DENitrification and PHOsphorus removal)

**Term:** `watr:Process-FourStageBardenpho`

**Description:** A four-stage biological nutrient removal process with two anoxic and two aerobic zones.

**Superclasses:** `watr:Process-ActivatedSludge`

**Implies objective:** `watr:TreatmentObjective-NitrogenRemoval`

**Includes steps:** `watr:Process-Denitrification`, `watr:Process-Nitrification`, `watr:Process-Recirculation`

## GAC Filtration

**Term:** `watr:Process-GACFiltration`

**Description:** Filtration through a bed of granular activated carbon, which retains particles as any granular medium does and adsorbs dissolved constituents onto the carbon's surface.

**Superclasses:** `watr:Process-Adsorption`, `watr:Process-MediaFiltration`

## Gas Transfer

**Term:** `watr:Process-GasTransfer`

**Description:** A unit process that transfers gases, such as oxygen or carbon dioxide, into or out of water.

**Superclasses:** `watr:Process-PhysicalProcess`

## GranularActivatedCarbon (deprecated)

**Term:** `watr:Process-GranularActivatedCarbon`

**Deprecated:** Replaced by `watr:Process-GACFiltration`.

**Description:** Deprecated process designation; use Process-GACFiltration.

**Superclasses:** `watr:Process-GACFiltration`

## High-Density Sludge (HDS) Process

**Term:** `watr:Process-HighDensitySludge`

**Description:** Lime neutralization of an acidic stream, typically acid mine drainage, in which previously formed sludge is recycled into the reaction so that metal hydroxides precipitate onto existing particles and settle as a denser sludge.

**Superclasses:** `watr:Process-ChemicalProcess`, `watr:Process-PhysicalProcess`

**Implies objective:** `watr:TreatmentObjective-Neutralization`

## Hydrolysis

**Term:** `watr:Process-Hydrolysis`

**Description:** A process reaction in which a water molecule is consumed to split a larger molecule into smaller fragments.

**Superclasses:** `watr:Process-ChemicalProcess`

## Ion Exchange

**Term:** `watr:Process-IonExchange`

**Description:** A process in which ions are exchanged between a solution and an ion-exchange resin or membrane.

**Superclasses:** `watr:Process-ChemicalProcess`, `watr:Process-PhysicalProcess`

**Implies objective:** `watr:TreatmentObjective-ConstituentRemoval`

## Land Application

**Term:** `watr:Process-LandApplication`

**Description:** Spreading treated biosolids on agricultural or reclamation land, where they serve as a soil amendment.

**Superclasses:** `watr:Process-PhysicalProcess`

**Implies objective:** `watr:TreatmentObjective-BiosolidsDisposal`

## Landfill (deprecated)

**Term:** `watr:Process-Landfill`

**Deprecated:** Replaced by `watr:Process-Landfilling`.

**Description:** Deprecated designation; use Process-Landfilling. The replacement distinguishes treatment mechanism from objective.

## Landfilling

**Term:** `watr:Process-Landfilling`

**Description:** Placing treated biosolids in a landfill, whether in a dedicated cell or with municipal solid waste.

**Superclasses:** `watr:Process-PhysicalProcess`

**Implies objective:** `watr:TreatmentObjective-BiosolidsDisposal`

## Media Filtration

**Term:** `watr:Process-MediaFiltration`

**Description:** A filtration process that uses a bed of media (as opposed to a membrane-based process).

**Superclasses:** `watr:Process-Filtration`, `watr:Process-SolidLiquidSeparation`

## Membrane Distillation (MD)

**Term:** `watr:Process-MembraneDistillation`

**Description:** Separation driven by a vapour pressure difference across a hydrophobic membrane: water evaporates on the warm feed side, crosses the membrane as vapour, and condenses on the cool permeate side, while the liquid feed is held back.

**Superclasses:** `watr:Process-MembraneProcess`

## Membrane Process

**Term:** `watr:Process-MembraneProcess`

**Description:** A separation process that uses a membrane. Includes membrane filtration, membrane distillation and electrodialysis; transport may be driven by pressure, a vapour-pressure difference or an electric potential.

**Superclasses:** `watr:Process-Separation`

## Microfiltration

**Term:** `watr:Process-Microfiltration`

**Description:** Membrane filtration at a pore size of roughly 0.1 to 1 micron, retaining suspended solids, bacteria and larger colloids. The pore-size range characterizes the method; a model states its intended treatment objective separately.

**Superclasses:** `watr:Process-Filtration`, `watr:Process-MembraneProcess`, `watr:Process-SolidLiquidSeparation`

## Mixing

**Term:** `watr:Process-Mixing`

**Description:** A unit process that mixes water with chemicals or other substances to achieve a desired effect.

**Superclasses:** `watr:Process-PhysicalProcess`

## Modified Ludzack-Ettinger (MLE)

**Term:** `watr:Process-MLE`

**Description:** Modification of AO with an internal recycle returning nitrate to the anoxic zone.

**Superclasses:** `watr:Process-AO`

**Implies objective:** `watr:TreatmentObjective-NitrogenRemoval`

**Includes steps:** `watr:Process-Recirculation`

## Multiple Hearth Incineration (MHI)

**Term:** `watr:Process-MultipleHearthIncineration`

**Description:** A process that combusts biosolids as they move through a series of stacked hearths with controlled air flow.

**Superclasses:** `watr:Process-Combustion`

**Implies objective:** `watr:TreatmentObjective-BiosolidsDisposal`

## Neutralization (deprecated)

**Term:** `watr:Process-Neutralization`

**Deprecated:** Replaced by `watr:TreatmentObjective-Neutralization`.

**Description:** Deprecated designation; use TreatmentObjective-Neutralization. The replacement distinguishes treatment mechanism from objective.

## Nitrification

**Term:** `watr:Process-Nitrification`

**Description:** Process by which ammonia is oxidized to nitrite and subsequently nitrate.

**Superclasses:** `watr:Process-BiologicalProcess`

**Implies objective:** `watr:TreatmentObjective-AmmoniaControl`

## Osmotically Assisted Reverse Osmosis (OARO)

**Term:** `watr:Process-OsmoticallyAssistedReverseOsmosis`

**Description:** Reverse osmosis in which a saline sweep stream on the permeate side lowers the osmotic pressure difference across the membrane, so that a hypersaline feed can be concentrated further than the applied pressure would otherwise allow.

**Superclasses:** `watr:Process-ReverseOsmosis`

## Oxidation

**Term:** `watr:Process-Oxidation`

**Description:** A unit process that adds oxidizing agents to water to remove contaminants or improve water quality.

**Superclasses:** `watr:Process-ChemicalProcess`

## Ozonation

**Term:** `watr:Process-Ozonation`

**Description:** A water treatment process that uses ozone as an oxidant. The process alone does not establish whether the intended treatment objective is disinfection, oxidation of a contaminant, or taste-and-odour control.

**Superclasses:** `watr:Process-Oxidation`

## pHAdjustment (deprecated)

**Term:** `watr:Process-pHAdjustment`

**Deprecated:** Replaced by `watr:TreatmentObjective-pHControl`.

**Description:** Deprecated designation; use TreatmentObjective-pHControl. The replacement distinguishes treatment mechanism from objective.

## Physical Process

**Term:** `watr:Process-PhysicalProcess`

**Description:** A unit process that relies on physical forces to separate or treat water.

**Superclasses:** `watr:Process`

## Purging

**Term:** `watr:Process-Purging`

**Description:** A process that flushes retained liquid, solids, or gas from equipment or piping to restore operating conditions or prepare for another cycle.

**Superclasses:** `watr:Process-Cleaning`

## Rapid Sand Filtration

**Term:** `watr:Process-RapidSandFiltration`

**Description:** A filtration process that uses a bed of sand to remove impurities at high flow rates.

**Superclasses:** `watr:Process-MediaFiltration`

## Recirculation

**Term:** `watr:Process-Recirculation`

**Description:** A process that returns a portion of a treated or intermediate flow back upstream to maintain hydraulic, solids, or biological performance.

**Superclasses:** `watr:Process-PhysicalProcess`

## Reverse Osmosis (RO)

**Term:** `watr:Process-ReverseOsmosis`

**Description:** Separation across a semi-permeable membrane under an applied pressure greater than the osmotic pressure of the feed, so that water passes and dissolved salts are retained.

**Superclasses:** `watr:Process-Filtration`, `watr:Process-MembraneProcess`

## Screening

**Term:** `watr:Process-Screening`

**Description:** A unit process that removes large solids from water, such as leaves, branches, and other debris.

**Superclasses:** `watr:Process-Separation`

## Sedimentation (deprecated)

**Term:** `watr:Process-Sedimentation`

**Deprecated:** Replaced by `watr:Process-Settling`.

**Description:** Deprecated process designation; use Process-Settling.

**Superclasses:** `watr:Process-Settling`

## Separation

**Term:** `watr:Process-Separation`

**Description:** The most generic process for separation of any two constituents.

**Superclasses:** `watr:Process-PhysicalProcess`

**Implies objective:** `watr:TreatmentObjective-ConstituentRemoval`

## Settling

**Term:** `watr:Process-Settling`

**Description:** A unit process that allows solids to settle out of water by gravity.

**Superclasses:** `watr:Process-SolidLiquidSeparation`

## Slow Sand Filtration

**Term:** `watr:Process-SlowSandFiltration`

**Description:** A filtration process that uses a bed of sand to remove impurities at low flow rates.

**Superclasses:** `watr:Process-MediaFiltration`

## Softening (deprecated)

**Term:** `watr:Process-Softening`

**Deprecated:** Replaced by `watr:TreatmentObjective-Softening`.

**Description:** Deprecated designation; use TreatmentObjective-Softening. The replacement distinguishes treatment mechanism from objective.

## Solid-Liquid Separation

**Term:** `watr:Process-SolidLiquidSeparation`

**Description:** Separation of suspended solids from the liquid carrying them, by settling, flotation, filtration or centrifugal force. Distinguished from separations that act on dissolved or gaseous constituents.

**Superclasses:** `watr:Process-Separation`

## Solidification

**Term:** `watr:Process-Solidification`

**Description:** A process of turning a liquid into a solid (e.g., freezing).

**Superclasses:** `watr:Process-PhysicalProcess`

## Solvent-Based Extraction

**Term:** `watr:Process-SolventExtraction`

**Description:** A non-membrane, non-thermal method using a solvent to selectively extract water from highly saline brines.

**Superclasses:** `watr:Process-ChemicalProcess`, `watr:Process-Separation`

## Stripping

**Term:** `watr:Process-Stripping`

**Description:** Gas stripping for removal of dissolved gases such as ammonia and volatile organic compounds.

**Superclasses:** `watr:Process-Separation`

## Sulfite Dosing

**Term:** `watr:Process-SulfiteDosing`

**Description:** Metered addition of sulfur dioxide, sodium sulfite, bisulfite or metabisulfite, which reduces free and combined chlorine to chloride.

**Superclasses:** `watr:Process-Dosing`

**Implies objective:** `watr:TreatmentObjective-ChlorineResidualRemoval`

## Thermal Hydrolysis

**Term:** `watr:Process-ThermalHydrolysis`

**Description:** A process that breaks down complex organic matter into soluble compounds using heat and pressure.

**Superclasses:** `watr:Process-Hydrolysis`, `watr:Process-ThermalTreatment`

## Thermal Treatment

**Term:** `watr:Process-ThermalTreatment`

**Description:** Heating of water or biosolids, as in pasteurization. The process alone does not establish whether the intended treatment objective is disinfection, drying, hydrolysis, or another thermal result.

**Superclasses:** `watr:Process-PhysicalProcess`

## ThermalDisinfection (deprecated)

**Term:** `watr:Process-ThermalDisinfection`

**Deprecated:** Replaced by `watr:Process-ThermalTreatment`.

**Description:** Deprecated designation; use Process-ThermalTreatment. The replacement distinguishes treatment mechanism from objective.

## Thickening (deprecated)

**Term:** `watr:Process-Thickening`

**Deprecated:** Replaced by `watr:TreatmentObjective-Thickening`.

**Description:** Deprecated designation; use TreatmentObjective-Thickening. The replacement distinguishes treatment mechanism from objective.

## TricklingFiltration

**Term:** `watr:Process-TricklingFiltration`

**Description:** Trickling filter using any media (e.g., plastic, sand, gravel, etc.)

**Superclasses:** `watr:Process-Biofiltration`

## Ultrafiltration

**Term:** `watr:Process-Ultrafiltration`

**Description:** Membrane filtration at a pore size of roughly 0.01 to 0.1 micron, retaining colloids and macromolecules as well as the suspended solids microfiltration retains. The pore-size range characterizes the method; a model states its intended treatment objective separately.

**Superclasses:** `watr:Process-Filtration`, `watr:Process-MembraneProcess`, `watr:Process-SolidLiquidSeparation`

## Ultraviolet Irradiation

**Term:** `watr:Process-UVIrradiation`

**Description:** Exposure of water to ultraviolet light. Named for what it does rather than what it is for: the same irradiation serves disinfection and, combined with an oxidant, advanced oxidation.

**Superclasses:** `watr:Process-PhysicalProcess`

## University of Cape Town (UCT)

**Term:** `watr:Process-UCT`

**Description:** Variant of A2O with modified recycle streams for phosphorus removal.

**Superclasses:** `watr:Process-A2O`

**Implies objective:** `watr:TreatmentObjective-NitrogenRemoval`, `watr:TreatmentObjective-PhosphorusRemoval`

## UVDisinfection (deprecated)

**Term:** `watr:Process-UVDisinfection`

**Deprecated:** Replaced by `watr:Process-UVIrradiation`.

**Description:** Deprecated process designation; use Process-UVIrradiation.

**Superclasses:** `watr:Process-UVIrradiation`

## Water Treatment Process

**Term:** `watr:Process`

**Description:** A physical, chemical, or biological activity performed by a piece of equipment or by a system.
