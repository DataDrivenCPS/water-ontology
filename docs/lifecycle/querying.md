# Querying WaTr Models

Because WaTr models are RDF graphs, you query them with **SPARQL**. Separating
topology, media, sensors, processes, treatment objectives, and roles lets you
write plant-independent queries that work across different facilities without
hard-coding equipment names or SCADA tags.

## Setup and Prefixes

The queries on this page assume two things:

1. **You ran SHACL-AF inference first** (`shifty.infer`), so `s223:connectsFrom`
   / `s223:connectsTo`, equipment class defaults, and process-implied
   objectives are present in the graph.
2. **The WaTr ontology is loaded alongside your plant model** (for example,
   `query_graph = inferred + shapes`), so `rdfs:subClassOf*` paths can traverse
   the equipment, process, objective, and constituent hierarchies.

All queries below use these prefixes:

```sparql
PREFIX qudt: <http://qudt.org/schema/qudt/>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX s223: <http://data.ashrae.org/standard223#>
PREFIX watr: <https://watermetadata.org/ontology/watr#>
```

## Topology Queries

### Trace flow between equipment

After S223 inference, every `s223:Connection` (such as a pipe) links directly
to the upstream and downstream equipment via `s223:connectsFrom` and
`s223:connectsTo`:

```sparql
SELECT ?upstream ?connection ?downstream ?medium WHERE {
    ?connection s223:connectsFrom ?upstream ;
                s223:connectsTo ?downstream .
    OPTIONAL { ?connection s223:hasMedium ?medium }
}
ORDER BY ?upstream ?downstream
```

### Find all outlets carrying a specific medium

Follow `rdfs:subClassOf*` on the medium so querying `watr:Fluid-Sludge` also
finds `watr:Sludge-MixedLiquor`, and querying `s223:Fluid-Water` also finds
seawater, brackish water, freshwater, and brine:

```sparql
SELECT ?equipment ?port ?medium WHERE {
    ?equipment s223:hasConnectionPoint ?port .
    ?port a s223:OutletConnectionPoint ;
          s223:hasMedium ?medium .
    ?medium rdfs:subClassOf* watr:Fluid-Sludge .
}
ORDER BY ?equipment ?port
```

## Sensor and Telemetry Queries

### Find sensors measuring a constituent

Query by `s223:ofSubstance` (using `rdfs:subClassOf*` so a query for
`watr:Constituent-Nitrogen` matches ammonia or nitrate probes as well):

```sparql
SELECT ?sensor ?location ?property ?substance ?unit WHERE {
    ?sensor a/rdfs:subClassOf* s223:Sensor ;
            s223:observes ?property .
    OPTIONAL { ?sensor s223:hasObservationLocation ?location }
    ?property s223:ofSubstance ?substance .
    ?substance rdfs:subClassOf* watr:Constituent-DissolvedOxygen .
    OPTIONAL { ?property qudt:hasUnit ?unit }
}
ORDER BY ?sensor
```

### Find processed or aggregated series derived from raw measurements

```sparql
SELECT ?rawProperty ?derivedProperty ?aggregation ?aspect WHERE {
    ?rawProperty watr:hasProcessedData ?derivedProperty .
    OPTIONAL { ?derivedProperty watr:hasAggregation ?aggregation }
    OPTIONAL { ?derivedProperty s223:hasAspect ?aspect }
}
ORDER BY ?rawProperty ?derivedProperty
```

## Treatment Function Queries

### Find equipment by treatment objective

Use `watr:hasTreatmentObjective` with `rdf:type?/rdfs:subClassOf*` so the query
matches both built-in self-typed vocabulary terms (e.g.,
`watr:TreatmentObjective-NitrogenRemoval`) and locally typed objective
instances, as well as more specific subtypes:

```sparql
SELECT DISTINCT ?unit ?objective WHERE {
    ?unit watr:hasTreatmentObjective ?objective .
    ?objective rdf:type?/rdfs:subClassOf* watr:TreatmentObjective-NutrientRemoval .
}
ORDER BY ?unit ?objective
```

For an exact objective such as desalination:

```sparql
SELECT DISTINCT ?unit WHERE {
    ?unit watr:hasTreatmentObjective ?objective .
    ?objective rdf:type? watr:TreatmentObjective-Desalination .
}
ORDER BY ?unit
```

## Find equipment by constituent

Because objectives inherit `watr:targetsConstituent` from their ancestors—and
more specific objectives narrow that target (for instance, `NitrogenRemoval`
narrows `NutrientRemoval` from nitrogen+phosphorus to nitrogen alone)—resolve
targets from the **nearest** declaring ancestor on each inheritance branch:

