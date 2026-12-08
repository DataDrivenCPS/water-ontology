# Treatment Function: Type, Process, Objective, and Role

Knowing that a plant has a tank or a membrane is rarely enough for analytics or
process engineering. You also want to ask: *Which units disinfect? Which units
settle solids? Which clarifier is primary vs. secondary? Which equipment targets
nitrogen or arsenic?*

WaTr answers these questions by describing treatment equipment along **four
independent axes**:

1. **Equipment type (`rdf:type`)** — what the physical unit *is* (e.g.
   `watr:Clarifier`, `watr:ReverseOsmosisMembrane`, `watr:AerationBasin`).
2. **Process (`watr:hasProcess`)** — the physical, chemical, or biological
   *activity* it performs (e.g. `watr:Process-Settling`,
   `watr:Process-Chlorination`, `watr:Process-ReverseOsmosis`).
3. **Treatment objective (`watr:hasTreatmentObjective`)** — the intended *change*
   to the stream (e.g. `watr:TreatmentObjective-Clarification`,
   `watr:TreatmentObjective-Disinfection`,
   `watr:TreatmentObjective-Desalination`).
4. **Role (`s223:hasRole`)** — where or how the unit is *commissioned* in a
   specific plant (e.g. `watr:Role-Primary`, `watr:Role-Secondary`,
   `watr:Role-Aerobic`).

The first three describe the equipment's design function; the fourth describes
its position in a particular installation.

```turtle
@prefix : <urn:example/clarifier-axes#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:primaryClarifier a watr:Clarifier ;
    watr:hasProcess watr:Process-Settling ;
    watr:hasTreatmentObjective watr:TreatmentObjective-Clarification ;
    s223:hasRole watr:Role-Primary .
```

*(The snippets on this page focus on treatment function and omit connection
points for brevity; a complete validated clarifier also needs its water and
sludge outlets—see [Tanks, Reactors, and Clarifiers](../patterns/tanks-and-clarifiers.md).)*

## Why Separate Process from Treatment Objective?

Because neither one determines the other:

- **One process serves multiple objectives.** Gravity settling clarifies
  effluent in a clarifier and thickens sludge in a gravity thickener:

```turtle
:primaryClarifier a watr:Clarifier ;
    watr:hasProcess watr:Process-Settling ;
    watr:hasTreatmentObjective watr:TreatmentObjective-Clarification .

:sludgeThickener a watr:GravityThickener ;
    watr:hasProcess watr:Process-Settling ;
    watr:hasTreatmentObjective watr:TreatmentObjective-Thickening .
```

- **One objective is reached by multiple processes.** Chlorination and UV
  irradiation both disinfect:

```turtle
:chlorineContactor a watr:ChlorinationUnit ;
    watr:hasProcess watr:Process-Chlorination ;
    watr:hasTreatmentObjective watr:TreatmentObjective-Disinfection .

:uvUnit a watr:UltravioletLightUnit ;
    watr:hasProcess watr:Process-UVIrradiation ;
    watr:hasTreatmentObjective watr:TreatmentObjective-Disinfection .
```

Keeping `watr:Process-*` and `watr:TreatmentObjective-*` as separate
vocabularies lets a query find every disinfection unit regardless of
technology, or every settling tank regardless of whether it clarifies water or
thickens sludge.

Both relations state **design intent**. Neither certifies measured removal
efficiency or permit compliance. Also, any equipment or system that states a
`watr:hasTreatmentObjective` must also have at least one `watr:hasProcess`
describing how it achieves that objective.

## What Inference Supplies Automatically

In practice, you do **not** have to type out obvious facts on every unit. WaTr
automatically infers treatment function in two ways (when you run SHACL-AF
inference—see [Inference and Validation](../lifecycle/inference-and-validation.md)):

1. **Class defaults:** When an equipment class always performs a process or
   serves an objective, WaTr supplies it automatically. For example, declaring
   `:sludgeThickener a watr:GravityThickener` automatically infers
   `watr:Process-Settling` and `watr:TreatmentObjective-Thickening`.
