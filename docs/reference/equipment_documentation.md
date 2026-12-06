# Equipment Classes

Equipment classes defined by WaTr (`ontology/equipment.ttl` and `watr:UnitProcess`). Direct process, objective, and role requirements are listed below; subclasses inherit their superclasses' requirements.

## Aeration Basin

**Term:** `watr:AerationBasin`

**Description:** A basin in a biological treatment train where air or oxygen is transferred into the mixed liquor to sustain the aerobic biomass. Named for the aeration equipment installed, not for the regime it is run in: a swing zone with diffusers that is operated unaerated is still an aeration basin, carrying Role-Anoxic.

**Superclasses:** `watr:Reactor`

**Required process:** `watr:Process-Aeration`

**Required role:** `watr:Role-Aerobic` or `watr:Role-Anoxic`

## Aerobic Digester

**Term:** `watr:AerobicDigester`

**Description:** A container to promote decomposition of organic waste in aerobic conditions

**Superclasses:** `watr:Digester`

**Required process:** `watr:Process-AerobicDigestion`

## Air Release Valve

**Term:** `watr:AirReleaseValve`

**Description:** Valve for vent trapped air pockets

**Superclasses:** `s223:Valve`

## Air Stripper

**Term:** `watr:AirStripper`

**Description:** A vessel, typically a packed tower, in which air is contacted with water to transfer dissolved gases and volatile organic compounds out of the water and into an off-gas stream

**Superclasses:** `watr:SeparationTank`

**Required process:** `watr:Process-Stripping`

## Anaerobic Digester

**Term:** `watr:AnaerobicDigester`

**Description:** A container to promote decomposition of organic waste in anaerobic conditions

**Superclasses:** `watr:Digester`

**Required process:** `watr:Process-AnaerobicDigestion`

## Anode

**Term:** `watr:Anode`

**Description:** An electrode where oxidation occurs, often a sacrificial component in electrocoagulation.

**Superclasses:** `watr:Electrode`

## Ball Valve

**Term:** `watr:BallValve`

**Description:** A valve which operates using a spherical ball with a hole (also known as a bore) through the middle.

**Superclasses:** `s223:Valve`

## Battery

**Term:** `watr:Battery`

**Description:** A device that stores energy for later use

**Superclasses:** `s223:Battery`

## Belt Filter Press

**Term:** `watr:BeltFilterPress`

**Description:** A dewatering unit that uses a belt system to separate solids from liquids

**Superclasses:** `watr:DewateringUnit`

**Required process:** `watr:Process-Filtration`

## Belt Thickener

**Term:** `watr:BeltThickener`

**Description:** A thickener that uses a belt system to separate solids from liquids

**Superclasses:** `watr:Thickener`

**Required process:** `watr:Process-Filtration`

## Biological Aerated Filter (BAF)

**Term:** `watr:BiologicalAeratedFilter`

**Description:** A filter that uses biological processes to remove contaminants.

**Superclasses:** `watr:Filter`, `watr:Reactor`

**Required process:** `watr:Process-BiologicallyActiveFiltration`

## Boiler

**Term:** `watr:Boiler`

**Description:** A device for heating water

**Superclasses:** `s223:Boiler`, `watr:UnitProcess`

**Required process:** `watr:Process-Combustion`

## Butterfly Valve

**Term:** `watr:ButterflyValve`

**Description:** A quarter-turn rotary valve used to isolate, start, stop, or regulate the flow of fluids

**Superclasses:** `s223:Valve`

## Cartridge Filtration Unit

**Term:** `watr:CartridgeFiltrationUnit`

**Description:** A filter system using a cartridge to remove contaminants from fluids

**Superclasses:** `watr:Filter`

## Cathode

**Term:** `watr:Cathode`

**Description:** An electrode where reduction occurs.

**Superclasses:** `watr:Electrode`

## Centrifugal Dewatering Unit

**Term:** `watr:CentrifugalDewateringUnit`

**Description:** A dewatering unit that uses centrifugal force to separate solids from liquids

**Superclasses:** `watr:DewateringUnit`

**Required process:** `watr:Process-Centrifugation`

## Centrifugal Thickener

**Term:** `watr:CentrifugalThickener`

**Description:** A thickener that uses centrifugal force to separate solids from liquids

**Superclasses:** `watr:Thickener`

**Required process:** `watr:Process-Centrifugation`

## Check Valve

**Term:** `watr:CheckValve`

