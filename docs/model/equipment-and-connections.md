# Equipment, Connections, and Composition

The backbone of any WaTr model is the physical equipment in a plant and how
fluids flow between units. WaTr inherits this topology model directly from
[ASHRAE 223P](https://docs.open223.info/explanation/223_overview.html).

## The Three Topology Building Blocks

Instead of drawing a single bare arrow from a pump to a tank, WaTr breaks a
connection into three explicit concepts:

- **Connectable** (`s223:Connectable`): anything that can be connected in a
  flow network—most commonly `s223:Equipment` (pumps, tanks, filters, valves)
  and `s223:Junction` (tees, headers, manifolds).
- **ConnectionPoint** (`s223:ConnectionPoint`): a port on a piece of equipment
  where a stream enters or leaves. Connection points carry a **direction**
  (`InletConnectionPoint`, `OutletConnectionPoint`, or
  `BidirectionalConnectionPoint`) and a **medium** (`s223:hasMedium`).
- **Connection** (`s223:Connection`): the physical conduit that conveys a
  medium between connection points, such as an `s223:Pipe` or an open channel.

Why model ports and pipes explicitly instead of a direct `pump -> feeds -> tank`
edge? Because in water treatment, a single unit often has **multiple streams
carrying different media**—a clarifier takes water in and sends clarified water
out one port and sludge out another; an RO unit splits seawater into freshwater
permeate and brine concentrate; a rapid sand filter has separate service,
backwash, and air-scour ports. Connection points let you attach sensors,
media, and roles to the exact port where they belong.

## Starting Simple: Pump to Tank

Here is the smallest connected topology: a pump sending water through a pipe
into a storage tank.

```turtle
@prefix : <urn:example/pump-to-tank#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:pump1 a watr:Pump ;
    rdfs:label "Transfer pump" ;
    s223:cnx :pump1In, :pump1Out .

:pump1In a s223:InletConnectionPoint ;
    rdfs:label "Pump suction" ;
    s223:hasMedium s223:Fluid-Water .

:pump1Out a s223:OutletConnectionPoint ;
    rdfs:label "Pump discharge" ;
    s223:hasMedium s223:Fluid-Water ;
    s223:cnx :transferPipe .

:transferPipe a s223:Pipe ;
    rdfs:label "Transfer line" ;
    s223:hasMedium s223:Fluid-Water .

:tank1 a watr:Tank ;
    rdfs:label "Storage tank" ;
    s223:cnx :tank1In, :tank1Out .

:tank1In a s223:InletConnectionPoint ;
    rdfs:label "Tank inlet" ;
    s223:hasMedium s223:Fluid-Water ;
    s223:cnx :transferPipe .

:tank1Out a s223:OutletConnectionPoint ;
    rdfs:label "Tank outlet" ;
    s223:hasMedium s223:Fluid-Water .
```

Notice `s223:cnx`. ASHRAE 223P defines many specific topological predicates
(`s223:hasConnectionPoint`, `s223:isConnectionPointOf`, `s223:connectsThrough`,
`s223:connectsFrom`, `s223:connectsTo`, `s223:connectsAt`). You can write the
specific predicates if you prefer, **or** simply link equipment, ports, and
pipes with `s223:cnx` and let inference derive every directional relation from
the `InletConnectionPoint` / `OutletConnectionPoint` types.

After inference, `:transferPipe` automatically gains:

```turtle
:transferPipe s223:connectsFrom :pump1 ;
              s223:connectsTo :tank1 ;
              s223:connectsAt :pump1Out, :tank1In .
```

That makes downstream queries simple—you can trace flow from equipment to
equipment without walking through connection points by hand.

## Bidirectional Ports and Port Roles

Not every port flows in only one direction. A storage tank filled and emptied
through a single pipe uses an `s223:BidirectionalConnectionPoint`:

```turtle
:storageTank a watr:Tank ;
    rdfs:label "Finished water storage tank" ;
    s223:cnx :fillDrawPort .

:fillDrawPort a s223:BidirectionalConnectionPoint ;
    rdfs:label "Shared fill and draw nozzle" ;
    s223:hasMedium s223:Fluid-Water .
```

See {download}`storage-tank-bidirectional.ttl <../../examples/storage-tank-bidirectional.ttl>`
for the complete validated file.

When a piece of equipment has auxiliary ports—drains, overflows, or recycle
lines—mark them with `s223:hasRole` so queries and validators can distinguish
them from the main process outlet:

- `watr:Role-Drain` and `watr:Role-Overflow` on tanks (must be fluid outlets; a
  drain does *not* satisfy a reactor's required process outlet).
- `s223:Role-Recirculating` and `s223:Role-Return` on reactors (must be fluid
  outlets when present).
- `watr:Role-Feed`, `watr:Role-Permeate`, and `watr:Role-MakeUp` for naming
  process streams on ports.

See {download}`reactor-with-recirculation.ttl <../../examples/reactor-with-recirculation.ttl>`
and [Tanks, Reactors, and Clarifiers](../patterns/tanks-and-clarifiers.md) for
worked examples.

## Branching Flows with Junctions

When a pipe splits into two branches or two streams merge—for example, a header
splitting feed across parallel filters, or return activated sludge joining the
influent line—model the branch point as an `s223:Junction`:

```turtle
:influentHeader a s223:Junction ;
    rdfs:label "Filter feed header" ;
    s223:cnx :headerIn, :headerToFilter1, :headerToFilter2 .

:headerIn a s223:InletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water .
:headerToFilter1 a s223:OutletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water .
:headerToFilter2 a s223:OutletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water .
```

## Equipment Inside Equipment: `contains` and `mapsTo`

Real treatment skids and packaged units contain smaller components: a UV
disinfection unit contains a plug-flow reactor and UV lamps; a membrane skid
contains pressure vessels; a biological reactor contains a mixer and diffusers.

Use `s223:contains` to express physical containment:

![UV Disinfection Unit Composition and Mapped Ports](../images/Topology.png)

When an outer piece of equipment contains an inner unit that handles the flow,
the inner unit should **not** connect directly to external pipes outside the
container. Instead, both the outer unit and the inner unit declare their own
connection points, and the inner ports link to the outer ports with
`s223:mapsTo`:

```turtle
@prefix : <urn:example/uv-disinfection#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix quantitykind: <http://qudt.org/vocab/quantitykind/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:uvSystem a watr:UltravioletLightUnit ;
    rdfs:label "UV disinfection system" ;
    s223:contains :reactor, :lamp1, :lamp2 ;
    s223:cnx :systemInlet, :systemOutlet .

:systemInlet a s223:InletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water .
:systemOutlet a s223:OutletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water .

:reactor a watr:PlugFlowReactor ;
    rdfs:label "Irradiation reactor" ;
    watr:hasProcess watr:Process-UVIrradiation ;
    s223:cnx :reactorInlet, :reactorOutlet .

:reactorInlet a s223:InletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water ;
    s223:mapsTo :systemInlet .
:reactorOutlet a s223:OutletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water ;
    s223:mapsTo :systemOutlet .

# WaTr has no lamp class, so each lamp is generic s223:Equipment
# characterized by its emitted wavelength.
:lamp1 a s223:Equipment ;
    rdfs:label "UV lamp 1" ;
    s223:hasProperty :lamp1Wavelength .
:lamp1Wavelength a s223:QuantifiableProperty ;
    qudt:hasQuantityKind quantitykind:Wavelength ;
    qudt:hasUnit unit:NanoM ;
    s223:hasValue 250 .
```

Mapping keeps **both levels of abstraction intact**: upstream piping connects
to `:uvSystem` as a single black-box unit, while an application that inspects
its internals can follow `s223:mapsTo` to see that water passes through
`:reactor`.

Notice two practical details in this example:
- Containment does **not** copy processes between parent and child: `:uvSystem`
  gets UV irradiation and disinfection from `watr:UltravioletLightUnit`, while
  `:reactor` explicitly declares `watr:hasProcess watr:Process-UVIrradiation`.
- S223 warns if equipment contains another piece of equipment from its own
  class branch (to avoid double-counting in queries). Here `:uvSystem` is an
  `UltravioletLightUnit` and `:reactor` is a `PlugFlowReactor`, which sit on
  separate branches.

See {download}`uv-disinfection-system.ttl <../../examples/uv-disinfection-system.ttl>`
for the complete validated model.

## Physical Locations vs. Equipment and Systems

Where a piece of equipment *sits in a building* is modeled separately from how
it is piped or grouped functionally:

- **`s223:PhysicalSpace`** models buildings, rooms, pipe galleries, or outdoor
  pads. Physical spaces can nest inside other physical spaces via
  `s223:contains`.
- **`s223:hasPhysicalLocation`** places equipment inside a `PhysicalSpace`.
- **Tanks, basins, and reactors are `s223:Equipment`, not spaces.** An aeration
  basin sits *in* a building or outdoor pad (`PhysicalSpace`), while its
  functional grouping into a treatment train is an `s223:System` (covered in
  [Systems and Treatment Trains](systems-and-trains.md)).

```turtle
:headworksBuilding a s223:PhysicalSpace ;
    rdfs:label "Headworks building" .

:pump1 s223:hasPhysicalLocation :headworksBuilding .
```
