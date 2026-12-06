# Roles and Data-Processing Enumerations

Installation roles (`watr:Role-*`), aggregation semantics (`watr:Aggregation-*`), and data-processing aspects (`watr:DataProcessing-*`) defined in `ontology/enumerationkinds.ttl`.

## Absolute Error

**Term:** `watr:Error-AbsoluteError`

**Description:** Absolute difference between measured and true/reference value

**Superclasses:** `watr:DataProcessing-ErrorMetrics`

## Accuracy Metrics

**Term:** `watr:DataProcessing-AccuracyMetrics`

**Description:** Combined accuracy measures (precision and trueness)

**Superclasses:** `watr:EnumerationKind-DataProcessing`

## Aerobic

**Term:** `watr:Role-Aerobic`

**Description:** The zone is commissioned to run in an aerobic regime, with dissolved oxygen present. A design claim, not a reading: a basin whose blowers are off still carries it.

**Superclasses:** `s223:EnumerationKind-Role`

## Aggregate

**Term:** `watr:DataProcessing-Aggregate`

**Description:** Parent class for aggregation functions that combine multiple data points

**Superclasses:** `watr:EnumerationKind-DataProcessing`

## Aggregation

**Term:** `watr:EnumerationKind-Aggregation`

**Description:** EnumerationKind for aggregation semantics carried by a property, such as total, mean, maximum, or minimum.

**Superclasses:** `s223:EnumerationKind-Aspect`

## Anaerobic

**Term:** `watr:Role-Anaerobic`

**Description:** The zone is commissioned to run in an anaerobic regime, without dissolved oxygen or nitrate.

**Superclasses:** `s223:EnumerationKind-Role`

## Anoxic

**Term:** `watr:Role-Anoxic`

**Description:** The zone is commissioned to run in an anoxic regime, without dissolved oxygen and with nitrate present.

**Superclasses:** `s223:EnumerationKind-Role`

## Backward Fill

**Term:** `watr:Interpolation-BackwardFill`

**Description:** Propagate next valid observation backward to fill gaps

**Superclasses:** `watr:DataProcessing-Interpolation`

## Bias

**Term:** `watr:Error-Bias`

**Description:** Systematic deviation from true value (trueness measure)

**Superclasses:** `watr:DataProcessing-ErrorMetrics`

## Coefficient of Variation

**Term:** `watr:Precision-CoefficientOfVariation`

**Description:** Ratio of standard deviation to mean (relative precision)

**Superclasses:** `watr:DataProcessing-PrecisionMetrics`

## Confidence Interval

**Term:** `watr:Precision-ConfidenceInterval`

**Description:** Range within which true value likely falls with specified confidence level

**Superclasses:** `watr:DataProcessing-PrecisionMetrics`

## Containment

**Term:** `watr:Role-Containment`

**Description:** The equipment confines a spill or an off-specification stream to keep it out of the rest of the plant.

**Superclasses:** `s223:EnumerationKind-Role`

## Count

**Term:** `watr:Aggregate-Count`

**Description:** Count of data points

**Superclasses:** `watr:DataProcessing-Aggregate`

## Count

**Term:** `watr:Aggregation-Count`

**Description:** The associated property represents a count over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## DataProcessing

**Term:** `watr:EnumerationKind-DataProcessing`

**Description:** This EnumerationKind describes methods of data processing, aggregation, or imputation

**Superclasses:** `s223:EnumerationKind`

## Decimal Scaling

**Term:** `watr:Normalization-Decimal`

**Description:** Normalize by moving the decimal point of values

**Superclasses:** `watr:DataProcessing-Normalization`

## Detention

**Term:** `watr:Role-Detention`

**Description:** The equipment holds flow for a designed interval, typically to allow a reaction or settling to complete.

**Superclasses:** `s223:EnumerationKind-Role`

## Downsampling

**Term:** `watr:Synchronization-Downsampling`

**Description:** Decrease the sampling frequency of data to a lower rate

**Superclasses:** `watr:DataProcessing-Synchronization`

## Equalization

**Term:** `watr:Role-Equalization`

**Description:** The equipment buffers variation in flow or load so that the processes downstream of it see a steadier stream.

**Superclasses:** `s223:EnumerationKind-Role`

## Error Metrics

**Term:** `watr:DataProcessing-ErrorMetrics`

**Description:** Parent class for error and uncertainty measurements

**Superclasses:** `watr:EnumerationKind-DataProcessing`

## Expanded Uncertainty

