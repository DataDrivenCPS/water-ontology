# Data Quality and Processed Data

A sensor reading is only as useful as what you know about it: What range can
the instrument physically measure? What values are normal during operation? How
often does it sample, how accurate is it, and is a series the raw reading or a
24-hour rolling maximum?

WaTr captures this metadata on `s223:QuantifiableProperty` (and, for physical
measurement range, also directly on `s223:Sensor`). It serves two related jobs:

1. **Characterizing a measurement** (resolution, range, accuracy, precision,
   bias, drop rate, response time, calibration curve).
2. **Linking a raw property to derived/processed series** (means, daily maxima,
   percentiles, interpolated or normalized streams) and recording how each was
   produced.

## Starting Simple: Adding Limits and a Derived Series

Every data-quality quantity in WaTr is itself an `s223:QuantifiableProperty`
carrying its own `qudt:hasQuantityKind`, `qudt:hasUnit`, and `s223:hasValue`
(rather than a bare number). That way, limits, drop rates, and sampling
intervals can be queried and unit-converted just like any other measurement.

Here is a raw temperature reading annotated with a normal operating upper limit
(`100 °C`), an expected drop rate, and a derived hourly mean:

```turtle
@prefix : <urn:example/data-quality#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix quantitykind: <http://qudt.org/vocab/quantitykind/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:t1_temp a s223:QuantifiableObservableProperty ;
    rdfs:label "Raw temperature" ;
    qudt:hasQuantityKind quantitykind:Temperature ;
    qudt:hasUnit unit:DEG_C ;
    watr:hasVariableRange :upperLimit ;
    watr:hasDropRate :dropRate ;
    watr:hasProcessedData :hourlyMean .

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
```

See {download}`data-quality-temperature.ttl <../../examples/data-quality-temperature.ttl>`
for the complete validated model (including the observing `TemperatureSensor`),
and [Data Quality & Outlier Detection](../patterns/data-quality-walkthrough.md)
for a hands-on Python/SPARQL walkthrough.

## Characterizing a Measurement

WaTr defines 12 relations on `s223:QuantifiableProperty` grouped into four
categories. Each points to another `s223:QuantifiableProperty`:

| Category | Predicate | Meaning |
| --- | --- | --- |
| **Measurement** | `watr:hasTemporalResolution` | Minimum time interval between successive samples |
| | `watr:hasNumericResolution` | Smallest distinguishable difference in engineering units |
| | `watr:hasResponseTime` | Time to respond to a step change |
| | `watr:hasCalibrationCurve` | Relationship or lookup table between raw output and calibrated units |
| **Range** | `watr:hasMeasurementRange` | Physical min/max the sensor can measure (also allowed directly on `s223:Sensor`) |
| | `watr:hasVariableRange` | Expected min/max during normal process operation |
| | `watr:hasNumericRange` | Span between minimum and maximum recorded values |
| | `watr:hasTemporalRange` | Start and end span of recorded data |
| **Error & uncertainty** | `watr:hasAccuracy` | Maximum expected deviation from the true value |
| | `watr:hasPrecision` | Repeatability or reproducibility under identical conditions |
| | `watr:hasBias` | Systematic offset or drift relative to the true value |
| **Availability** | `watr:hasDropRate` | Number of samples lost per unit time |

Keeping these relations separate lets applications ask distinct questions:
`hasMeasurementRange` tells you whether a sensor has saturated its hardware
limits, while `hasVariableRange` tells you whether a reading is outside normal
operating bounds.

## Linking Raw Data to Processed and Aggregated Series

A raw measurement and its hourly mean or 24-hour maximum are different
quantities with different uncertainty and resolution. Rather than overwriting
the raw property, link from the raw property to each derived series with
**`watr:hasProcessedData`**. Each derived property can then carry its own
resolution, external historian reference, and quality metadata.

Two vocabularies describe *how* a derived property was produced:

### 1. Aggregation Semantics (`watr:hasAggregation`)

Use **`watr:hasAggregation`** (at most one per property) with a term from
`watr:EnumerationKind-Aggregation` to declare what an aggregated series
represents to downstream consumers:

- `watr:Aggregation-Total`, `-Mean`, `-Median`, `-Max`, `-Min`, `-Sum`,
  `-Count`, `-Range`, `-Mode`, `-Variance`, `-StandardDeviation`, and
  `-Percentile`.

For a specific percentile (such as a 95th-percentile regulatory reporting
series), instantiate `watr:Aggregation-Percentile`:

```turtle
:organics_property watr:hasProcessedData :organics_95th_percentile .

:organics_95th_percentile a s223:QuantifiableObservableProperty ;
    rdfs:label "95th Percentile Organics Concentration" ;
    s223:ofMedium s223:Fluid-Water ;
    s223:ofSubstance watr:Constituent-Organics ;
    watr:hasTemporalResolution :rolling_window_24h ;
    watr:hasAggregation :Percentile-95 ;
    qudt:hasQuantityKind quantitykind:MassConcentration ;
    qudt:hasUnit unit:MilliGM-PER-L .

:Percentile-95 a watr:Aggregation-Percentile ;
    rdfs:label "95th Percentile" .
```

See {download}`aggregation-organics-sensor.ttl <../../examples/aggregation-organics-sensor.ttl>`
and {download}`percentile-organics-sensor.ttl <../../examples/percentile-organics-sensor.ttl>`.

### 2. Data-Processing Methods (`s223:hasAspect` + `watr:EnumerationKind-DataProcessing`)

Use `s223:hasAspect` with terms beneath `watr:EnumerationKind-DataProcessing`
to tag the processing pipeline or quality metric applied to a property:

| Family | Parent class | Built-in values |
| --- | --- | --- |
| **Aggregation** | `watr:DataProcessing-Aggregate` | `Aggregate-Mean`, `-Median`, `-Max`, `-Min`, `-Sum`, `-Count`, `-StdDev`, `-Variance`, `-Range`, `-Mode` |
| **Interpolation** | `watr:DataProcessing-Interpolation` | `Interpolation-Linear`, `-Spline`, `-Polynomial`, `-NearestNeighbor`, `-ForwardFill`, `-BackwardFill` |
| **Normalization** | `watr:DataProcessing-Normalization` | `Normalization-MinMax`, `-ZScore`, `-Decimal` |
| **Synchronization** | `watr:DataProcessing-Synchronization` | `Synchronization-Resampling`, `-Upsampling`, `-Downsampling`, `-TimeAlignment` |
| **Filtering** | `watr:DataProcessing-Filter` | *(base class; define custom filter subclasses beneath it)* |
| **Error metrics** | `watr:DataProcessing-ErrorMetrics` | `Error-AbsoluteError`, `-RelativeError`, `-MeanAbsoluteError`, `-MeanSquaredError`, `-RootMeanSquaredError`, `-MeanAbsolutePercentageError`, `-Bias` |
| **Precision metrics** | `watr:DataProcessing-PrecisionMetrics` | `Precision-RepeatabilityStdDev`, `-ReproducibilityStdDev`, `-CoefficientOfVariation`, `-ConfidenceInterval` |
| **Accuracy metrics** | `watr:DataProcessing-AccuracyMetrics` | `Accuracy-TotalUncertainty`, `-ExpandedUncertainty`, `-PercentRecovery`, `-RSquared` |

```{note}
These annotations **describe** processing and limits rather than computing
averages or certifying permit compliance. Validation currently checks that each
relation points to a `QuantifiableProperty` (and that `watr:hasAggregation` has
at most one `EnumerationKind-Aggregation` value); it does not currently check
unit agreement between limits and readings. If you need stricter data-quality
checks, [open an issue](https://github.com/DataDrivenCPS/water-ontology/issues).
```
