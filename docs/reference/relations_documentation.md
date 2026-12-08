# Relations and Properties

RDF properties defined in the `watr:` namespace. See the [Data Model](../model/design-principles.md) for usage examples.

## achieves treatment objective

**Term:** `watr:achievesTreatmentObjective`

**Description:** Relates a process type to the treatment objective it achieves wherever it is performed. Used to derive an equipment's treatment objective from its process.

## has accuracy

**Term:** `watr:hasAccuracy`

**Description:** The `hasAccuracy` relation is used to link to a numerical `Property` whose value indicates the maximum expected deviation between the measured value and the true value in engineering units.

## has aggregation

**Term:** `watr:hasAggregation`

**Description:** The `hasAggregation` relation associates a property with water-specific aggregation semantics such as total, mean, maximum, or minimum.

## has bias

**Term:** `watr:hasBias`

**Description:** The `hasBias` relation is used to link to a numerical `Property` whose value indicates the systematic offset or drift in measurements relative to the true value.

## has calibration curve

**Term:** `watr:hasCalibrationCurve`

**Description:** The `hasCalibrationCurve` relation is used to link to a `Property` that describes the mathematical relationship or lookup table between raw sensor output and calibrated engineering units.

## has complete composition

**Term:** `watr:hasCompleteComposition`

**Description:** When true, the declared constituent fractions exhaust this medium's composition. Enables complement inference when all fractions share a mass or volume basis and percent units; omitted constituents must not be inferred as part of another constituent.

## has drop rate

**Term:** `watr:hasDropRate`

**Description:** The `hasDropRate` relation is used to link to a `Property` describes the amount of data points lost within a range of time due to latencies or other factors.

## has measurement range

**Term:** `watr:hasMeasurementRange`

**Description:** The `hasMeasurementRange` relation is used to link to a numerical `Property` whose value indicates the expected range of variation that can physically be measured, e.g. by a sensor.

## has numeric range

**Term:** `watr:hasNumericRange`

**Description:** The `hasNumericRange` relation is used to link to a numerical `Property` whose value indicates the span between the minimum and maximum measurable values in engineering units.

## has numeric resolution

**Term:** `watr:hasNumericResolution`

**Description:** The `hasNumericResolution` relation is used to link to a numerical `Property` whose value indicates the smallest distinguishable difference between two measured values in engineering units.

## has precision

**Term:** `watr:hasPrecision`

**Description:** The `hasPrecision` relation is used to link to a numerical `Property` whose value indicates the repeatability or reproducibility of measurements under identical conditions.

## has process

**Term:** `watr:hasProcess`

**Description:** Associates a water treatment process with the entity that performs it: a piece of Equipment, or an s223:System where the process is performed by the collection and by no individual member (backwashing, or a treatment train such as an MLE). See watr:ProcessBearerShape and watr:ProcessValueShape.

## has processed data

**Term:** `watr:hasProcessedData`

**Description:** The `hasProcessedData` relation is used to link to a `Property` that describes any data processing, filtering, or transformation applied to the raw measurement values.

## has response time

**Term:** `watr:hasResponseTime`

**Description:** The `hasResponseTime` relation is used to link to a numerical `Property` whose value indicates the time required for the sensor or measurement system to respond to a step change in the measured variable.

## has temporal range

**Term:** `watr:hasTemporalRange`

**Description:** The `hasTemporalRange` relation is used to link to a numerical `Property` whose value indicates the start and end times for which data has been recorded.

## has temporal resolution

**Term:** `watr:hasTemporalResolution`

**Description:** The `hasTemporalResolution` relation is used to link to a numerical `Property` whose value indicates the minimum time interval between successive measurements or data points.

## has treatment objective

**Term:** `watr:hasTreatmentObjective`

**Description:** Associates a piece of equipment or a system with the treatment objective it is intended to achieve. What it does to achieve that is watr:hasProcess.

## has variable range

**Term:** `watr:hasVariableRange`

**Description:** The `hasVariableRange` relation is used to link to a numerical `Property` whose value indicates the expected range of variation for the measured variable under normal operating conditions.

## includes process

**Term:** `watr:includesProcess`

**Description:** Relates a compound process to a constituent process that a system performing it is expected to carry out, typically through a member. Used to check coverage, not validity.

## targets constituent

**Term:** `watr:targetsConstituent`

**Description:** Relates a treatment objective to the constituent it removes, converts or controls. An explicit target takes precedence over ancestor targets; without one, use the nearest declaring ancestor on each inheritance branch. See the constituent query in docs/lifecycle/querying.md.
