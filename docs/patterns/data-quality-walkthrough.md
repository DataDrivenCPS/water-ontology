---
jupytext:
  formats: md:myst
  text_representation:
    extension: .md
    format_name: myst
kernelspec:
  display_name: Python 3
  language: python
  name: python3
---

# Data Quality and Outlier Detection

This executable walkthrough shows how an analytics script uses WaTr data-quality
metadata in practice: loading a temperature sensor's operating limit and
derived-series links, querying the configured high limit to detect an outlier,
and comparing raw, hourly-mean, and interpolated samples.

In production, time-series readings live in a SCADA historian linked via
`s223:hasExternalReference`. Here we attach a small set of illustrative rows in
a local application namespace (`:Reading`, `:forProperty`, `:value`,
`:timestamp`) so the notebook runs self-contained.

## 1. Load the Sensor and Data-Quality Metadata

```{code-cell} python
from rdflib import Graph, Literal, Namespace
from rdflib.namespace import RDF, XSD

EX = Namespace("urn:example/data-quality#")
g = Graph()
model = """
@prefix : <urn:example/data-quality#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix quantitykind: <http://qudt.org/vocab/quantitykind/> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:t1_temp a s223:QuantifiableObservableProperty ;
    rdfs:label "Raw temperature" ;
    qudt:hasQuantityKind quantitykind:Temperature ;
    qudt:hasUnit unit:DEG_C ;
    watr:hasVariableRange :upperLimit ;
    watr:hasDropRate :dropRate ;
    watr:hasProcessedData :hourlyMean, :interpolated .

:upperLimit a s223:QuantifiableProperty ;
    rdfs:label "Normal operating upper limit" ;
    qudt:hasQuantityKind quantitykind:Temperature ;
    qudt:hasUnit unit:DEG_C ;
    s223:hasAspect s223:Aspect-HighLimit ;
    s223:hasValue 100 .

:dropRate a s223:QuantifiableProperty ;
    rdfs:label "Expected missing samples per hour" ;
    qudt:hasQuantityKind quantitykind:Frequency ;
    qudt:hasUnit unit:NUM-PER-HR ;
    s223:hasValue 10 .

:hourlyMean a s223:QuantifiableProperty ;
    rdfs:label "Hourly mean temperature" ;
    qudt:hasQuantityKind quantitykind:Temperature ;
    qudt:hasUnit unit:DEG_C ;
    s223:hasAspect watr:Aggregate-Mean ;
    watr:hasAggregation watr:Aggregation-Mean ;
    watr:hasTemporalResolution :oneHour .

:oneHour a s223:QuantifiableProperty ;
    rdfs:label "Hourly output interval" ;
    qudt:hasQuantityKind quantitykind:Time ;
    qudt:hasUnit unit:HR ;
    s223:hasValue 1 .

:interpolated a s223:QuantifiableProperty ;
    rdfs:label "Interpolated temperature" ;
    qudt:hasQuantityKind quantitykind:Temperature ;
    qudt:hasUnit unit:DEG_C ;
    s223:hasAspect watr:Interpolation-Linear ;
    watr:hasTemporalResolution :oneMinute .

:oneMinute a s223:QuantifiableProperty ;
    rdfs:label "One-minute output interval" ;
    qudt:hasQuantityKind quantitykind:Time ;
    qudt:hasUnit unit:MIN ;
    s223:hasValue 1 .
"""
g.parse(data=model, format="turtle")
print(f"Loaded {len(g)} metadata statements.")
```

## 2. Add Illustrative Historian Samples

```{code-cell} python
samples = [
    ("raw1", EX.t1_temp, 72.5, "2024-01-15T10:00:00"),
    ("raw2", EX.t1_temp, 73.2, "2024-01-15T10:05:00"),
    ("raw3", EX.t1_temp, 74.1, "2024-01-15T10:10:00"),
    ("raw4", EX.t1_temp, 150.0, "2024-01-15T10:15:00"),
    ("raw5", EX.t1_temp, 73.8, "2024-01-15T10:20:00"),
    ("mean1", EX.hourlyMean, 73.4, "2024-01-15T10:00:00"),
    ("interpolated1", EX.interpolated, 72.64, "2024-01-15T10:01:00"),
    ("interpolated2", EX.interpolated, 72.78, "2024-01-15T10:02:00"),
]
for name, property_node, value, timestamp in samples:
    reading = EX[name]
    g.add((reading, RDF.type, EX.Reading))
    g.add((reading, EX.forProperty, property_node))
    g.add((reading, EX.value, Literal(value)))
    g.add((reading, EX.timestamp, Literal(timestamp, datatype=XSD.dateTime)))
```

## 3. Flag Readings Exceeding the Configured Operating Limit

Because the high limit (`100 °C`) is stored in the graph with
`watr:hasVariableRange` and `s223:Aspect-HighLimit`, the outlier query works
without hard-coding any threshold:

```{code-cell} python
outliers = list(g.query("""
PREFIX : <urn:example/data-quality#>
PREFIX s223: <http://data.ashrae.org/standard223#>
PREFIX watr: <https://watermetadata.org/ontology/watr#>
SELECT ?reading ?value ?timestamp ?upper WHERE {
    ?property watr:hasVariableRange ?limit .
    ?limit s223:hasAspect s223:Aspect-HighLimit ;
           s223:hasValue ?upper .
    ?reading :forProperty ?property ;
             :value ?value ;
             :timestamp ?timestamp .
    FILTER (?value > ?upper)
}
ORDER BY ?timestamp
"""))
assert len(outliers) == 1 and outliers[0].reading == EX.raw4
for row in outliers:
    print(f"{row.timestamp}: {row.value}°C exceeds {row.upper}°C")
```

## 4. Compare Raw and Processed Series

```{code-cell} python
comparison = list(g.query("""
PREFIX : <urn:example/data-quality#>
SELECT ?kind ?value ?timestamp WHERE {
    VALUES (?property ?kind) {
        (:t1_temp "Raw")
        (:hourlyMean "Hourly mean")
        (:interpolated "Interpolated")
    }
    ?reading :forProperty ?property ;
             :value ?value ;
             :timestamp ?timestamp .
}
ORDER BY ?timestamp ?kind
"""))
assert len(comparison) == len(samples)
for row in comparison:
    print(f"{row.timestamp} | {row.kind}: {row.value}°C")
```

See [Data Quality and Processed Data](../model/data-quality.md) for the full
metadata vocabulary,
{download}`data-quality-temperature.ttl <../../examples/data-quality-temperature.ttl>`
for the validated Turtle model (including the observing `TemperatureSensor`),
and [Quickstart](../lifecycle/quickstart.md) for SHACL validation.
