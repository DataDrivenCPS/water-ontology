# Media and Stream Composition

In water treatment, the fluid changes as it moves through the plant: seawater
enters a reverse osmosis unit and leaves as freshwater permeate and concentrated
brine; raw wastewater enters a clarifier and leaves as clarified water and
sludge. A plant model needs to describe **what is flowing** on every port and
pipe, and optionally **what constituents** make up that stream.

## Flowing Media vs. Filter Media

First, an important terminology distinction in WaTr:

- A **flowing medium** (`s223:hasMedium`) is the substance conveyed *through*
  pipes and connection points—such as water, seawater, brine, sludge, air, or a
  chemical feed stream.
- A **filter medium** (sand, anthracite, granular activated carbon, ion-exchange
  resin, or a membrane) is the stationary material inside equipment that
  performs separation. It is **never** the `s223:hasMedium` of a pipe.

## Built-in Water, Sludge, and Air Media

WaTr extends ASHRAE 223P's fluid hierarchy (`s223:Mix-Fluid` and
`s223:Fluid-Water`) with media common in treatment plants:

| Term | Superclass | Declared constituents | Typical use |
| --- | --- | --- | --- |
| `s223:Fluid-Water` | `s223:Mix-Fluid` | `s223:Constituent-H2O` | Generic liquid water |
| `watr:Water-Freshwater` | `s223:Fluid-Water` | `s223:Constituent-H2O` | Low-salinity surface/groundwater, RO permeate |
| `watr:Water-Brackish` | `s223:Fluid-Water` | `s223:Constituent-H2O`, `watr:Salt-NaCl` | Moderately saline water (~0.5–3%) |
| `watr:Water-Seawater` | `s223:Fluid-Water` | `s223:Constituent-H2O`, `watr:Salt-NaCl` | Saline seawater (~3.5%) |
| `watr:Water-Brine` | `s223:Fluid-Water` | `s223:Constituent-H2O`, `watr:Salt-NaCl` | Concentrated saline reject / brine |
| `watr:Fluid-Sludge` | `s223:Mix-Fluid` | `s223:Constituent-H2O`, `watr:Constituent-OrganicSolids`, `watr:Constituent-InorganicSolids` | Semi-solid slurry (RAS, WAS, thickened sludge) |
| `watr:Sludge-MixedLiquor` | `watr:Fluid-Sludge` | *(inherits `Fluid-Sludge` hierarchy)* | Aerated/anoxic biological mixed liquor |
| `s223:Water-Steam` | `s223:Fluid-Water` | `s223:Constituent-H2O` | Water vapor in evaporators and condensers |
| `s223:Fluid-Air` | `s223:Mix-Fluid` | *(air constituents)* | Aeration blowers, air-scour lines |

Notice one subtle and intentional design choice: **`watr:Fluid-Sludge` is a
subclass of `s223:Mix-Fluid`, not `s223:Fluid-Water`.** That prevents a sludge
outlet from accidentally satisfying a water-outlet requirement on a clarifier or
thickener, while still allowing water and sludge to be connected through the
same unit.

## How Media Compatibility Works

ASHRAE 223P validates that connected ports and pipes carry **compatible**
media—so a water pipe cannot accidentally connect to a compressed-air line or an
oil line.

Two mixture media are compatible whenever they **share at least one
constituent** (either the exact same constituent or a subclass of one). Because
`Water-Seawater`, `Water-Freshwater`, `Water-Brine`, `Fluid-Sludge`, and
`s223:Fluid-Water` all include `s223:Constituent-H2O` via `s223:composedOf`,
S223 recognizes them as mutually compatible.

That means a reverse osmosis unit can take seawater in and emit freshwater and
brine out without triggering medium-compatibility errors:

```turtle
@prefix : <urn:example/ro-media#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:ro a watr:ReverseOsmosisMembrane ;
    rdfs:label "RO membrane bank" ;
    s223:cnx :feed, :permeate, :concentrate .

:feed a s223:InletConnectionPoint ;
    rdfs:label "Seawater feed" ;
    s223:hasMedium watr:Water-Seawater .

:permeate a s223:OutletConnectionPoint ;
    rdfs:label "Freshwater permeate" ;
    s223:hasMedium watr:Water-Freshwater .

:concentrate a s223:OutletConnectionPoint ;
    rdfs:label "Brine concentrate" ;
    s223:hasMedium watr:Water-Brine .
```