**Description:** A valve that normally allows fluid (liquid or gas) to flow through it in only one direction

**Superclasses:** `s223:Valve`

## Chlorination Unit

**Term:** `watr:ChlorinationUnit`

**Description:** A unit that uses chlorine or chlorine compounds for disinfection.

**Superclasses:** `watr:DisinfectionUnit`

**Required process:** `watr:Process-Chlorination`

## Clarifier

**Term:** `watr:Clarifier`

**Description:** A sedimentation tank operated for its clarified overflow, which passes to the next stage of treatment

**Superclasses:** `watr:SedimentationTank`

**Required objective:** `watr:TreatmentObjective-Clarification`

## Coagulation Basin

**Term:** `watr:CoagulationBasin`

**Description:** A basin where coagulation occurs to destabilize particles in water

**Superclasses:** `watr:Reactor`

**Required process:** `watr:Process-Coagulation`

## Cogenerator

**Term:** `watr:Cogenerator`

**Description:** An equipment that produces both electricity and heat from the same energy source

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-Cogeneration`

## Compressor

**Term:** `watr:Compressor`

**Description:** An equipment that increases the pressure of a gas

**Superclasses:** `s223:Compressor`

## Concentration Sensor

**Term:** `watr:ConcentrationSensor`

**Description:** A sensor used to measure the concentration of specific substances (e.g., Total Dissolved Solids)

**Superclasses:** `s223:ConcentrationSensor`

## Condenser

**Term:** `watr:Condenser`

**Description:** A device used to condense a gaseous substance back into a liquid

**Superclasses:** `watr:HeatExchanger`, `watr:UnitProcess`

**Required process:** `watr:Process-Condensation`

## Conditioner

**Term:** `watr:Conditioner`

**Description:** An equipment used to prepare raw biogas from a digester by removing impurities

**Superclasses:** `s223:Equipment`

## Conductivity Sensor

**Term:** `watr:ConductivitySensor`

**Description:** A sensor used to measure the electrical conductivity of a solution

**Superclasses:** `s223:Sensor`

## ContinuouslyStirredTankReactor

**Term:** `watr:ContinuouslyStirredTankReactor`

**Description:** A reactor in which contents are well mixed and reactants are added continuously

**Superclasses:** `watr:Reactor`

## Controller

**Term:** `watr:Controller`

**Description:** A piece of equipment for regulation of a system or component in normal operation, which executes one or more `Function`s.

**Superclasses:** `s223:Controller`

## Crystallizer

**Term:** `watr:Crystallizer`

**Description:** An equipment used to produce solid crystals from a solution

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-Crystallization`

## Dewatering Unit

**Term:** `watr:DewateringUnit`

**Description:** A unit used to remove water from solid material

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required objective:** `watr:TreatmentObjective-Dewatering`

## Digester

**Term:** `watr:Digester`

**Description:** A container to promote decomposition of organic waste

**Superclasses:** `watr:Reactor`, `watr:UnitProcess`

**Required process:** `watr:Process-Digestion`

**Required objective:** `watr:TreatmentObjective-Stabilization`

## Dimethyl Ether (DME) Recovery System

**Term:** `watr:DMERecoverySystem`

**Description:** A system designed to recover a high percentage of Dimethyl Ether solvent in solvent-driven processes.

**Superclasses:** `s223:Equipment`

## Disinfection Unit

**Term:** `watr:DisinfectionUnit`

**Description:** A unit used to eliminate or reduce harmful microorganisms

**Superclasses:** `watr:Reactor`

**Required objective:** `watr:TreatmentObjective-Disinfection`

## Dissolved Air Flotation Thickener

**Term:** `watr:DissolvedAirFlotationThickener`

**Description:** A thickener that uses dissolved air to separate solids from liquids

**Superclasses:** `watr:Thickener`

**Required process:** `watr:Process-Flotation`

## Efficiency Sensor

**Term:** `watr:EfficiencySensor`

**Description:** A sensor used to measure the efficiency of a system or equipment

**Superclasses:** `s223:Sensor`

## Electrically Conducting Membrane

**Term:** `watr:ElectricallyConductingMembrane`

**Description:** A membrane capable of conducting electricity, used for in-situ cleaning or electro-oxidation processes.

**Superclasses:** `watr:Filter`

## Electro-Dialytic Crystallizer (EDC)

**Term:** `watr:ElectroDialyticCrystallizer`