```sparql
SELECT DISTINCT ?unit ?objective ?constituent WHERE {
    ?unit watr:hasTreatmentObjective ?objective .
    ?objective rdf:type?/rdfs:subClassOf* ?source .
    ?source watr:targetsConstituent ?constituent .
    FILTER NOT EXISTS {
        ?objective rdf:type?/rdfs:subClassOf* ?nearer .
        ?nearer watr:targetsConstituent ?nearerTarget ;
                rdf:type?/rdfs:subClassOf* ?source .
        FILTER (?nearer != ?source)
    }
}
ORDER BY ?unit ?objective ?constituent
```

To filter to one specific constituent, add a `VALUES ?constituent { ... }`
clause inside the query. A plain `rdfs:subClassOf*/watr:targetsConstituent`
path without the `FILTER NOT EXISTS` guard would also collect overridden parent
targets (returning phosphorus for a nitrogen-only unit).

### Find equipment by process

This query finds every unit performing any membrane process (RO, MF, UF,
membrane distillation, electrodialysis):

```sparql
SELECT DISTINCT ?unit ?process WHERE {
    ?unit watr:hasProcess ?process .
    ?process rdf:type?/rdfs:subClassOf* watr:Process-MembraneProcess .
}
ORDER BY ?unit ?process
```

### Compare objectives for the same process

Settling serves both clarification and thickening. Querying both axes separates
the two:

```sparql
SELECT DISTINCT ?unit ?objective ?role WHERE {
    ?unit watr:hasProcess ?process ;
          watr:hasTreatmentObjective ?objective .
    ?process rdf:type?/rdfs:subClassOf* watr:Process-Settling .
    OPTIONAL { ?unit s223:hasRole ?role }
}
ORDER BY ?unit ?objective ?role
```

### Find equipment by role

Roles identify where equipment serves in a particular plant—for example,
finding clarification units commissioned for primary treatment:

```sparql
SELECT DISTINCT ?unit WHERE {
    ?unit watr:hasTreatmentObjective ?objective ;
          s223:hasRole watr:Role-Primary .
    ?objective rdf:type?/rdfs:subClassOf* watr:TreatmentObjective-Clarification .
}
ORDER BY ?unit
```

### Equipment summary across all three axes

```sparql
SELECT DISTINCT ?unit ?type ?objective ?process ?role WHERE {
    ?unit rdf:type ?type .
    ?type rdfs:subClassOf* s223:Equipment .
    OPTIONAL { ?unit watr:hasTreatmentObjective ?objective }
    OPTIONAL { ?unit watr:hasProcess ?process }
    OPTIONAL { ?unit s223:hasRole ?role }
}
ORDER BY ?unit ?objective ?process ?role
```

## System and Train Queries

### Find units contributing to a system objective

A treatment train system can carry `TreatmentObjective-NitrogenRemoval` even
when individual member zones perform only one step (nitrification or
denitrification). This query finds both standalone units with the objective and
members of systems carrying it:

```sparql
SELECT DISTINCT ?unit WHERE {
    { ?unit watr:hasTreatmentObjective/rdf:type?/rdfs:subClassOf* watr:TreatmentObjective-NitrogenRemoval }
    UNION
    { ?system watr:hasTreatmentObjective/rdf:type?/rdfs:subClassOf* watr:TreatmentObjective-NitrogenRemoval ;
              s223:hasMember+ ?unit }
}
ORDER BY ?unit
```

### Check compound-process coverage on systems

This query reproduces `watr:SystemProcessCoverageShape`, returning every
`watr:includesProcess` step claimed by a system that neither the system, its
nested members, nor equipment/regions contained inside them performs:

```sparql
SELECT ?system ?missingStep WHERE {
    ?system watr:hasProcess ?compound .
    ?compound rdf:type?/rdfs:subClassOf*/watr:includesProcess ?missingStep .

    FILTER NOT EXISTS {
        ?system s223:hasMember*/s223:contains* ?performer .
        ?performer watr:hasProcess ?actualProcess .
        ?actualProcess rdf:type?/rdfs:subClassOf* ?missingStep .
    }
}
ORDER BY ?system ?missingStep
```

### Inspect process-to-objective definitions in the ontology

`watr:achievesTreatmentObjective` lives on process classes in the ontology (not
on plant equipment). You can inspect which objectives are implied by the
processes present in a model:

```sparql
SELECT DISTINCT ?unit ?process ?objective WHERE {
    ?unit watr:hasProcess ?process .
    ?process rdf:type?/rdfs:subClassOf*/watr:achievesTreatmentObjective ?objective .
}
ORDER BY ?unit ?process ?objective
```