**Term:** `watr:Accuracy-ExpandedUncertainty`

**Description:** Total uncertainty multiplied by coverage factor

**Superclasses:** `watr:DataProcessing-AccuracyMetrics`

## Extended

**Term:** `watr:Role-Extended`

**Description:** The equipment is operated at an extended solids retention time.

**Superclasses:** `s223:EnumerationKind-Role`

## Feed

**Term:** `watr:Role-Feed`

**Description:** A connection point that admits the stream a process acts on.

**Superclasses:** `s223:EnumerationKind-Role`

## Filter

**Term:** `watr:DataProcessing-Filter`

**Description:** Parent class for filtering methods to remove outliers or unwanted data points

**Superclasses:** `watr:EnumerationKind-DataProcessing`

## Forward Fill

**Term:** `watr:Interpolation-ForwardFill`

**Description:** Propagate last valid observation forward to fill gaps

**Superclasses:** `watr:DataProcessing-Interpolation`

## Interpolation

**Term:** `watr:DataProcessing-Interpolation`

**Description:** Parent class for interpolation methods to estimate values between known data points

**Superclasses:** `watr:EnumerationKind-DataProcessing`

## Linear Interpolation

**Term:** `watr:Interpolation-Linear`

**Description:** Linear interpolation between two adjacent data points

**Superclasses:** `watr:DataProcessing-Interpolation`

## Maximum

**Term:** `watr:Aggregate-Max`

**Description:** Maximum value from data points

**Superclasses:** `watr:DataProcessing-Aggregate`

## Maximum

**Term:** `watr:Aggregation-Max`

**Description:** The associated property represents the maximum value over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Mean

**Term:** `watr:Aggregate-Mean`

**Description:** Arithmetic mean (average) of data points

**Superclasses:** `watr:DataProcessing-Aggregate`

## Mean

**Term:** `watr:Aggregation-Mean`

**Description:** The associated property represents the arithmetic mean over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Mean Absolute Error (MAE)

**Term:** `watr:Error-MeanAbsoluteError`

**Description:** Average of absolute errors across multiple measurements

**Superclasses:** `watr:DataProcessing-ErrorMetrics`

## Mean Absolute Percentage Error (MAPE)

**Term:** `watr:Error-MeanAbsolutePercentageError`

**Description:** Average of absolute percentage errors

**Superclasses:** `watr:DataProcessing-ErrorMetrics`

## Mean Squared Error (MSE)

**Term:** `watr:Error-MeanSquaredError`

**Description:** Average of squared errors

**Superclasses:** `watr:DataProcessing-ErrorMetrics`

## Median

**Term:** `watr:Aggregate-Median`

**Description:** Middle value of sorted data points

**Superclasses:** `watr:DataProcessing-Aggregate`

## Median

**Term:** `watr:Aggregation-Median`

**Description:** The associated property represents the median value over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Min-Max Normalization

**Term:** `watr:Normalization-MinMax`

**Description:** Scale data to a fixed range, typically [0, 1]

**Superclasses:** `watr:DataProcessing-Normalization`

## Minimum

**Term:** `watr:Aggregate-Min`

**Description:** Minimum value from data points

**Superclasses:** `watr:DataProcessing-Aggregate`

## Minimum

**Term:** `watr:Aggregation-Min`

**Description:** The associated property represents the minimum value over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Mode

**Term:** `watr:Aggregate-Mode`

**Description:** Most frequently occurring value in data points

**Superclasses:** `watr:DataProcessing-Aggregate`

## Mode

**Term:** `watr:Aggregation-Mode`

**Description:** The associated property represents the most frequently occurring value over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Nearest Neighbor

**Term:** `watr:Interpolation-NearestNeighbor`

**Description:** Use the value of the nearest known data point

**Superclasses:** `watr:DataProcessing-Interpolation`

## NitrogenRemoval (deprecated role)

**Term:** `watr:Role-NitrogenRemoval`

**Deprecated:** Replaced by `watr:TreatmentObjective-NitrogenRemoval`.

**Description:** Deprecated objective designation formerly modeled as a role; use TreatmentObjective-NitrogenRemoval.

## Normalization

**Term:** `watr:DataProcessing-Normalization`

**Description:** Parent class for normalization methods to scale data to a standard range

**Superclasses:** `watr:EnumerationKind-DataProcessing`

## NutrientRemoval (deprecated role)

**Term:** `watr:Role-NutrientRemoval`

