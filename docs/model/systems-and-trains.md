# Systems and Treatment Trains

Some treatment processes are not performed by any single machine. A backwash
pump only moves water, a tank only holds it, and a valve only throttles
flow—together, the assembly performs **backwashing**. Similarly, an
anaerobic-anoxic-oxic (A2/O) nutrient removal train achieves simultaneous
nitrogen and phosphorus removal across several basins, a clarifier, and two
recycle loops.

WaTr models these functional groupings with **`s223:System`** and
**`s223:hasMember`**.

## Grouping Equipment into a System

A system is a logical collection of equipment (and optionally nested
subsystems) that work together for a purpose. Both `watr:hasProcess` and
`watr:hasTreatmentObjective` may be asserted on an `s223:System` just as they
are on `s223:Equipment`:

```turtle
@prefix : <urn:example/backwash#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:backwashSystem a s223:System ;
    rdfs:label "Filter backwash system" ;
    s223:hasMember :backwashPump, :backwashTank, :backwashValve ;
    watr:hasProcess watr:Process-Backwashing .
```

State each process at the level where it actually happens:
- Individual machines state what *they* do (or inherit it from their equipment
  class).
- An `s223:System` states processes performed by the *collection*.

Notice also how WaTr handles **treatment stages** (primary, secondary,
tertiary): WaTr currently has no separate `Stage` class. Tag individual units with
`s223:hasRole` (`watr:Role-Primary`, `watr:Role-Secondary`,
`watr:Role-Tertiary`), and if you want an explicit grouping of all equipment
serving a stage, create an `s223:System` with `s223:hasMember` and give the
system that role.

## Compound Treatment Processes

Multi-step biological processes—such as `Process-ActivatedSludge`,
`Process-AO`, `Process-MLE`, `Process-A2O`, `Process-UCT`, and the four- and
five-stage Bardenpho configurations—are **compound processes**.

In the ontology, a compound process declares its expected constituent steps
with **`watr:includesProcess`**:

```turtle
watr:Process-ActivatedSludge
    watr:includesProcess watr:Process-Aeration,
                         watr:Process-SolidLiquidSeparation .

watr:Process-A2O
    rdfs:subClassOf watr:Process-ActivatedSludge ;
    watr:includesProcess watr:Process-Nitrification,
                         watr:Process-Denitrification,
                         watr:Process-EnhancedBiologicalPhosphorusRemoval,
                         watr:Process-Recirculation .
```

Notice the distinction between `rdfs:subClassOf` and `watr:includesProcess`:
- `Process-A2O` **is a kind of** `Process-ActivatedSludge` (`rdfs:subClassOf`),
  so it inherits activated sludge's steps (aeration and solid-liquid
  separation) and its organics-removal objective.
- `Process-A2O` **comprises** nitrification, denitrification, EBPR, and
  recirculation (`watr:includesProcess`)—it is *not* a subclass of them.

A step can name a whole process family. `Process-SolidLiquidSeparation` is
satisfied by gravity settling in a clarifier, by microfiltration or
ultrafiltration in a membrane bioreactor, by dissolved air flotation, or by
centrifugation. Reverse osmosis is *not* a solid-liquid separation, so it does
not satisfy that step.

## Modeling a Multi-Unit Treatment Train

When modeling a treatment train, put the compound process on the train system
and the individual activities on its members (and nested subsystems):

```turtle
@prefix : <urn:example/a2o-summary#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:a2oTrain a s223:System ;
    rdfs:label "A2/O treatment train" ;
    s223:hasMember :anaerobicZone, :anoxicZone, :aerobicZone,
                   :finalClarifier, :rasSystem ;
    watr:hasProcess watr:Process-A2O .

:anaerobicZone a watr:MixingBasin ;
    s223:hasRole watr:Role-Anaerobic ;
    watr:hasProcess watr:Process-EnhancedBiologicalPhosphorusRemoval .

:anoxicZone a watr:MixingBasin ;
    s223:hasRole watr:Role-Anoxic ;
    watr:hasProcess watr:Process-Denitrification .

:aerobicZone a watr:AerationBasin ;
    s223:hasRole watr:Role-Aerobic ;
    watr:hasProcess watr:Process-Nitrification .

:finalClarifier a watr:Clarifier ;
    s223:hasRole watr:Role-Secondary .

:rasSystem a s223:System ;
    rdfs:label "Return activated sludge assembly" ;
    s223:hasMember :rasPump, :rasValve ;
    watr:hasProcess watr:Process-Recirculation .
```

Here is how inference fills in the rest:
- From their equipment classes, `:anaerobicZone` and `:anoxicZone` receive
  `Process-Mixing`, `:aerobicZone` receives `Process-Aeration`, and
  `:finalClarifier` receives `Process-Settling` and
  `TreatmentObjective-Clarification`.
- From `watr:achievesTreatmentObjective`, `:a2oTrain` receives nitrogen
  removal, phosphorus removal, and (through `Process-ActivatedSludge`) organics
  removal.
- Recirculation sits on the nested `:rasSystem` rather than on `:rasPump`
  alone, because a pump only pumps.

*(An integrated single-vessel unit such as a `watr:SequencingBatchReactor` can
carry `Process-ActivatedSludge` directly on the equipment itself.)*

## Checking That a Train Covers Its Steps

When an `s223:System` claims a compound process, WaTr checks whether every
`watr:includesProcess` step is actually performed somewhere inside that
system—either by the system itself, a direct member, a nested subsystem member,
or equipment (including `watr:EquipmentRegion`s) contained inside any member.

If a step is missing—for example, you model an A2/O train before adding its
recycle system—validation emits a **`sh:Warning`** naming the uncovered step
(such as `watr:Process-Recirculation`). Making this a warning rather than a
hard violation lets you draft partial plant models incrementally while still
flagging gaps during review.

For a complete, piped A2/O train example, see
[Biological Nutrient Removal Trains](../patterns/biological-trains.md) and
{download}`a2o-train.ttl <../../examples/a2o-train.ttl>`.