The same rule allows a clarifier to accept `s223:Fluid-Water` and discharge
`s223:Fluid-Water` overflow alongside `watr:Fluid-Sludge` underflow, and a
gravity thickener to accept `watr:Fluid-Sludge` and discharge clarified
supernatant water.

```{note}
Shared constituents currently establish **topology compatibility only**—they do
not assert a mass balance, membrane rejection ratio, or hydraulic suitability.
```

See {download}`ro-mixture-test.ttl <../../examples/ro-mixture-test.ttl>` and
{download}`clarifier-sludge-compatibility.ttl <../../examples/clarifier-sludge-compatibility.ttl>`
for complete validated examples.

## Defining Custom Media with Quantified Composition

Built-in media like `watr:Water-Brine` declare *which* constituents are present
without fixing exact percentages. When you want to record a specific stream
composition—say, a 15% NaCl brine—define a reusable medium term in your model.

WaTr follows S223's **self-typed medium pattern**: a reusable medium is both a
class (`rdfs:subClassOf watr:Water-Brine`) and an instance of itself (`a
:Brine-15Percent`), so you can use it directly as the object of
`s223:hasMedium`:

```turtle
@prefix : <urn:example/brine-composition#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix quantitykind: <http://qudt.org/vocab/quantitykind/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:Brine-15Percent a watr:Class, :Brine-15Percent, sh:NodeShape ;
    rdfs:label "15% Brine" ;
    rdfs:comment "Aqueous brine with 15% NaCl by mass." ;
    rdfs:subClassOf watr:Water-Brine ;
    s223:composedOf [
        a s223:QuantifiableProperty ;
        rdfs:label "Salt fraction" ;
        s223:ofConstituent watr:Salt-NaCl ;
        qudt:hasQuantityKind quantitykind:MassFraction ;
        qudt:hasUnit unit:PERCENT ;
        s223:hasValue 15 ;
    ] ;
    s223:composedOf [
        a s223:QuantifiableProperty ;
        rdfs:label "Water fraction" ;
        s223:ofConstituent s223:Constituent-H2O ;
        qudt:hasQuantityKind quantitykind:MassFraction ;
        qudt:hasUnit unit:PERCENT ;
        s223:hasValue 85 ;
    ] .
```

**Important:** `s223:composedOf` statements are **not** inherited through
`rdfs:subClassOf`. A specialized medium must list every constituent you want
attached to it; `rdfs:subClassOf watr:Water-Brine` places it in the vocabulary
hierarchy for queries and compatibility, rather than copying composition triples.

### Partial Compositions and Ranges

Real plant streams rarely have a single fixed percentage for every constituent.
WaTr supports both partial compositions and range bounds:

- **Partial compositions are valid.** Listing only 15% salt without stating the
  water fraction is allowed as long as no fraction is negative or over 100%, and
  known fractions on a common mass or volume basis do not exceed 100%.
- **Ranges use `s223:Aspect-LowLimit` and `s223:Aspect-HighLimit`.** For a
  5–10% brine (90–95% water), attach low-limit and high-limit properties per
  constituent:

```turtle
:Brine-5to10Percent a watr:Class, :Brine-5to10Percent, sh:NodeShape ;
    rdfs:label "5–10% Brine" ;
    rdfs:comment "Brine with 5–10% NaCl and 90–95% water by mass." ;
    rdfs:subClassOf watr:Water-Brine ;
    s223:composedOf [
        a s223:QuantifiableProperty ;
        s223:ofConstituent watr:Salt-NaCl ;
        s223:hasAspect s223:Aspect-LowLimit ;
        qudt:hasQuantityKind quantitykind:MassFraction ;
        qudt:hasUnit unit:PERCENT ;
        s223:hasValue 5 ;
    ] , [
        a s223:QuantifiableProperty ;
        s223:ofConstituent watr:Salt-NaCl ;
        s223:hasAspect s223:Aspect-HighLimit ;
        qudt:hasQuantityKind quantitykind:MassFraction ;
        qudt:hasUnit unit:PERCENT ;
        s223:hasValue 10 ;
    ] , [
        a s223:QuantifiableProperty ;
        s223:ofConstituent s223:Constituent-H2O ;
        s223:hasAspect s223:Aspect-LowLimit ;
        qudt:hasQuantityKind quantitykind:MassFraction ;
        qudt:hasUnit unit:PERCENT ;
        s223:hasValue 90 ;
    ] , [
        a s223:QuantifiableProperty ;
        s223:ofConstituent s223:Constituent-H2O ;
        s223:hasAspect s223:Aspect-HighLimit ;
        qudt:hasQuantityKind quantitykind:MassFraction ;
        qudt:hasUnit unit:PERCENT ;
        s223:hasValue 95 ;
    ] .
```

