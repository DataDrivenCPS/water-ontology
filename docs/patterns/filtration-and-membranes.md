# Filtration and Membrane Units

Filtration and membrane equipment in water treatment range from simple
cartridge filters to air-scoured rapid sand filters, biologically active
filters, reverse osmosis skids, and membrane bioreactors. WaTr models both
their **port structures** (including backwash and air-scour ports) and their
**process classification**.

## Media Filters: Simple vs. Air-Scoured

Every `watr:Filter` requires at least one liquid inlet (or bidirectional port),
one liquid outlet (or bidirectional port), compatible media across its liquid
ports, and at least one `watr:Process-Filtration`.

### Simple Cartridge Filter

A water-only filter needs only an inlet and an outlet. Because its ports all
carry compatible water media, WaTr inference automatically reflects it as an
`s223:Filter` as well:

```turtle
@prefix : <urn:example/cartridge#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:cartridge a watr:CartridgeFiltrationUnit ;
    rdfs:label "Influent cartridge pre-filter" ;
    s223:cnx :inlet, :outlet .

:inlet a s223:InletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water .

:outlet a s223:OutletConnectionPoint ;
    s223:hasMedium s223:Fluid-Water .
```

### Air-Scoured Rapid Sand Filter and BAF

Media filters in treatment plants routinely have extra ports for backwash water
and compressed air scour (or electrical power). WaTr allows `s223:Fluid-Air`
and `s223:Constituent-Electricity` ports alongside water ports on any
`watr:Filter` (while still rejecting incompatible liquid media such as water in
and oil out):

```turtle
@prefix : <urn:example/rapid-sand-filter#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:rsf a watr:RapidSandFilter ;
    rdfs:label "Rapid sand filter #1" ;
    s223:cnx :feed, :effluent, :backwashIn, :backwashWaste, :airScour .

# Service flow
:feed a s223:InletConnectionPoint ;
    rdfs:label "Settled water in" ;
    s223:hasMedium s223:Fluid-Water .
:effluent a s223:OutletConnectionPoint ;
    rdfs:label "Filtered water out" ;
    s223:hasMedium s223:Fluid-Water .

# Backwash flow (separate directional ports)
:backwashIn a s223:InletConnectionPoint ;
    rdfs:label "Backwash water in" ;
    s223:hasMedium s223:Fluid-Water .
:backwashWaste a s223:OutletConnectionPoint ;
    rdfs:label "Backwash waste out" ;
    s223:hasMedium s223:Fluid-Water .

# Air scour
:airScour a s223:InletConnectionPoint ;
    rdfs:label "Air scour in" ;
    s223:hasMedium s223:Fluid-Air .
```

If service and backwash share the same physical nozzles, model those nozzles as
`s223:BidirectionalConnectionPoint`s instead—as shown in the biologically
active filter in
{download}`air-scoured-filter.ttl <../../examples/air-scoured-filter.ttl>`.
See also
{download}`air-scoured-rapid-sand-filter.ttl <../../examples/air-scoured-rapid-sand-filter.ttl>`
and the rejected
{download}`filter-incompatible-media.ttl <../../examples/nonconforming/filter-incompatible-media.ttl>`.

*(Air-scoured filters produce a benign `sh:Info` notice explaining why they are
not typed `s223:Filter`; see
[S223 Workarounds](../lifecycle/inference-and-validation.md#s223-workarounds-pumps-and-filters).)*

## Filtration vs. Membrane Processes

Not all membrane processes are filtration, and not all filtration processes
separate suspended solids from biomass:

| Process | `Process-Filtration` | `Process-MembraneProcess` | `Process-SolidLiquidSeparation` |
| --- | :---: | :---: | :---: |
| `Process-MediaFiltration` (e.g., rapid sand, slow sand, GAC) | Yes | No | Yes |
| `Process-Microfiltration` / `Process-Ultrafiltration` | Yes | Yes | Yes |
| `Process-ReverseOsmosis` (and CCRO, FRRO, OARO) | Yes | Yes | No |
| `Process-MembraneDistillation` (thermally driven vapor transport) | No | Yes | No |
| `Process-Electrodialysis` (ion transport under electric field) | No | Yes | No |

All of them sit beneath `Process-Separation`, so all imply broad
`TreatmentObjective-ConstituentRemoval`. Because `MembraneDistillation` and
`Electrodialysis` are not `Process-Filtration`, they do not satisfy
`watr:Filter`'s filtration requirement; query `watr:Process-MembraneProcess` to
find every membrane separation regardless of mechanism.

See {download}`membrane-process-classification.ttl <../../examples/membrane-process-classification.ttl>`.

## Reverse Osmosis and Membrane Bioreactors

### Reverse Osmosis (`watr:ReverseOsmosisMembrane`)

`watr:ReverseOsmosisMembrane` inherits `watr:Filter` and automatically supplies
`Process-ReverseOsmosis` and broad `TreatmentObjective-ConstituentRemoval`.
State the plant-specific objective explicitly (for example, desalination or
PFAS removal) and declare feed, permeate, and concentrate ports:

```turtle
@prefix : <urn:example/ro-unit#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:ro a watr:ReverseOsmosisMembrane ;
    rdfs:label "Seawater RO bank" ;
    watr:hasTreatmentObjective watr:TreatmentObjective-Desalination ;
    s223:cnx :feed, :permeate, :concentrate .

:feed a s223:InletConnectionPoint ;
    s223:hasMedium watr:Water-Seawater ;
    s223:hasRole watr:Role-Feed .

:permeate a s223:OutletConnectionPoint ;
    s223:hasMedium watr:Water-Freshwater ;
    s223:hasRole watr:Role-Permeate .

:concentrate a s223:OutletConnectionPoint ;
    s223:hasMedium watr:Water-Brine .
```

See {download}`ro-mixture-test.ttl <../../examples/ro-mixture-test.ttl>`.

### Membrane Bioreactor (`watr:MembraneBioreactor`)

`watr:MembraneBioreactor` subclasses `Filter`, `Reactor`, and `SeparationTank`,
requiring `Process-Biofiltration` plus **either** `Process-Microfiltration` or
`Process-Ultrafiltration`. Because inference cannot choose between MF and UF,
state the membrane process explicitly on every `MembraneBioreactor` instance.
