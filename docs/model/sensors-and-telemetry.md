# Sensors, Properties, and Telemetry

A treatment plant graph becomes operational when it connects physical
equipment to the **nameplate ratings**, **sensor measurements**, **control
commands**, and **SCADA/historian data streams** that describe how the plant
runs.

In WaTr (via ASHRAE 223P), all of these are represented as **Properties**
(`s223:Property`) attached to equipment, connection points, pipes, or systems.

## Kinds of Properties

A `Property` represents a single characteristic or data point—such as a pump's
rated flow, a basin's dissolved oxygen reading, or a valve's position command.
Unlike ontologies that model abstract ambient phenomena, a 223P/WaTr property
represents a **concrete attribute or point** belonging to a specific entity (and
when observed, tied to a specific sensor).

Properties are organized along two dimensions: **value type** (numeric vs.
enumerated) and **interactivity** (static, observable, or actuatable):

| Class | Meaning | Example |
| --- | --- | --- |
| `s223:QuantifiableProperty` | Fixed numeric characteristic (datasheet/nameplate) | Lamp wavelength (`250 nm`), tank rated volume, operating limit |
| `s223:QuantifiableObservableProperty` | Numeric quantity read by a sensor | Dissolved oxygen (`mg/L`), turbidity (`NTU`), effluent flow rate |
| `s223:QuantifiableActuatableProperty` | Numeric setpoint or command written by controls | Pump VFD speed command (`%`), chemical dosing setpoint |
| `s223:EnumerableProperty` | Fixed or categorical attribute from an `EnumerationKind` | Equipment mode or categorical rating |
| `s223:EnumerableObservableProperty` | Discrete status observed from the plant | Pump run status (`On`/`Off`), fault alarm |
| `s223:EnumerableActuatableProperty` | Discrete command written by controls | Start/stop command |

## Units, Quantity Kinds, and Aspects

Numeric (`Quantifiable*`) properties use **QUDT** to declare what kind of
quantity is being described (`qudt:hasQuantityKind`) and in what unit
(`qudt:hasUnit`). Fixed nameplate values carry `s223:hasValue`:

```turtle
@prefix : <urn:example/nameplate#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix quantitykind: <http://qudt.org/vocab/quantitykind/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:feedPump a watr:Pump ;
    rdfs:label "Feed pump #1" ;
    s223:hasProperty :ratedFlow .

:ratedFlow a s223:QuantifiableProperty ;
    rdfs:label "Rated flow" ;
    qudt:hasQuantityKind quantitykind:VolumeFlowRate ;
    qudt:hasUnit unit:L-PER-SEC ;
    s223:hasAspect s223:Aspect-Nominal ;
    s223:hasValue 25.0 .
```

**Aspects (`s223:hasAspect`)** add context to a property using any
`s223:EnumerationKind`. In the example above, `s223:Aspect-Nominal` states that
`25.0 L/s` is the pump's nominal rating rather than an instantaneous reading or
a limit. Other common aspects include `s223:Aspect-HighLimit`,
`s223:Aspect-LowLimit`, `s223:Aspect-Setpoint`, and WaTr's data-processing
aspects (covered in [Data Quality and Processed Data](data-quality.md)).

## Modeling a Sensor

A sensor in WaTr is a piece of equipment (a subclass of `s223:Sensor`) that
relates to two things:

- **`s223:observes`** points to the `ObservableProperty` it produces.
- **`s223:hasObservationLocation`** points to the `Connectable` or
  `ConnectionPoint` where the measurement is physically taken (a basin, an
  `EquipmentRegion`, a pipe's connection point, etc.).

Here is a simple temperature sensor monitoring a tank's effluent port:

```turtle
@prefix : <urn:example/temp-sensor#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix quantitykind: <http://qudt.org/vocab/quantitykind/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:effluentPort a s223:OutletConnectionPoint ;
    rdfs:label "Effluent outlet" ;
    s223:hasMedium s223:Fluid-Water ;
    s223:hasProperty :effluentTemp .

:tempSensor a watr:TemperatureSensor ;
    rdfs:label "Effluent temperature transmitter" ;
    s223:hasObservationLocation :effluentPort ;
    s223:observes :effluentTemp .

:effluentTemp a s223:QuantifiableObservableProperty ;
    rdfs:label "Effluent water temperature" ;
    qudt:hasQuantityKind quantitykind:Temperature ;
    qudt:hasUnit unit:DEG_C .
```

Notice that an `ObservableProperty` should always be observed by a sensor—S223
warns if an `ObservableProperty` has no observing sensor. Fixed datasheet values
(such as the UV lamp wavelength in
[Equipment, Connections, and Composition](equipment-and-connections.md)) should
be typed `s223:QuantifiableProperty`, not `ObservableProperty`.

## Water-Quality and Concentration Sensors

Water treatment relies heavily on measuring specific constituents inside a
stream (dissolved oxygen, total organic carbon, chlorine residual, pH,
turbidity). For these properties, add:

- **`s223:ofMedium`** — the medium being sampled (e.g., `s223:Fluid-Water` or
  `watr:Sludge-MixedLiquor`), and
- **`s223:ofSubstance`** — the specific constituent being measured (e.g.,
  `watr:Constituent-DissolvedOxygen`, `watr:Constituent-Organics`).

```turtle
@prefix : <urn:example/do-sensor#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix quantitykind: <http://qudt.org/vocab/quantitykind/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:aerobicBasin a watr:AerationBasin ;
    rdfs:label "Aerobic basin" ;
    s223:hasRole watr:Role-Aerobic ;
    s223:contains :doProbe ;
    s223:hasProperty :dissolvedOxygen .

:doProbe a watr:OxygenMeter ;
    rdfs:label "Dissolved oxygen probe" ;
    s223:hasObservationLocation :aerobicBasin ;
    s223:observes :dissolvedOxygen .

:dissolvedOxygen a s223:QuantifiableObservableProperty ;
    rdfs:label "Basin dissolved oxygen concentration" ;
    s223:ofMedium watr:Sludge-MixedLiquor ;
    s223:ofSubstance watr:Constituent-DissolvedOxygen ;
    qudt:hasQuantityKind quantitykind:MassConcentration ;
    qudt:hasUnit unit:MilliGM-PER-L .
```

WaTr provides specialized sensor classes for common water instrumentation,
including `watr:FlowSensor`, `watr:PressureSensor`, `watr:TemperatureSensor`,
`watr:LevelSensor`, `watr:ConcentrationSensor`, `watr:OxygenMeter`,
`watr:OxygenDemandSensor`, `watr:pHSensor`, `watr:ConductivitySensor`,
`watr:TurbidityMeter`, and `watr:TotalOrganicCompoundConcentrationSensor`. See
the [Equipment Classes reference](../reference/equipment_documentation.md) for
the full list.

For complete validated sensor models, see
{download}`swing-zone-dissolved-oxygen.ttl <../../examples/swing-zone-dissolved-oxygen.ttl>`,
{download}`aggregation-organics-sensor.ttl <../../examples/aggregation-organics-sensor.ttl>`,
and {download}`single-basin-regions.ttl <../../examples/single-basin-regions.ttl>`.

## Linking Properties to SCADA and Historians

A WaTr graph does not store live time-series rows. Instead, a `Property` points
to its external data source—a SCADA tag, OPC-UA node, BACnet object, or
time-series database column—using **`s223:hasExternalReference`**.

Because `s223:ExternalReference` is an abstract class in ASHRAE 223P, you
either use a protocol-specific subclass (such as `s223:BACnetExternalReference`)
or define a lightweight local subclass for your plant's historian or SCADA
system:

```turtle
@prefix : <urn:example/scada-link#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .

:HistorianReference a rdfs:Class ;
    rdfs:subClassOf s223:ExternalReference ;
    rdfs:label "Plant historian reference" .

:effluentTemp s223:hasExternalReference [
    a :HistorianReference ;
    rdfs:label "SCADA tag TIT_204_PV" ;
    :historianTag "PLANT1.EFF.TIT_204_PV" ;
] .
```

```{note}
In ASHRAE 223P, a `Property` **cannot carry both `s223:hasExternalReference`
and `s223:hasValue`**. Use `s223:hasValue` for static/nameplate values (or
single-snapshot examples), and `s223:hasExternalReference` for live or
historical time-series streams.
```

## Actuators, Controllers, and Function Blocks

For control loops, WaTr reuses ASHRAE 223P's automation constructs:

- **`s223:Actuator`** models a physical actuating device (such as a valve
  actuator) linked to the equipment it operates via `s223:actuates`.
- **`s223:Controller`** (and `watr:VFD` for variable-frequency drives) models
  control hardware that executes control logic (`s223:executes`).
- **`s223:FunctionBlock`** models a transfer or transformation of information
  between input properties (`s223:hasInput`) and output properties
  (`s223:hasOutput`) without encoding the control algorithm itself inside RDF.