**Description:** A modular system designed for brine concentration and crystallization, integrating electrodialysis and crystallization.

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-Crystallization`, `watr:Process-Electrodialysis`

## Electrocoagulation Unit

**Term:** `watr:ElectrocoagulationUnit`

**Description:** A unit that uses electrocoagulation for contaminant removal.

**Superclasses:** `s223:Equipment`, `watr:Reactor`

**Required process:** `watr:Process-Electrocoagulation`

## Electrode

**Term:** `watr:Electrode`

**Description:** A component where electrochemical reactions occur in electrified processes.

**Superclasses:** `s223:Equipment`

## Electrodialysis

**Term:** `watr:ElectrodialysisUnit`

**Description:** A unit that uses electricity to drive ion movement through a membrane

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-Electrodialysis`

## Electrolyzer

**Term:** `watr:Electrolyzer`

**Description:** An equipment that uses electricity to split liquids into constituent elements

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-Electrolysis`

## Electromagnetic Field (EMF) Device

**Term:** `watr:ElectromagneticFieldDevice`

**Description:** A device that generates an electromagnetic field, used as a pretreatment method for membrane scaling and fouling control.

**Superclasses:** `s223:Equipment`

## Equipment Region

**Term:** `watr:EquipmentRegion`

**Description:** An identifiable functional portion of a piece of equipment, distinguished by its treatment activity. It need not be physically partitioned or independently installed. Each region has exactly one direct equipment parent, at least one process, and at least one connection point. Nested regions must ultimately belong to equipment that is not itself a region. Roles are optional.

**Superclasses:** `s223:Equipment`

**Required process:** `watr:Process`

## Evaporator

**Term:** `watr:Evaporator`

**Description:** A device used to turn the liquid form of a substance into its gaseous form

**Superclasses:** `watr:HeatExchanger`, `watr:UnitProcess`

**Required process:** `watr:Process-Evaporation`

## Filter

**Term:** `watr:Filter`

**Description:** An equipment used to remove impurities from liquids or gases. Unlike s223:Filter, which asks every connection point to carry one compatible medium, it lets air ports for scouring, aeration or venting, and electrical ports, sit beside the liquid ports.

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-Filtration`

## Flare

**Term:** `watr:Flare`

**Description:** A device used to burn off unwanted gas

**Superclasses:** `s223:Equipment`

## Flocculation Basin

**Term:** `watr:FlocculationBasin`

**Description:** A tank where flocculation occurs to aggregate particles in water

**Superclasses:** `watr:Reactor`

**Required process:** `watr:Process-Flocculation`

## Flow Sensor

**Term:** `watr:FlowSensor`

**Description:** A sensor used to measure the flow rate of liquids or gases

**Superclasses:** `s223:FlowSensor`

## Frequency Sensor

**Term:** `watr:FrequencySensor`

**Description:** A sensor used to measure the frequency of a signal or mechanical vibration

**Superclasses:** `s223:Sensor`

## Gate

**Term:** `watr:Gate`

**Description:** Tool to control water flow and isolate sections

**Superclasses:** `s223:Valve`

## Globe Valve

**Term:** `watr:GlobeValve`

**Description:** A linear-motion valve primarily used for stopping, starting, and regulating (throttling) fluid flow

**Superclasses:** `s223:Valve`

## Granular Activated Carbon (GAC) Adsorber

**Term:** `watr:GranularActivatedCarbonAdsorber`

**Description:** A unit that uses granulated activated carbon to adsorb impurities from water.

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-GACFiltration`

## Gravity Belt Thickener

**Term:** `watr:GravityBeltThickener`

**Description:** A belt thickener in which gravity drains water through a porous moving belt. It uses filtration rather than the sedimentation mechanism of a conventional gravity thickener.

**Superclasses:** `watr:BeltThickener`

## Gravity Thickener

**Term:** `watr:GravityThickener`

**Description:** A thickener that uses gravity to separate solids from liquids

**Superclasses:** `watr:Thickener`

**Required process:** `watr:Process-Settling`

## Grinder

**Term:** `watr:Grinder`

**Description:** Machine that shreds solid waste into tiny particles

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-Comminution`

## Grit Chamber

**Term:** `watr:GritChamber`

