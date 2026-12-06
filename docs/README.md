(landing-page)=
# Water Treatment (WaTr) Ontology

**WaTr** (Water Treatment Ontology) is an open-source semantic metadata schema
for describing water and wastewater treatment plants—their **equipment**,
**piping and flow topology**, **treatment processes and objectives**, **water
streams and constituents**, and **sensors and telemetry**.

## Why WaTr?

Information about how a water treatment plant is built and operated is usually
scattered across incompatible sources:

- **Piping and Instrumentation Diagrams (P&IDs)** show physical equipment,
  piping connectivity, valves, and where instruments sit—usually as static PDFs
  or CAD drawings.
- **Process Flow Diagrams (PFDs)** describe high-level treatment stages, design
  flow rates, reactor volumes, and stream compositions.
- **SCADA systems and data historians** expose real-time and historical time
  series, often behind plant-specific tag names like `FIT_204_PV` or
  `CL2_EFF_AI` that carry no machine-readable meaning.

WaTr brings these views together into a single, standardized RDF graph. With a
WaTr model, an analytics, fault-detection, or supervisory-control application
can query the plant by *meaning*—for example, "find every dissolved oxygen
sensor in an aerobic zone", "trace the flow from the primary clarifier to
disinfection", or "list every unit targeting nitrogen removal"—without
hard-coding plant-specific tag names.

## Built on ASHRAE 223P and QUDT

WaTr does not reinvent mechanical topology or units of measure from scratch. It
extends two established standards:

- **[ASHRAE Standard 223P](https://docs.open223.info/)** provides the core
  graph structure for equipment, connection points, pipes/channels, systems,
  sensors, properties, external data references, and SHACL validation.
- **[QUDT](https://qudt.org/)** provides standardized quantity kinds (such as
  `MassConcentration`, `Temperature`, `VolumeFlowRate`) and engineering units
  (`MilliGM-PER-L`, `DEG_C`, `L-PER-SEC`).

WaTr adds the water-treatment vocabulary on top: treatment equipment classes,
aqueous media and sludge, stream constituents, treatment processes and
objectives, installation roles, and data-quality metadata.

![WaTr extends ASHRAE 223P](images/223-extension.png)

## A First Taste

Here is a minimal WaTr model of a feed pump sending water through a pipe into a
clarifier:

```turtle
@prefix : <urn:example/minimal-plant#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:feedPump a watr:Pump ;
    rdfs:label "Feed pump" ;
    s223:cnx :pumpIn, :pumpOut .

:pumpIn a s223:InletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water .

:pumpOut a s223:OutletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water ;
    s223:cnx :feedPipe .

:feedPipe a s223:Pipe ;
    rdfs:label "Clarifier feed pipe" ;
    s223:hasMedium s223:Fluid-Water .

:primaryClarifier a watr:Clarifier ;
    rdfs:label "Primary clarifier" ;
    s223:hasRole watr:Role-Primary ;
    s223:cnx :clarifierIn, :clarifierOverflow, :clarifierUnderflow .

:clarifierIn a s223:InletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water ;
    s223:cnx :feedPipe .

:clarifierOverflow a s223:OutletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water .

:clarifierUnderflow a s223:OutletConnectionPoint ;
    s223:hasMedium watr:Fluid-Sludge .
```

Even in this small snippet, WaTr captures three things at once:
1. **Topology:** water flows from `:feedPump` through `:feedPipe` into
   `:primaryClarifier`, leaving as clarified water and sludge.
2. **Treatment function:** because `:primaryClarifier` is a `watr:Clarifier`,
   WaTr inference automatically knows it performs `watr:Process-Settling` to
   achieve `watr:TreatmentObjective-Clarification`, while `s223:hasRole`
   records that it serves the primary stage (`watr:Role-Primary`).
3. **Validation:** SHACL rules verify that the pump has fluid ports, the
   clarifier has separate water and sludge outlets, and the media connected
   across the pipe are compatible.

## How This Documentation Is Organized

- **WaTr Data Model** introduces the core concepts in order—from basic
  equipment and pipes up through media composition, treatment function,
  multi-unit systems, sensors, and data quality.
- **Working with WaTr Models** covers the practical lifecycle: creating a model
  in Python, running SHACL inference and validation, writing SPARQL queries,
  and extending WaTr with plant-specific terms.
- **Modeling Patterns & Applications** walks through complete, validated models
  of common treatment units and full trains (clarifiers, air-scoured filters,
  RO membranes, A2/O biological nutrient removal, thermal desalination, and
  flow-graph sensor placement).
- **Reference** lists every class, relation, process, objective, substance,
  enumeration, and BuildingMOTIF template generated directly from the ontology
  source.

```{tableofcontents}
```