**Deprecated:** Replaced by `watr:TreatmentObjective-NutrientRemoval`.

**Description:** Deprecated objective designation formerly modeled as a role; use TreatmentObjective-NutrientRemoval.

## Percent Recovery

**Term:** `watr:Accuracy-PercentRecovery`

**Description:** Ratio of measured to known value (for spike/recovery tests)

**Superclasses:** `watr:DataProcessing-AccuracyMetrics`

## Percentile

**Term:** `watr:Aggregation-Percentile`

**Description:** The associated property represents the percentile value over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Permeate

**Term:** `watr:Role-Permeate`

**Description:** A connection point carrying the stream that has passed through a membrane.

**Superclasses:** `s223:EnumerationKind-Role`

## PhosphorusRemoval (deprecated role)

**Term:** `watr:Role-PhosphorusRemoval`

**Deprecated:** Replaced by `watr:TreatmentObjective-PhosphorusRemoval`.

**Description:** Deprecated objective designation formerly modeled as a role; use TreatmentObjective-PhosphorusRemoval.

## Polynomial Interpolation

**Term:** `watr:Interpolation-Polynomial`

**Description:** Polynomial interpolation using multiple data points

**Superclasses:** `watr:DataProcessing-Interpolation`

## Posttreatment

**Term:** `watr:Role-Posttreatment`

**Description:** The equipment sits after the main treatment train and conditions the effluent for discharge or reuse.

**Superclasses:** `s223:EnumerationKind-Role`

## Precision Metrics

**Term:** `watr:DataProcessing-PrecisionMetrics`

**Description:** Metrics for precision and repeatability measurements

**Superclasses:** `watr:EnumerationKind-DataProcessing`

## Pretreatment

**Term:** `watr:Role-Pretreatment`

**Description:** The equipment sits ahead of the main treatment train and conditions the influent for it.

**Superclasses:** `s223:EnumerationKind-Role`

## Primary

**Term:** `watr:Role-Primary`

**Description:** Primary treatment: the equipment belongs to the stage that removes settleable and floatable solids ahead of biological treatment. Not to be confused with s223:Role-Primary, which denotes a primary loop.

**Superclasses:** `s223:EnumerationKind-Role`

## R-Squared

**Term:** `watr:Accuracy-RSquared`

**Description:** Coefficient of determination for calibration curves

**Superclasses:** `watr:DataProcessing-AccuracyMetrics`

## Range

**Term:** `watr:Aggregate-Range`

**Description:** Difference between maximum and minimum values

**Superclasses:** `watr:DataProcessing-Aggregate`

## Range

**Term:** `watr:Aggregation-Range`

**Description:** The associated property represents the difference between maximum and minimum over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Relative Error

**Term:** `watr:Error-RelativeError`

**Description:** Error expressed as a percentage of the true/reference value

**Superclasses:** `watr:DataProcessing-ErrorMetrics`

## Repeatability Standard Deviation

**Term:** `watr:Precision-RepeatabilityStdDev`

**Description:** Standard deviation under repeatability conditions (same operator, equipment, short time)

**Superclasses:** `watr:DataProcessing-PrecisionMetrics`

## Reproducibility Standard Deviation

**Term:** `watr:Precision-ReproducibilityStdDev`

**Description:** Standard deviation under reproducibility conditions (different operators, equipment, time)

**Superclasses:** `watr:DataProcessing-PrecisionMetrics`

## Resampling

**Term:** `watr:Synchronization-Resampling`

**Description:** Resample data to a different frequency or time interval

**Superclasses:** `watr:DataProcessing-Synchronization`

## Retention

**Term:** `watr:Role-Retention`

**Description:** The equipment holds flow to attenuate a peak, typically stormwater, and releases it at a controlled rate.

**Superclasses:** `s223:EnumerationKind-Role`

## Role-Backwash

**Term:** `watr:Role-Backwash`

**Deprecated:** Replaced by `watr:Process-Backwashing`.

**Description:** Deprecated. Model backwashing as watr:hasProcess watr:Process-Backwashing on the equipment or system that performs it.

**Superclasses:** `s223:EnumerationKind-Role`

## Role-Drain

**Term:** `watr:Role-Drain`

**Description:** A connection point that empties a vessel below its working level, for maintenance or solids removal.

**Superclasses:** `s223:Role-Discharge`

## Role-MakeUp

**Term:** `watr:Role-MakeUp`

**Description:** A connection point that admits water to replace what a process consumes or loses.

**Superclasses:** `s223:EnumerationKind-Role`