See {download}`brine-composition.ttl <../../examples/brine-composition.ttl>`
and {download}`complete-composition-ranges.ttl <../../examples/complete-composition-ranges.ttl>`.

### Complete Compositions and Complement Inference

When your declared constituents account for **100% of the mixture** (no unlisted
components), add `watr:hasCompleteComposition true`. This enables two features:

1. **Completeness check:** Validation verifies that the declared fractions (or
   range upper bounds) can actually reach 100% on a common mass or volume basis.
   Exact fractions summing to 90% are rejected.
2. **Automatic remainder inference:** If every constituent shares the same basis
   (mass or volume) and `unit:PERCENT`, and **exactly one** constituent omits
   `s223:hasValue`, WaTr inference computes its percentage automatically (for
   example, 12% salt + unquantified water -> infers `s223:hasValue 88` on the
   water fraction).

```turtle
:Brine-12Percent a watr:Class, :Brine-12Percent, sh:NodeShape ;
    rdfs:label "12% Brine" ;
    rdfs:comment "Complete two-component brine; water fraction is inferred as 88%." ;
    rdfs:subClassOf watr:Water-Brine ;
    watr:hasCompleteComposition true ;
    s223:composedOf [
        a s223:QuantifiableProperty ;
        s223:ofConstituent watr:Salt-NaCl ;
        qudt:hasQuantityKind quantitykind:MassFraction ;
        qudt:hasUnit unit:PERCENT ;
        s223:hasValue 12 ;
    ] , [
        a s223:QuantifiableProperty ;
        s223:ofConstituent s223:Constituent-H2O ;
        qudt:hasQuantityKind quantitykind:MassFraction ;
        qudt:hasUnit unit:PERCENT ;
        # No s223:hasValue -> inference supplies 88
    ] .
```

See {download}`brine-inferred-complement.ttl <../../examples/brine-inferred-complement.ttl>`,
and the rejected examples
{download}`composition-exceeds-100-percent.ttl <../../examples/nonconforming/composition-exceeds-100-percent.ttl>`
and {download}`complete-composition-below-100-percent.ttl <../../examples/nonconforming/complete-composition-below-100-percent.ttl>`.

## Constituents and Treatment Chemicals

WaTr defines a hierarchy of stream constituents beneath
`s223:Medium-Constituent`—including solids (`Constituent-SuspendedSolids`,
`Constituent-DissolvedSolids`, `Constituent-OrganicSolids`), nutrients
(`Constituent-Nitrogen`, `Constituent-Ammonia`, `Constituent-Nitrate`,
`Constituent-Phosphorus`), metals (`Constituent-Metals`, `Constituent-Lead`),
dissolved species (`Constituent-Salt`, `Constituent-Hardness`,
`Constituent-Arsenic`, `Constituent-PFAS`), pathogens, and dissolved oxygen—as
well as treatment chemicals under `watr:WastewaterTreatmentChemical`
(coagulants like alum and ferric chloride, flocculants, pH adjusters,
disinfectants, and oxidants).

These same constituent terms are used across the ontology:
- On media with `s223:ofConstituent` (what makes up a mixture),
- On treatment objectives with `watr:targetsConstituent` (what a unit removes),
- On concentration sensors/properties with `s223:ofSubstance` (what a sensor measures).

Browse the complete list in
[Substances, Media, and Constituents](../reference/substances_documentation.md).