**Description:** A chamber used to remove grit from wastewater

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-Settling`

**Required objective:** `watr:TreatmentObjective-SuspendedSolidsRemoval`

## Heat Exchanger

**Term:** `watr:HeatExchanger`

**Description:** Equipment that transfers heat between media, such as an evaporator or a condenser. Unlike s223:HydronicHeatExchanger, it places no constraint on the number, pairing or phase of its connection points, so it covers single-feed evaporators and air-cooled condensers.

**Superclasses:** `s223:Equipment`

## Imhoff Tank

**Term:** `watr:ImhoffTank`

**Description:** A sedimentation tank specifically designed for septic treatment

**Superclasses:** `watr:SepticTank`

## Ion Exchange Membrane

**Term:** `watr:IonExchangeMembrane`

**Description:** A membrane that selectively allows ions to pass through while blocking other substances

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-IonExchange`

## Level Sensor

**Term:** `watr:LevelSensor`

**Description:** A sensor used to detect the level of liquids or solids in a tank

**Superclasses:** `s223:Sensor`

## Manual Measurement Port

**Term:** `watr:ManualMeasurementPort`

**Description:** A location where manual measurements are taken

**Superclasses:** `s223:Sensor`

## MediaFiltration Unit

**Term:** `watr:MediaFiltrationUnit`

**Description:** A filter system that uses a bed of material to filter out contaminants

**Superclasses:** `watr:Filter`

**Required process:** `watr:Process-MediaFiltration`

## Membrane Aerated Biofilm Reactor

**Term:** `watr:MembraneAeratedBiofilmReaactor`

**Description:** A reactor that grows biofilm on membranes supplied with air

**Superclasses:** `watr:Reactor`

**Required process:** `watr:Process-Aeration`

## Membrane Bioreactor

**Term:** `watr:MembraneBioreactor`

**Description:** A filter system that combines a membrane process like microfiltration with a biological reactor

**Superclasses:** `watr:Filter`, `watr:Reactor`, `watr:SeparationTank`

**Required process:** `watr:Process-Biofiltration`, `watr:Process-Microfiltration` or `watr:Process-Ultrafiltration`

## Microfiltration Unit

**Term:** `watr:MicrofiltrationUnit`

**Description:** A filter system which removes contaminants from a liquid by passing it through a microporous membrane

**Superclasses:** `watr:Filter`

**Required process:** `watr:Process-Microfiltration`

## Mixing Basin

**Term:** `watr:MixingBasin`

**Description:** A tank where mixed liquor is stirred without aeration

**Superclasses:** `watr:Reactor`

**Required process:** `watr:Process-Mixing`

**Required role:** `watr:Role-Anoxic` or `watr:Role-Anaerobic`

## Molybdenum Sulfide (MoS2)-based Membrane

**Term:** `watr:MolybdenumSulfideBasedMembrane`

**Description:** A specific material demonstrating effectiveness in removing heavy metals and oxyanions with high selectivity.

**Superclasses:** `watr:Filter`

## Moving Bed Bioreactor (MBBR)

**Term:** `watr:MovingBedBioreactor`

**Description:** MBBR process using suspended growth media a tank

**Superclasses:** `watr:Filter`, `watr:Reactor`

**Required process:** `watr:Process-Biofiltration`

## Multifunctional Membrane

**Term:** `watr:MultifunctionalMembrane`

**Description:** A membrane integrating multiple processes (e.g., reduction, adsorption, filtration) for selective removal and recovery of contaminants.

**Superclasses:** `watr:Filter`

## Nanofiltration Unit

**Term:** `watr:NanofiltrationUnit`

**Description:** A membrane filter with a pore size between ultrafiltration and reverse osmosis, which rejects divalent ions and larger organic molecules while passing most monovalent salts

**Superclasses:** `watr:Filter`

## Oxidation Ditch

**Term:** `watr:OxidationDitch`

**Description:** Modified activated sludge process that uses a ring-shaped channel to biologically remove pollutants

**Superclasses:** `watr:Reactor`

**Required process:** `watr:Process-ActivatedSludge`

**Required objective:** `watr:TreatmentObjective-OrganicsRemoval`

## Oxygen Meter

**Term:** `watr:OxygenMeter`

**Description:** A sensor used to measure the concentration of oxygen

**Superclasses:** `s223:ConcentrationSensor`

## OxygenDemand Sensor

**Term:** `watr:OxygenDemandSensor`

**Description:** A sensor used to measure Chemical Oxygen Demand (COD) and Biological Oxygen Demand (BOD)

**Superclasses:** `s223:Sensor`

## Ozonation Unit

**Term:** `watr:OzonationUnit`

**Description:** A unit that uses ozone for water treatment.

**Superclasses:** `watr:UnitProcess`

**Required process:** `watr:Process-Ozonation`