2. **Process-to-objective implications (`watr:achievesTreatmentObjective`):**
   When a process always achieves the same objective wherever it is performed,
   inference adds that objective automatically:
   - `Process-Chlorination` implies `TreatmentObjective-Disinfection`
   - `Process-Denitrification` implies `TreatmentObjective-NitrogenRemoval`
   - `Process-Nitrification` implies `TreatmentObjective-AmmoniaControl` (not
     nitrogen removal, because nitrification converts ammonia to nitrate and
     leaves nitrogen in the water)
   - `Process-Backwashing` and `Process-AirScouring` imply
     `TreatmentObjective-EquipmentCleaning`
   - `Process-Separation` (and all its subclasses, including filtration and
     membrane processes) implies broad `TreatmentObjective-ConstituentRemoval`

Where an objective depends on the plant, inference leaves it unset so you can
state the specific intent yourself. For example, a
`watr:ReverseOsmosisMembrane` automatically gets `Process-ReverseOsmosis` and
broad `TreatmentObjective-ConstituentRemoval`, while you state whether this
installation uses it for `TreatmentObjective-Desalination`, PFAS removal, or
`TreatmentObjective-ResourceRecovery`. Likewise, generic UV irradiation and
ozonation do not automatically imply disinfection because they also drive
photolysis and advanced oxidation.

### Adding Extra Processes

Class requirements mean *"performs at least this"*, never *"performs only
this"*. Real equipment often performs multiple activities—for instance, a
moving-bed bioreactor performs both biofiltration and aeration, and a membrane
performs both reverse osmosis and periodic cleaning:

```turtle
:mbbr a watr:MovingBedBioreactor ;
    watr:hasProcess watr:Process-Biofiltration, watr:Process-Aeration .

:roSkid a watr:ReverseOsmosisMembrane ;
    watr:hasProcess watr:Process-ReverseOsmosis, watr:Process-Cleaning ;
    watr:hasTreatmentObjective watr:TreatmentObjective-Desalination .
```

And if you use an abstract parent class such as `watr:Thickener` or
`watr:DisinfectionUnit`, or a multi-option class like `watr:MembraneBioreactor`
(which can use microfiltration or ultrafiltration), state the concrete process
explicitly because inference cannot guess which mechanism was installed.

See the [Processes and Treatment Objectives Map](../reference/process_objective_map.md)
for the complete trees and every automatic process-to-objective link.

## Targeting Specific Constituents

Constituent-removal objectives (beneath `watr:TreatmentObjective-ConstituentRemoval`)
are linked to the stream constituent they target via `watr:targetsConstituent`:

- `TreatmentObjective-SuspendedSolidsRemoval` (including `Clarification` and
  `TurbidityRemoval`) targets `Constituent-SuspendedSolids`.
- `TreatmentObjective-DissolvedSolidsRemoval` (including `Desalination`,
  `Softening`, `ArsenicRemoval`, `SilicaRemoval`, `SulfateRemoval`) targets
  dissolved species.
- `TreatmentObjective-NutrientRemoval` targets nitrogen and phosphorus, while
  `NitrogenRemoval` narrows that to `Constituent-Nitrogen` and
  `PhosphorusRemoval` to `Constituent-Phosphorus`.

