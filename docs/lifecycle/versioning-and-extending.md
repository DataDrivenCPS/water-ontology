# Versioning, Releases, and Extending WaTr

## URIs and Versioning

WaTr follows the same versioning convention as Brick, QUDT, and ASHRAE 223P:
**term URIs are permanently unversioned; document IRIs carry the release
version.**

```text
Term namespace (watr:)       https://watermetadata.org/ontology/watr#
Published document (latest)  https://watermetadata.org/ontology/watr
Published document (0.2)     https://watermetadata.org/ontology/0.2/watr
```

Because `watr:Clarifier` or `watr:Process-Settling` keeps the exact same URI
across releases, upgrading to a newer version of WaTr never forces you to
rewrite namespace prefixes in existing plant models.

### Deprecated Terms

Terms are never silently deleted or renamed when the vocabulary evolves.
Instead, a retired term stays in the ontology marked with:

- `owl:deprecated true`
- `dcterms:isReplacedBy <replacement-term>`

For example, `watr:Process-Sedimentation` is deprecated with
`dcterms:isReplacedBy watr:Process-Settling`, and
`watr:TreatmentObjective-SolidsRemoval` is deprecated with
`dcterms:isReplacedBy watr:TreatmentObjective-SuspendedSolidsRemoval` (while
remaining a subclass of its replacement so existing models continue to parse
and validate). Older roles that named objectives or processes—such as
`watr:Role-NitrogenRemoval` and `watr:Role-Backwash`—are similarly deprecated
in favor of the corresponding objective or process terms.

New models should always use the active replacements.

## Extending WaTr Locally in a Plant Model

You do not need to edit or fork WaTr to represent a contaminant, process,
medium, or historian system that is specific to your facility. WaTr is designed
for clean local extensions inside your plant's own namespace (`:`).

### 1. Local Constituents and Treatment Objectives

Suppose your plant removes selenium from mine drainage—a constituent not yet in
WaTr's built-in vocabulary. Declare a local `s223:Medium-Constituent` and a
local `watr:TreatmentObjective-ConstituentRemoval` instance pointing to it.

Because local process and objective instances are validated by the
`watr:Process` and `watr:TreatmentObjective` shapes, give every local instance
an `rdfs:label` and an `rdfs:comment`:

```turtle
@prefix : <urn:example/mine-drainage#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:selenium a s223:Medium-Constituent ;
    rdfs:label "Selenium" .

:removeSelenium a watr:TreatmentObjective-ConstituentRemoval ;
    rdfs:label "Selenium removal" ;
    rdfs:comment "Removal of dissolved selenium from mine drainage." ;
    watr:targetsConstituent :selenium .

:bioReactor a watr:Reactor ;
    rdfs:label "Selenium bioreactor" ;
    watr:hasProcess watr:Process-Reduction ;
    watr:hasTreatmentObjective :removeSelenium ;
    s223:cnx :inlet, :outlet .
```

The standard [constituent query](querying.md#find-equipment-by-constituent)
automatically picks up `:removeSelenium` and `:selenium` alongside built-in
terms.

### 2. Local Process Instances

If you want to distinguish a site-specific variant of a built-in process—for
example, post-anoxic methanol-dosed denitrification—instantiate the built-in
process class with an `rdfs:label` and `rdfs:comment`:

```turtle
:secondStageDenitrification a watr:Process-Denitrification ;
    rdfs:label "Second-stage denitrification" ;
    rdfs:comment "Post-anoxic denitrification with methanol dosing." .
```

Inference and validation treat local instances and built-in vocabulary terms
identically: `:secondStageDenitrification` still implies
`watr:TreatmentObjective-NitrogenRemoval` through `Process-Denitrification` and
still satisfies system coverage for `Process-Denitrification`.

### 3. Custom Media and Custom Filters

- **Custom stream media:** Subclass `watr:Water-Brine` (or `s223:Fluid-Water`
  / `watr:Fluid-Sludge`), self-type it (`a watr:Class, :MyMedium, sh:NodeShape`),
  and declare its `s223:composedOf` constituents—see
  [Media and Stream Composition](../model/media-and-composition.md#defining-custom-media-with-quantified-composition).
- **Custom data-processing filters:** Subclass `watr:DataProcessing-Filter` for
  site-specific outlier or smoothing filters (e.g., `:Filter-SavitzkyGolay`)
  and attach them to processed properties with `s223:hasAspect`.
- **Custom historian/SCADA references:** Subclass `s223:ExternalReference` as
  shown in [Sensors, Properties, and Telemetry](../model/sensors-and-telemetry.md#linking-properties-to-scada-and-historians).

## Contributing Terms Upstream

When a new equipment class, process, objective, or constituent is broadly
useful across treatment plants, consider contributing it to the core ontology
in `ontology/`. See the repository's `CONTRIBUTING.md` for module layout,
SHACL conventions, and release procedures.