## pH Sensor

**Term:** `watr:pHSensor`

**Description:** A sensor used to measure the pH of a solution

**Superclasses:** `watr:ConcentrationSensor`

## Plug Valve

**Term:** `watr:PlugValve`

**Description:** A valve with cylindrical or conically tapered plugs which can be rotated inside the valve body to control flow through the valve

**Superclasses:** `s223:Valve`

## PlugFlowReactor

**Term:** `watr:PlugFlowReactor`

**Description:** A type of reactor where the fluid flows in one direction through the tube

**Superclasses:** `watr:Reactor`

## Pond

**Term:** `watr:Pond`

**Description:** A body of still water smaller than a lake, used for treatment or storage.

**Superclasses:** `s223:Equipment`

## Pressure Sensor

**Term:** `watr:PressureSensor`

**Description:** A sensor used to measure pressure

**Superclasses:** `s223:PressureSensor`

## PressureExchanger

**Term:** `watr:PressureExchanger`

**Description:** A device used to transfer pressure energy from one fluid to another

**Superclasses:** `s223:Equipment`

## Pump

**Term:** `watr:Pump`

**Description:** A device used to move fluids by mechanical action. Unlike s223:Pump, which asks for water, oil or refrigerant, it accepts any s223:Mix-Fluid, so it covers sludge and other slurries.

**Superclasses:** `s223:Equipment`

## Rapid Sand Filter

**Term:** `watr:RapidSandFilter`

**Description:** A type of media filter that uses sand as the filter medium and operates at high filtration rates.

**Superclasses:** `watr:MediaFiltrationUnit`

**Required process:** `watr:Process-RapidSandFiltration`

## Reactor

**Term:** `watr:Reactor`

**Description:** A vessel in which a reaction or biological/chemical treatment process takes place

**Superclasses:** `watr:Tank`, `watr:UnitProcess`

## Reservoir

**Term:** `watr:Reservoir`

**Description:** A large natural or artificial body of water used for water supply

**Superclasses:** `s223:Equipment`

## Reverse Osmosis Membrane

**Term:** `watr:ReverseOsmosisMembrane`

**Description:** A membrane used for reverse osmosis

**Superclasses:** `watr:Filter`

**Required process:** `watr:Process-ReverseOsmosis`

## Rotary Drum Thickener

**Term:** `watr:RotaryDrumThickener`

**Description:** A thickener that uses a rotating drum to separate solids from liquids

**Superclasses:** `watr:Thickener`

**Required process:** `watr:Process-Filtration`

## Rotating Biological Contactor (RBC)

**Term:** `watr:RotatingBiologicalContactor`

**Description:** Fixed-film process using a slowly rotating discs partially submerged in a tank

**Superclasses:** `watr:Filter`, `watr:Reactor`

**Required process:** `watr:Process-Biofiltration`

## Rotation Sensor

**Term:** `watr:RotationSensor`

**Description:** A sensor used to measure the rotational speed or position of an object

**Superclasses:** `s223:Sensor`

## Screen

**Term:** `watr:Screen`