## Role-Overflow

**Term:** `watr:Role-Overflow`

**Description:** A connection point that discharges liquid above a tank's working level.

**Superclasses:** `s223:Role-Discharge`

## Root Mean Squared Error (RMSE)

**Term:** `watr:Error-RootMeanSquaredError`

**Description:** Square root of MSE, in same units as measurements

**Superclasses:** `watr:DataProcessing-ErrorMetrics`

## Runtime

**Term:** `watr:EnumerationKind-Runtime`

**Description:** An enumeration kind describing the accumulated operating time of a piece of equipment.

**Superclasses:** `s223:EnumerationKind`

## Secondary

**Term:** `watr:Role-Secondary`

**Description:** Secondary treatment: the equipment belongs to the stage that removes biodegradable organics and suspended solids, typically biologically. Not to be confused with s223:Role-Secondary, which denotes a secondary loop.

**Superclasses:** `s223:EnumerationKind-Role`

## SolidsHandling (deprecated role)

**Term:** `watr:Role-SolidsHandling`

**Deprecated:** Replaced by `watr:TreatmentObjective-VolumeReduction`.

**Description:** Deprecated objective designation formerly modeled as a role; use TreatmentObjective-VolumeReduction.

## Spline Interpolation

**Term:** `watr:Interpolation-Spline`

**Description:** Cubic spline interpolation for smooth curves

**Superclasses:** `watr:DataProcessing-Interpolation`

## Stabilization (deprecated role)

**Term:** `watr:Role-Stabilization`

**Deprecated:** Replaced by `watr:TreatmentObjective-Stabilization`.

**Description:** Deprecated objective designation formerly modeled as a role; use TreatmentObjective-Stabilization.

## Standard Deviation

**Term:** `watr:Aggregate-StdDev`

**Description:** Standard deviation of data points

**Superclasses:** `watr:DataProcessing-Aggregate`

## Standard Deviation

**Term:** `watr:Aggregation-StandardDeviation`

**Description:** The associated property represents the standard deviation over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Stepfeed

**Term:** `watr:Role-Stepfeed`

**Description:** The equipment is fed at multiple points along its length rather than only at its head.

**Superclasses:** `s223:EnumerationKind-Role`

## Storage

**Term:** `watr:Role-Storage`

**Description:** The equipment holds water or sludge for later use rather than acting on it.

**Superclasses:** `s223:EnumerationKind-Role`

## Sum

**Term:** `watr:Aggregate-Sum`

**Description:** Sum of all data points

**Superclasses:** `watr:DataProcessing-Aggregate`

## Sum

**Term:** `watr:Aggregation-Sum`

**Description:** The associated property represents the sum over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Synchronization

**Term:** `watr:DataProcessing-Synchronization`

**Description:** Parent class for synchronization methods to align data from multiple sources to common time intervals

**Superclasses:** `watr:EnumerationKind-DataProcessing`

## Tertiary

**Term:** `watr:Role-Tertiary`

**Description:** Tertiary treatment: the equipment belongs to the polishing stage downstream of secondary treatment, for residual solids, nutrients or specific constituents.

**Superclasses:** `s223:EnumerationKind-Role`

## Time Alignment

**Term:** `watr:Synchronization-TimeAlignment`

**Description:** Align data points from different sources to common timestamps

**Superclasses:** `watr:DataProcessing-Synchronization`

## Total

**Term:** `watr:Aggregation-Total`

**Description:** The associated property represents the total amount of the characterized quantity or substance.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Total Uncertainty

**Term:** `watr:Accuracy-TotalUncertainty`

**Description:** Combined standard uncertainty from all sources

**Superclasses:** `watr:DataProcessing-AccuracyMetrics`

## Upsampling

**Term:** `watr:Synchronization-Upsampling`

**Description:** Increase the sampling frequency of data to a higher rate

**Superclasses:** `watr:DataProcessing-Synchronization`

## Variance

**Term:** `watr:Aggregate-Variance`

**Description:** Variance of data points

**Superclasses:** `watr:DataProcessing-Aggregate`

## Variance

**Term:** `watr:Aggregation-Variance`

**Description:** The associated property represents the variance over an aggregation scope.

**Superclasses:** `watr:EnumerationKind-Aggregation`

## Z-Score Normalization

**Term:** `watr:Normalization-ZScore`

**Description:** Standardize data to have mean=0 and standard deviation=1

**Superclasses:** `watr:DataProcessing-Normalization`
