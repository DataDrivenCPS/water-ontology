# Inference and Validation

WaTr uses **SHACL** (Shapes Constraint Language) and **SHACL-AF** (SHACL
Advanced Features) rules to do two complementary jobs:

1. **Inference** materializes implied facts—expanding shorthand `s223:cnx`
   connections, filling in processes and objectives required by equipment
   classes, deriving objectives from processes, and computing missing
   composition remainders.
2. **Validation** checks that your model satisfies both ASHRAE 223P's
   structural rules and WaTr's water-treatment constraints.

Always run inference **before** querying a WaTr model: a triplestore loaded
from raw Turtle contains only what you wrote explicitly, not class defaults or
expanded topology links.

## What Inference Adds

When you run a SHACL-AF-capable engine (such as `shifty.infer`), five groups of
rules fire to a fixed point:

| Rule / source | What it materializes |
| --- | --- |
| **S223 topology rules** (`s223:ConnectableShape`, etc.) | Expands shorthand `s223:cnx` links into directional `s223:hasConnectionPoint`, `s223:isConnectionPointOf`, `s223:connectsThrough`, `s223:connectsAt`, `s223:connectsFrom`, and `s223:connectsTo`. |
| **`watr:ClassDefaultsRule`** (`class-defaults.ttl`) | For every `s223:Equipment` instance, copies each single-class `sh:qualifiedValueShape` requirement on `watr:hasProcess` or `watr:hasTreatmentObjective` from its class and ancestors—unless a stated value already satisfies it (including a more specific subclass). Does not run on `s223:System`, and cannot choose between alternatives (e.g., MF vs. UF on `MembraneBioreactor`) or fill unparameterized requirements (e.g., bare `watr:Thickener`). |
| **`watr:ProcessObjectiveRule`** (`class-defaults.ttl`) | For any equipment or `s223:System` carrying `watr:hasProcess`, adds `watr:hasTreatmentObjective` for every `watr:achievesTreatmentObjective` declared on that process or any of its ancestors. Runs in one direction only—never infers a process from an objective. |
| **`watr:CompositionComplementRule`** (`substances.ttl`) | On a medium asserting `watr:hasCompleteComposition true` where all `s223:composedOf` fractions share a mass or volume basis in `unit:PERCENT`, if **exactly one** fraction omits `s223:hasValue` (and no quantified fraction is a low/high-limit range or duplicate constituent, and the remainder is non-negative), infers `s223:hasValue` as `100 - sum(others)`. |
| **`watr:Pump` & `watr:Filter` reflection rules** (`equipment.ttl`) | Types a `watr:Pump` as `s223:Pump` when it conforms to `s223:Pump`, and types a `watr:Filter` as `s223:Filter` when it conforms to `s223:Filter`. See [S223 Workarounds](#s223-workarounds-pumps-and-filters) below. |

What inference currently leaves explicit:
- It does not infer `s223:hasRole` from equipment type, process, or sensor
  readings.
- It does not copy a contained component's or `EquipmentRegion`'s processes up
  to its parent equipment, or down from parent to child.
- It does not copy `s223:composedOf` fractions down `rdfs:subClassOf` between
  media classes.

## Severity Levels

SHACL validation findings carry one of three severities:

- **`sh:Violation`** — A mandatory structural or domain rule is broken and the
  model must be fixed (for example, a clarifier missing its sludge outlet, an
  objective stated without a process, incompatible media on a pipe, or
  constituent percentages exceeding 100%).
- **`sh:Warning`** — The description is incomplete or worth reviewing (for
  example, an `s223:System` claiming `Process-A2O` when no member performs
  recirculation, a local constituent-removal objective that names no
  constituent, or an `ObservableProperty` with no observing sensor).
- **`sh:Info`** — Advisory information that is often intentional (for example,
  an unconnected boundary port at the edge of the modeled plant, or a sludge
  pump / air-scoured filter relying on a WaTr S223 workaround).

The caller chooses which severity fails validation. In this repository's test
suite (`tests/test_examples.py` and `tests/test_nonconforming_examples.py`),
conforming examples must have **zero warnings and zero violations** (Info is
allowed), and nonconforming examples must trigger at least one violation.

## What Validation Checks

### Treatment Function and Vocabulary Guards (`watr.ttl`)

| Shape | Severity | What it enforces |
| --- | --- | --- |
| `watr:ProcessBearerShape` | Violation | `watr:hasProcess` and `watr:hasTreatmentObjective` may only be asserted on `s223:Equipment` or `s223:System` (not spaces, pipes, etc.). Implemented as a shape rather than `rdfs:domain` so invalid subjects are rejected instead of being inferred as equipment. |
| `watr:ProcessValueShape` | Violation | Every object of `watr:hasProcess` must be a `watr:Process` (rejects putting an objective on `hasProcess`). |
| `watr:TreatmentObjectiveValueShape` | Violation | Every object of `watr:hasTreatmentObjective` must be a `watr:TreatmentObjective` (rejects putting a process on `hasTreatmentObjective`). |
| `watr:TreatmentObjectiveRequiresProcessShape` | Violation | Anything asserting `watr:hasTreatmentObjective` must also carry at least one `watr:hasProcess` (checked after inference, so class-supplied processes count). |
| `watr:ConstituentTargetValueShape` | Violation | Every object of `watr:targetsConstituent` must be an `s223:Medium-Constituent`. |
| `watr:ConstituentRemovalTargetShape` | Warning | Warns when a `TreatmentObjective-ConstituentRemoval` instance in a plant model neither declares `watr:targetsConstituent` nor inherits one from an ancestor. |
| `watr:SystemProcessCoverageShape` | Warning | Checks every `s223:System` claiming a compound process: every `watr:includesProcess` step (including inherited steps) must be performed by the system itself, a direct or nested member (`s223:hasMember*`), or equipment/regions contained inside a member (`s223:contains*`). |
| `watr:Process` & `watr:TreatmentObjective` | Violation | Any local process or objective instance must carry `rdfs:label` and `rdfs:comment`. |

### Equipment, Ports, and Regions (`equipment.ttl`)

- **Tanks, reactors, and separation tanks:** `Tank` requires at least one fluid
  port, and any `Role-Drain` or `Role-Overflow` port must be a fluid outlet.
  `Reactor` requires a fluid inlet and a non-drain fluid outlet, and any
  recirculating/return port must be a fluid outlet. `SeparationTank` requires
  at least two fluid outlets. `SequencingBatchReactor` adds a sludge outlet.
- **Clarifiers and gravity thickeners (`watr:LiquidSludgeOutletShape`):**
  Requires at least one `s223:Fluid-Water` outlet and at least one separate
  `watr:Fluid-Sludge` outlet (both violations). Because sludge is an
  `s223:Mix-Fluid` rather than `s223:Fluid-Water`, a sludge port never
  satisfies the water-outlet check.
- **Regime roles:** `AerationBasin` requires `Role-Aerobic` or `Role-Anoxic`;
  `MixingBasin` requires `Role-Anoxic` or `Role-Anaerobic` (both violations).
- **Functional regions (`watr:EquipmentRegion`):** Must have exactly one direct
  parent `s223:Equipment` through `s223:contains`, an acyclic containment chain
  ending at non-region equipment, at least one `watr:hasProcess`, and at least
  one `s223:hasConnectionPoint` (all violations).
- **Class-required processes and objectives:** Checked as violations after
  `ClassDefaultsRule` runs; they fail if inference is turned off (`infer=False`)
  or if the class requires a choice inference cannot make (e.g., bare
  `watr:Thickener`, `watr:DisinfectionUnit`, or `watr:MembraneBioreactor`
  without specifying microfiltration or ultrafiltration).

### Media and Stream Composition (`substances.ttl` & S223)

- **S223 medium compatibility (Violation):** Connected connection points and
  connections must carry compatible media (sharing at least one constituent for
  mixtures).
- **`watr:CompositionFractionBoundsShape` & `watr:CompositionIntervalShape`
  (Violation):** Every constituent percentage must be in `[0, 100]`, and a
  single constituent cannot have conflicting exact values or inverted bounds
  (`low > high`).
- **`watr:CompositionPercentageShape` (Violation):** On any common mass or
  volume basis in `unit:PERCENT`, exact values plus the tightest declared lower
  bounds of ranges cannot exceed 100%.
- **`watr:CompleteCompositionShape` (Violation):** When
  `watr:hasCompleteComposition true` is asserted, declared fractions (or range
  upper bounds) on a common basis must be able to total 100%.

### Data Quality (`watr.ttl`)

- Every data-quality relation (`hasTemporalResolution`, `hasVariableRange`,
  `hasAccuracy`, `hasProcessedData`, etc.) on `s223:QuantifiableProperty` (and
  `hasMeasurementRange` on `s223:Sensor`) must point to an
  `s223:QuantifiableProperty` (Violation).
- `watr:hasAggregation` allows at most one value, which must be a
  `watr:EnumerationKind-Aggregation` (Violation).

## S223 Workarounds: Pumps and Filters

Two WaTr classes sit *beside* their S223 counterparts rather than subclassing
them directly, because SHACL subclasses cannot relax constraints inherited from
a parent shape:

1. **`watr:Pump` vs. `s223:Pump`:** ASHRAE 223P's `s223:Pump` only permits
   water, oil, or refrigerant—flagging sludge and mixed-liquor pumps.
   `watr:Pump` instead accepts any `s223:Mix-Fluid` (or refrigerant) and checks
   compatible media across non-electrical ports (Violation) and fluid
   inlet/outlet presence (Warning, matching S223). A SHACL-AF triple rule
   reflects conforming pumps onto `s223:Pump`; sludge pumps are not typed
   `s223:Pump` and receive a `sh:Info` workaround notice.
2. **`watr:Filter` vs. `s223:Filter`:** ASHRAE 223P's `s223:Filter` requires
   every pair of ports to carry compatible media, which rejects air-scoured
   filters and powered membrane units. `watr:Filter` checks S223's three
   incompatible-medium rules while skipping air and electrical ports, requires
   a non-air/non-electrical liquid inlet and outlet plus a `Process-Filtration`
   (all Violations), and reflects conforming filters onto `s223:Filter`. The
   `watr:Filter` shape carries `sh:order 1` so its reflection rule sees the
   `s223:cnx` links inferred by `s223:ConnectableShape` at order 0. Filters
   with air or electrical ports are not typed `s223:Filter` and receive a
   `sh:Info` workaround notice.

In both cases, S223 queries for `s223:Pump` or `s223:Filter` still match
ordinary water pumps and cartridge filters, while WaTr queries for `watr:Pump`
or `watr:Filter` match everything (since `s223:Pump` and `s223:Filter` are
declared subclasses of `watr:Pump` and `watr:Filter`).

## Current Validation Scope

WaTr's built-in SHACL shapes currently focus on topology, typing, and
structural consistency. They do **not** currently:
- Verify hydraulic or mass balances across equipment or pipes,
- Model or check chemical reaction stoichiometry or biological conversion rates,
- Check whether a specific pump is hydraulically suitable for a given sludge,
- Enforce a closed allowlist of which extra processes an equipment class may
  perform,
- Cross-check `s223:hasRole` against momentary sensor readings (roles describe
  commissioned use, so low dissolved oxygen does not invalidate
  `watr:Role-Aerobic`),
- Check unit agreement between a sensor property and its data-quality limit
  properties, or verify that a processed property was computed from its raw
  source,
- Flag use of deprecated terms (use `scripts/check_watr_terms.py` to check for
  undefined `watr:` terms, and inspect `owl:deprecated` in the ontology).

Some of these—like real-time permit compliance—belong in downstream analytics
rather than the metadata schema, while others are simply not yet implemented.
If you have a use case for additional modeling or validation rules, please
[open an issue](https://github.com/DataDrivenCPS/water-ontology/issues) so we
can look into adding them.
