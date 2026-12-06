# Tanks, Reactors, Clarifiers, and Thickeners

Vessels make up the backbone of most treatment trains, from simple storage
tanks to flow-through reactors, clarifiers, and gravity thickeners. In WaTr,
the vessel class hierarchy encodes each unit's **port structure** and **built-in
treatment function**.

## The Vessel Hierarchy at a Glance

| Class | Subclass of | Required ports | Required process / objective |
| --- | --- | --- | --- |
| `watr:Tank` | `s223:Equipment` | At least 1 fluid port (any direction); any drain or overflow must be a fluid outlet | None |
| `watr:Reactor` | `Tank`, `UnitProcess` | At least 1 fluid inlet and 1 non-drain fluid outlet; any recirculating/return port must be a fluid outlet | Any `watr:Process` |
| `watr:SeparationTank` | `Tank`, `UnitProcess` | At least 2 fluid outlets | `Process-Separation` |
| `watr:SequencingBatchReactor` | `Reactor`, `SeparationTank` | Adds at least 1 sludge outlet (optional bidirectional fill-and-draw port does not replace inlet/outlet) | `Process-ActivatedSludge`, `Process-Settling` |
| `watr:SedimentationTank` | `SeparationTank` | At least 2 fluid outlets (inherited) | `Process-Settling` |
| `watr:Clarifier` | `SedimentationTank` | At least 1 `Fluid-Water` outlet and 1 `Fluid-Sludge` outlet | `Process-Settling`, `TreatmentObjective-Clarification` |
| `watr:GravityThickener` | `Thickener` | At least 1 `Fluid-Water` outlet and 1 `Fluid-Sludge` outlet | `Process-Settling`, `TreatmentObjective-Thickening` |

Here a "fluid" is any `s223:Mix-Fluid` (water, sludge, mixed liquor, air).

## Storage Tank (Single Bidirectional Port)

`watr:Tank` makes no assumption about shape or flow-through operation. A
finished-water storage tank filled and drawn through a single pipe needs only
one `BidirectionalConnectionPoint`:

```turtle
@prefix : <urn:example/storage-tank#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:storageTank a watr:Tank ;
    rdfs:label "Clearwell storage tank" ;
    s223:hasRole watr:Role-Storage ;
    s223:cnx :sharedPort .

:sharedPort a s223:BidirectionalConnectionPoint ;
    rdfs:label "Fill/draw nozzle" ;
    s223:hasMedium s223:Fluid-Water .
```

If you also model a drain or overflow line, give that port `s223:hasRole
watr:Role-Drain` or `watr:Role-Overflow` and type it as an
`s223:OutletConnectionPoint`.

See {download}`storage-tank-bidirectional.ttl <../../examples/storage-tank-bidirectional.ttl>`.

## Flow-Through Reactor with Optional Recirculation

A `watr:Reactor` is flow-through, so it requires at least one fluid inlet, one
non-drain fluid outlet (a drain empties the tank rather than passing the
treated stream onward), and a `watr:hasProcess`. Optional recycle ports are
marked with `s223:Role-Recirculating` or `s223:Role-Return`:

```turtle
@prefix : <urn:example/reactor#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:reactor a watr:Reactor ;
    watr:hasProcess watr:Process-Mixing ;
    s223:cnx :inlet, :outlet, :recirculation .

:inlet a s223:InletConnectionPoint ;
    s223:hasMedium s223:Mix-Fluid .

:outlet a s223:OutletConnectionPoint ;
    s223:hasMedium s223:Mix-Fluid .

:recirculation a s223:OutletConnectionPoint ;
    s223:hasMedium s223:Mix-Fluid ;
    s223:hasRole s223:Role-Recirculating .
```

Compare the conforming examples
{download}`reactor-with-required-cps.ttl <../../examples/reactor-with-required-cps.ttl>`
and {download}`reactor-with-recirculation.ttl <../../examples/reactor-with-recirculation.ttl>`
with the rejected example
{download}`reactor-missing-required-outlet.ttl <../../examples/nonconforming/reactor-missing-required-outlet.ttl>`
(which omits the outlet).

## Clarifier vs. Gravity Thickener vs. Sedimentation Tank

All three perform gravity settling (`watr:Process-Settling`), but they express
different design intent:

- **`watr:SedimentationTank`** is the general settling vessel (covering units
  like septic tanks that retain solids for periodic pump-out without a
  dedicated sludge outlet). It requires only two fluid outlets.
- **`watr:Clarifier`** exists for its **clarified overflow**
  (`TreatmentObjective-Clarification`). It requires both a water outlet and a
  separate sludge outlet.
- **`watr:GravityThickener`** exists for its **thickened underflow**
  (`TreatmentObjective-Thickening`). It also requires both a water (supernatant)
  outlet and a separate sludge outlet.

```turtle
@prefix : <urn:example/gravity-thickener#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

# Inference supplies Process-Settling and TreatmentObjective-Thickening.
:thickener a watr:GravityThickener ;
    rdfs:label "Primary sludge gravity thickener" ;
    s223:cnx :feed, :supernatant, :sludge .

:feed a s223:InletConnectionPoint ;
    s223:hasMedium watr:Fluid-Sludge .

:supernatant a s223:OutletConnectionPoint ;
    rdfs:label "Separated supernatant outlet" ;
    s223:hasMedium s223:Fluid-Water .

:sludge a s223:OutletConnectionPoint ;
    rdfs:label "Thickened sludge underflow" ;
    s223:hasMedium watr:Fluid-Sludge .
```

Because `watr:Fluid-Sludge` is an `s223:Mix-Fluid` rather than an
`s223:Fluid-Water`, a thickener or clarifier with two sludge outlets and no
water outlet is caught as a validation error. Multiple sludge outlets (for
example, separate RAS and WAS lines on a secondary clarifier) are valid because
the requirement is a minimum count.

See {download}`gravity-thickener-outlets.ttl <../../examples/gravity-thickener-outlets.ttl>`
and the rejected
{download}`gravity-thickener-without-liquid-outlet.ttl <../../examples/nonconforming/gravity-thickener-without-liquid-outlet.ttl>`.
