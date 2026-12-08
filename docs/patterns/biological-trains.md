# Biological Nutrient Removal Trains

Biological nutrient removal (BNR) plants bring together nearly every feature of
WaTr: multi-unit `s223:System`s, compound processes, biological regime roles,
recycle loops carrying mixed liquor and sludge, swing zones, and functional
regions inside a single basin.

## Full Train Walkthrough: Three-Stage A2/O

An **anaerobic–anoxic–oxic (A2/O)** train removes organics, nitrogen, and
phosphorus across three sequential biological zones, a secondary clarifier, an
internal nitrate-rich mixed-liquor recycle loop, and a return activated sludge
(RAS) loop:

```text
Influent ---> [Anaerobic] ---> [Anoxic] ---> [Aerobic] ---> [Clarifier] ---> Effluent
                  ^               ^              |               |  \
                  |               +-- Internal --+               |   +--> WAS
                  +--------------------- RAS --------------------+
```

In {download}`a2o-train.ttl <../../examples/a2o-train.ttl>` (modeled after
Figure 6-14 of the US EPA *Nutrient Control Design Manual*), the model is
structured in three clean layers:

### 1. The Train System and Nested Recycle Assemblies

`watr:Process-A2O` lives on the train system (`:a2oTrain`), because no single
basin performs A2/O alone. Recirculation lives on two nested recycle subsystems
(`:internalRecycleSystem` and `:rasSystem`), each grouping its pump and
isolation valve:

```turtle
:a2oTrain a s223:System ;
    rdfs:label "A2/O Treatment Train" ;
    s223:hasMember :anaerobicZone, :anoxicZone, :aerobicZone, :clarifier,
                   :internalRecycleSystem, :rasSystem ;
    watr:hasProcess watr:Process-A2O .

:internalRecycleSystem a s223:System ;
    rdfs:label "Internal Nitrate-Rich Recycle Assembly" ;
    s223:hasMember :internalRecycleValve, :internalRecyclePump ;
    watr:hasProcess watr:Process-Recirculation .

:rasSystem a s223:System ;
    rdfs:label "Return Activated Sludge Assembly" ;
    s223:hasMember :rasValve, :rasPump ;
    watr:hasProcess watr:Process-Recirculation .
```

### 2. The Treatment Zones and Secondary Clarifier

Each zone declares its **commissioned regime role** and its
**installation-specific biological activity**—while class defaults fill in
mixing, aeration, settling, and clarification automatically:

```turtle
:anaerobicZone a watr:MixingBasin ;
    s223:hasRole watr:Role-Anaerobic ;
    watr:hasProcess watr:Process-EnhancedBiologicalPhosphorusRemoval .

:anoxicZone a watr:MixingBasin ;
    s223:hasRole watr:Role-Anoxic ;
    watr:hasProcess watr:Process-Denitrification .

:aerobicZone a watr:AerationBasin ;
    s223:hasRole watr:Role-Aerobic ;
    watr:hasProcess watr:Process-Nitrification .

:clarifier a watr:Clarifier ;
    s223:hasRole watr:Role-Secondary .
```

### 3. Media and Recycle Loops

- Forward flow and internal recycle pipes carry `watr:Sludge-MixedLiquor`.
- Return activated sludge (RAS) and waste activated sludge (WAS) carry
  `watr:Fluid-Sludge`.
- Clarified effluent carries `s223:Fluid-Water`.

Because all three share `s223:Constituent-H2O`, every connection validates
cleanly. Validation checks `SystemProcessCoverageShape` across `:a2oTrain`:
aeration, solid-liquid separation (via `:clarifier`'s settling), nitrification,
denitrification, EBPR, and recirculation (via the nested recycle systems) are
all covered, so the train validates with zero warnings or violations.

## Swing Zones: Commissioned Roles vs. Live Readings

Many BNR plants include a **swing zone** fitted with diffusers that can be run
either aerated (aerobic) or unaerated (anoxic) depending on season or load.

Model the swing zone as a `watr:AerationBasin` carrying **both** commissioned
roles, and model its current dissolved oxygen concentration as an observed
property on a `watr:OxygenMeter`:

```turtle
:swing_zone a watr:AerationBasin ;
    rdfs:label "Swing Zone" ;
    s223:hasRole watr:Role-Aerobic, watr:Role-Anoxic ;
    watr:hasProcess watr:Process-Aeration, watr:Process-Denitrification ;
    watr:hasTreatmentObjective watr:TreatmentObjective-NitrogenRemoval ;
    s223:contains :do_meter ;
    s223:hasProperty :dissolved_oxygen .

:do_meter a watr:OxygenMeter ;
    s223:hasObservationLocation :swing_zone ;
    s223:observes :dissolved_oxygen .

:dissolved_oxygen a s223:QuantifiableObservableProperty ;
    s223:ofMedium s223:Fluid-Water ;
    s223:ofSubstance watr:Constituent-DissolvedOxygen ;
    qudt:hasQuantityKind quantitykind:MassConcentration ;
    qudt:hasUnit unit:MilliGM-PER-L ;
    s223:hasValue 2.0 .
```

See {download}`swing-zone-dissolved-oxygen.ttl <../../examples/swing-zone-dissolved-oxygen.ttl>`.

## Multiple Functional Regions in One Undivided Basin

When an upstream anoxic zone and a downstream aerobic zone share **one physical
basin** without being separate tanks, model each zone as a
`watr:EquipmentRegion` contained inside the basin:

```turtle
:basin a watr:Reactor ;
    rdfs:label "Biological treatment basin" ;
    s223:hasRole watr:Role-Secondary ;
    watr:hasProcess watr:Process-Aeration, watr:Process-Mixing,
                    watr:Process-Nitrification, watr:Process-Denitrification ;
    s223:contains :upstreamRegion, :downstreamRegion ;
    s223:cnx :inlet, :outlet .

:upstreamRegion a watr:EquipmentRegion ;
    rdfs:label "Upstream anoxic region" ;
    s223:hasRole watr:Role-Anoxic ;
    watr:hasProcess watr:Process-Denitrification ;
    s223:contains :mixer, :upstreamSensor ;
    s223:hasProperty :upstreamDO ;
    s223:cnx :upstreamInlet, :upstreamOutlet .

:downstreamRegion a watr:EquipmentRegion ;
    rdfs:label "Downstream aerobic region" ;
    s223:hasRole watr:Role-Aerobic ;
    watr:hasProcess watr:Process-Nitrification ;
    s223:contains :aerationAssembly, :downstreamSensor ;
    s223:hasProperty :downstreamDO ;
    s223:cnx :downstreamInlet, :downstreamOutlet .
```

Key details of the region pattern:
- The outermost region ports (`:upstreamInlet`, `:downstreamOutlet`) map to the
  enclosing basin's ports via `s223:mapsTo`.
- An internal `s223:Connection` (`:interRegionFlow`) joins `:upstreamOutlet` to
  `:downstreamInlet` to record the intended flow order without claiming plug
  flow or physical partition walls.
- Probes observe each region directly (`s223:hasObservationLocation
  :upstreamRegion`).
- If `:basin` is a member of an `s223:System`, `SystemProcessCoverageShape`
  automatically inspects `:upstreamRegion` and `:downstreamRegion` (and their
  contained mixer/aeration hardware) when checking compound-process coverage.

See {download}`single-basin-regions.ttl <../../examples/single-basin-regions.ttl>`
for the complete validated model.