This lets you query a plant by the **contaminant in the water** (e.g., "which
units remove arsenic or lead?") without having to memorize objective class
names. See {download}`arsenic-lead-removal.ttl <../../examples/arsenic-lead-removal.ttl>`
and {download}`solids-removal-objectives.ttl <../../examples/solids-removal-objectives.ttl>`.

You can also define a **local objective or local process instance** in your
plant model when the built-in vocabulary does not yet cover a specific
contaminant or activity—give it an `rdfs:label` and `rdfs:comment`, and (for a
constituent-removal objective) attach `watr:targetsConstituent`:

```turtle
:selenium a s223:Medium-Constituent ;
    rdfs:label "Selenium" .

:removeSelenium a watr:TreatmentObjective-ConstituentRemoval ;
    rdfs:label "Selenium removal" ;
    rdfs:comment "Removal of selenium from mine drainage." ;
    watr:targetsConstituent :selenium .
```

See [Versioning and Extending WaTr](../lifecycle/versioning-and-extending.md)
for details.

## Roles: Stages, Regimes, and Commissioning

A **role** (`s223:hasRole`) records where or how an entity is commissioned in a
particular plant. Roles are not inferred from equipment class, process, or
sensor readings—state them explicitly on each unit.

WaTr groups roles into four families:

| Family | Examples | Typical bearer |
| --- | --- | --- |
| **Treatment stage** | `watr:Role-Pretreatment`, `watr:Role-Primary`, `watr:Role-Secondary`, `watr:Role-Tertiary`, `watr:Role-Posttreatment` | Equipment, systems |
| **Biological regime** | `watr:Role-Aerobic`, `watr:Role-Anoxic`, `watr:Role-Anaerobic` | Biological basins, equipment regions |
| **Operational purpose** | `watr:Role-Storage`, `watr:Role-Equalization`, `watr:Role-Detention`, `watr:Role-Retention` | Tanks, basins |
| **Connection point** | `watr:Role-Drain`, `watr:Role-Overflow`, `watr:Role-Feed`, `watr:Role-Permeate`, `watr:Role-MakeUp` | Connection points |

*(Note: `watr:Role-Primary` and `watr:Role-Secondary` mean primary and
secondary water treatment stages—distinct from S223's hydronic loop roles.)*

Two biological basin classes require a regime role so zones in a treatment
train can be told apart:
- `watr:AerationBasin` requires `watr:Role-Aerobic` or `watr:Role-Anoxic`
  (an unaerated swing zone fitted with diffusers is still an `AerationBasin`).
- `watr:MixingBasin` requires `watr:Role-Anoxic` or `watr:Role-Anaerobic`.

### Commissioned Role vs. Momentary Operating State

Roles describe **how a unit is commissioned to operate**, not what its sensors
read at a given minute. A swing zone designed to switch between aerobic and
anoxic operation carries **both** roles permanently, while its current dissolved
oxygen level is modeled as an observable property read by a meter:

```turtle
:swingZone a watr:AerationBasin ;
    s223:hasRole watr:Role-Aerobic, watr:Role-Anoxic ;
    watr:hasProcess watr:Process-Aeration, watr:Process-Denitrification ;
    watr:hasTreatmentObjective watr:TreatmentObjective-NitrogenRemoval .

:doMeter a watr:OxygenMeter ;
    s223:hasObservationLocation :swingZone ;
    s223:observes :dissolvedOxygen .
```

See {download}`swing-zone-dissolved-oxygen.ttl <../../examples/swing-zone-dissolved-oxygen.ttl>`.

## Functional Regions Inside One Basin

Sometimes a single physical basin performs different treatment activities in
different zones—for example, an undivided biological basin with an upstream
anoxic zone and a downstream aerated zone—without being separate pieces of
equipment.

Model each functional zone as a **`watr:EquipmentRegion`** contained inside the
parent vessel via `s223:contains`:

- Each `EquipmentRegion` has **exactly one** direct parent equipment via
  `s223:contains`, at least one `watr:hasProcess`, and at least one
  `s223:hasConnectionPoint` representing its internal flow boundary.
- Outer region ports map to the parent basin's ports with `s223:mapsTo`, and an
  internal `s223:Connection` links the upstream region to the downstream
  region.
- Sensors can observe each region directly with `s223:hasObservationLocation`,
  and each region can contain its own hardware (mixers, diffusers).

Unlike `s223:PhysicalSpace` (which models buildings and rooms), an
`EquipmentRegion` is a functional portion of process equipment. See
[Biological Nutrient Removal Trains](../patterns/biological-trains.md) and
{download}`single-basin-regions.ttl <../../examples/single-basin-regions.ttl>`
for a full walkthrough.

## Repurposing Physical Equipment

When an existing vessel is permanently converted to a new use—say, a former
chlorine contact tank converted to finished-water storage—keep the same
instance URI so historical links stay intact, replace its `rdf:type` with the
new equipment class, and update its processes, objectives, and roles. Leaving
the old class on the instance would cause inference to keep supplying the old
class's processes and objectives.
