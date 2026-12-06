# Thermal Separation: Evaporators and Condensers

Thermal desalination and zero-liquid-discharge (ZLD) trains involve phase
changes—boiling saline feed into steam and concentrated brine, then condensing
the steam into freshwater distillate against a separate cooling-water loop.

This pattern walks through
{download}`evaporator-condenser.ttl <../../examples/evaporator-condenser.ttl>`
to show how WaTr models phase changes and two-circuit heat exchangers.

## Single-Feed Evaporator

An evaporator takes one saline feed stream (`watr:Water-Seawater`) and splits
it into two outlets with different media: water vapor (`s223:Water-Steam`) and
concentrated brine (`watr:Water-Brine`).

Because all three media share `s223:Constituent-H2O`, S223 recognizes them as
compatible across the evaporator. Note also that `watr:Evaporator` is a
`watr:SeparationTank` rather than an `s223:HydronicHeatExchanger`, because a
hydronic heat exchanger requires two separate paired fluid circuits whereas a
single-feed evaporator has one inlet and two outlets:

```turtle
@prefix : <urn:example/evaporator-condenser#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:evaporator a watr:Evaporator ;
    rdfs:label "Brine evaporator" ;
    watr:hasProcess watr:Process-Evaporation ;
    s223:cnx :evaporator-feed, :evaporator-vapor, :evaporator-brine .

:evaporator-feed a s223:InletConnectionPoint ;
    rdfs:label "Seawater feed" ;
    s223:hasMedium watr:Water-Seawater .

:evaporator-vapor a s223:OutletConnectionPoint ;
    rdfs:label "Vapor outlet" ;
    s223:hasMedium s223:Water-Steam ;
    s223:cnx :vapor-pipe .

:evaporator-brine a s223:OutletConnectionPoint ;
    rdfs:label "Brine concentrate" ;
    s223:hasMedium watr:Water-Brine .

:vapor-pipe a s223:Pipe ;
    rdfs:label "Vapor line" ;
    s223:hasMedium s223:Water-Steam .
```

## Two-Circuit Condenser with Paired Ports

Downstream, `:condenser` turns `s223:Water-Steam` into `watr:Water-Freshwater`
distillate while exchanging heat with a separate cooling-water loop
(`s223:Fluid-Water`).

Because the condenser has **two independent fluid circuits** that exchange heat
without mixing, each inlet is linked to its matching outlet via
**`s223:pairedConnectionPoint`**:

```turtle
:condenser a watr:Condenser ;
    rdfs:label "Distillate condenser" ;
    watr:hasProcess watr:Process-Condensation ;
    s223:cnx :condenser-vapor, :condenser-distillate,
             :condenser-coolant-in, :condenser-coolant-out .

# Process circuit: steam in -> freshwater distillate out
:condenser-vapor a s223:InletConnectionPoint ;
    rdfs:label "Vapor inlet" ;
    s223:hasMedium s223:Water-Steam ;
    s223:cnx :vapor-pipe ;
    s223:pairedConnectionPoint :condenser-distillate .

:condenser-distillate a s223:OutletConnectionPoint ;
    rdfs:label "Distillate" ;
    s223:hasMedium watr:Water-Freshwater ;
    s223:pairedConnectionPoint :condenser-vapor .

# Cooling circuit: cooling water supply -> return
:condenser-coolant-in a s223:InletConnectionPoint ;
    rdfs:label "Cooling water supply" ;
    s223:hasMedium s223:Fluid-Water ;
    s223:pairedConnectionPoint :condenser-coolant-out .

:condenser-coolant-out a s223:OutletConnectionPoint ;
    rdfs:label "Cooling water return" ;
    s223:hasMedium s223:Fluid-Water ;
    s223:pairedConnectionPoint :condenser-coolant-in .
```

Pairing lets downstream queries distinguish which outlet corresponds to which
inlet—critical when tracing the treated distillate stream separately from the
cooling-water loop.

See {download}`evaporator-condenser.ttl <../../examples/evaporator-condenser.ttl>`
for the complete validated model.