**Description:** An equipment used for separation

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-Screening`

**Required objective:** `watr:TreatmentObjective-SuspendedSolidsRemoval`

## Sedimentation Tank

**Term:** `watr:SedimentationTank`

**Description:** A tank in which suspended solids separate from water by settling under gravity

**Superclasses:** `watr:SeparationTank`

**Required process:** `watr:Process-Settling`

## Separation Tank

**Term:** `watr:SeparationTank`

**Description:** A tank that has at least two outlets (e.g. overflow and underflow)

**Superclasses:** `watr:Tank`, `watr:UnitProcess`

**Required process:** `watr:Process-Separation`

## Septic Tank

**Term:** `watr:SepticTank`

**Description:** A septic tank for on-site wastewater treatment

**Superclasses:** `watr:SedimentationTank`

## SequencingBatchReactor

**Term:** `watr:SequencingBatchReactor`

**Description:** A type of activated sludge process for wastewater treatment

**Superclasses:** `watr:Reactor`, `watr:SeparationTank`

**Required process:** `watr:Process-ActivatedSludge`, `watr:Process-Settling`

**Required objective:** `watr:TreatmentObjective-OrganicsRemoval`

## Sluice Gate

**Term:** `watr:SluiceGate`

**Description:** Large gate that slide vertically to control flow in channels, reservoirs, or treatment basins

**Superclasses:** `watr:Gate`

## Solvent Extraction System

**Term:** `watr:SolventExtractionSystem`

**Description:** A system that uses a solvent to selectively extract water from highly saline brines.

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required process:** `watr:Process-SolventExtraction`

## Speed Sensor

**Term:** `watr:SpeedSensor`

**Description:** A sensor used to measure the speed of an object or fluid

**Superclasses:** `s223:Sensor`

## Standardized Flow Cell

**Term:** `watr:StandardizedFlowCell`

**Description:** An experimental apparatus developed for research experiments, for example in Electrocoagulation (EC), in continuous flow mode.

**Superclasses:** `s223:Equipment`

## State of Charge Sensor

**Term:** `watr:StateOfChargeSensor`

**Description:** A sensor used to measure the remaining charge in a battery or energy storage system

**Superclasses:** `s223:Sensor`

## StaticMixer

**Term:** `watr:StaticMixer`

**Description:** A device for mixing liquids without moving components

**Superclasses:** `watr:Reactor`

**Required process:** `watr:Process-Mixing`

## Tank

**Term:** `watr:Tank`

**Description:** A vessel with at least one fluid connection point. A storage tank may use a single bidirectional port; flow-through subclasses require the appropriate inlet and outlet points.

**Superclasses:** `s223:Equipment`

## Temperature Sensor

**Term:** `watr:TemperatureSensor`

**Description:** A sensor used to measure temperature

**Superclasses:** `s223:TemperatureSensor`

## Thickener

**Term:** `watr:Thickener`

**Description:** A device used to increase the solids concentration of a slurry

**Superclasses:** `s223:Equipment`, `watr:UnitProcess`

**Required objective:** `watr:TreatmentObjective-Thickening`

## Three Way Valve

**Term:** `watr:ThreeWayValve`

**Description:** A valve that features three ports (connections)

**Superclasses:** `s223:Valve`

## TOC Sensor

**Term:** `watr:TotalOrganicCompoundConcentrationSensor`

**Description:** A sensor used to measure the total organic compound concentration

**Superclasses:** `watr:ConcentrationSensor`

## Trickling Filter

**Term:** `watr:TricklingFilter`

**Description:** A filter system that treats wastewater by trickling it over a bed of rocks or plastic

**Superclasses:** `watr:Filter`

**Required process:** `watr:Process-TricklingFiltration`

## Turbidity Meter

**Term:** `watr:TurbidityMeter`

**Description:** A sensor used to measure the turbidity (clarity) of a fluid

**Superclasses:** `s223:Sensor`

## Ultrafiltration Unit

**Term:** `watr:UltrafiltrationUnit`

**Description:** A filter system that uses a pressure-driven barrier to separate particles and solutes in a fluid

**Superclasses:** `watr:Filter`

**Required process:** `watr:Process-Ultrafiltration`

## Ultravioletlight Unit

**Term:** `watr:UltravioletLightUnit`

**Description:** A unit using ultraviolet light for disinfection

**Superclasses:** `watr:DisinfectionUnit`

**Required process:** `watr:Process-UVIrradiation`

## Unit Process

**Term:** `watr:UnitProcess`

**Description:** A unit process is a specific type of water treatment process that can be applied to water.

**Superclasses:** `s223:Equipment`

**Required process:** `watr:Process`

## UV/H2O2 Reactor

**Term:** `watr:UVH2O2Reactor`

**Description:** A specific reactor used in Advanced Oxidation Processes (AOPs) combining UV light with hydrogen peroxide.

**Superclasses:** `watr:Reactor`

**Required process:** `watr:Process-AdvancedOxidation`

**Required objective:** `watr:TreatmentObjective-OrganicsRemoval`

## Valve

**Term:** `watr:Valve`

**Description:** A device that regulates, directs or controls the flow of a fluid (gases or liquids) by opening, closing, or partially obstructing various passageways.

**Superclasses:** `s223:Valve`

## Variable Frequency Drive

**Term:** `watr:VariableFrequencyDrive`

**Description:** A type of AC motor drive that controls speed and torque by varying the frequency of the input electricity.

**Superclasses:** `s223:VariableFrequencyDrive`

## Volume Sensor

**Term:** `watr:VolumeSensor`

**Description:** A sensor used to measure the volume of a substance

**Superclasses:** `s223:Sensor`

## Wetland

**Term:** `watr:Wetland`

**Description:** A marsh or bog-like area that is permanently or seasonally saturated with water, used for pre- or post-treatment.

**Superclasses:** `s223:Equipment`
