# Design Principles

A water treatment plant changes over time, uses equipment from many vendors,
and stores its operational information across separate engineering documents
and control systems. WaTr is designed around a small set of principles that
keep plant models portable, machine-checkable, and easy to query.

## Unify Physical, Process, and Telemetry Metadata

WaTr captures four complementary views of a treatment plant in one graph:

1. **Physical topology (from P&IDs):** what equipment exists, what components
   sit inside it, and how pipes or channels connect them.
2. **Treatment function (from PFDs):** what physical, chemical, or biological
   processes each unit performs, what treatment objective it serves, and what
   stage or regime it is commissioned for.
3. **Stream media and composition:** what flows through each pipe or port
   (freshwater, seawater, brine, sludge) and which constituents it carries.
4. **Telemetry and characteristics (from SCADA, historians, and datasheets):**
   sensor observations, control setpoints, rated equipment properties, links to
   external time-series storage, and data-quality metadata.

A WaTr model does **not** store real-time sensor streams or 3D geometry. It
stores the *meaning* and *structure* of the plant and links properties out to
the SCADA points or historians that hold the measurements.

## Separate What Something Is from What It Does and Where It Sits

In water treatment, the same kind of tank can perform different jobs, and the
same job can be performed by different machines:

- A settling tank can clarify drinking water in one plant and thicken sludge in
  another.
- Disinfection can be achieved by chlorination, UV irradiation, or ozonation.
- Two identical clarifiers can serve the primary stage and the secondary stage
  of the same plant.

Rather than encoding every combination into an exploding class hierarchy (like
`PrimarySettlingClarifierTank`), WaTr separates four orthogonal questions:

| Question | Predicate | Example |
| --- | --- | --- |
| What kind of equipment is it? | `rdf:type` | `watr:Clarifier` |
| What activity does it perform? | `watr:hasProcess` | `watr:Process-Settling` |
| What change to the stream is it for? | `watr:hasTreatmentObjective` | `watr:TreatmentObjective-Clarification` |
| Where/how is it commissioned in this plant? | `s223:hasRole` | `watr:Role-Primary` |

Where a class always implies a process or objective—for example, every
`watr:Clarifier` settles to clarify—WaTr supplies those facts automatically
during inference so modelers do not have to repeat them.

## Build on ASHRAE 223P and QUDT

WaTr is an extension of **ASHRAE Standard 223P** (`s223:`), a semantic model
for mechanical, electrical, and plumbing systems. Reusing 223P gives WaTr a
well-tested topology model (connectables, connection points, pipes, systems,
spaces, properties, sensors, and external references) and lets water models use
223P tools such as [BuildingMOTIF](https://github.com/NREL/BuildingMOTIF) and
[OntoEnv](https://github.com/gtfierro/ontoenv-rs).

Physical quantities and engineering units come from **QUDT** (`qudt:`,
`quantitykind:`, `unit:`) rather than custom strings, so applications can
convert and compare units reliably.

## RDF, Turtle, and Namespaces

WaTr models are **RDF graphs**—collections of *(subject, predicate, object)*
statements called *triples*—normally written in the **Turtle** (`.ttl`) syntax.

- A **subject** is an entity in your plant, such as `:pump1`.
- A **predicate** (or *relation*) describes how the subject relates to
  something else, such as `s223:hasMedium` or `watr:hasProcess`.
- An **object** is either another entity, a vocabulary term, or a literal
  value such as `"Primary clarifier"` or `250`.

In Turtle, `a` is shorthand for `rdf:type` ("is an instance of"), `;` lets you
list multiple predicates for the same subject, `,` lets you list multiple
objects for the same predicate, and `.` ends a statement.

Because WaTr combines several ontologies, every term uses a short **namespace
prefix** to avoid name collisions:

| Prefix | Namespace IRI | Used for |
| --- | --- | --- |
| `watr:` | `https://watermetadata.org/ontology/watr#` | Water equipment, processes, objectives, media, constituents, roles, data quality |
| `s223:` | `http://data.ashrae.org/standard223#` | Topology (`cnx`, `ConnectionPoint`, `Pipe`), `System`, `Equipment`, `Sensor`, `Property`, `hasRole` |
| `qudt:` | `http://qudt.org/schema/qudt/` | `hasQuantityKind`, `hasUnit` |
| `quantitykind:` | `http://qudt.org/vocab/quantitykind/` | Standard quantity kinds (`Temperature`, `MassConcentration`, `VolumeFlowRate`) |
| `unit:` | `http://qudt.org/vocab/unit/` | Standard units (`DEG_C`, `MilliGM-PER-L`, `PERCENT`, `HR`) |
| `rdfs:` | `http://www.w3.org/2000/01/rdf-schema#` | Human-readable labels (`rdfs:label`) and descriptions (`rdfs:comment`) |
| `:` | *(your plant's base URI)* | Entities in your own model (e.g., `:pump1`, `:clarifier1`) |

## Machine-Checkable by Design

WaTr classes are not just labels: they carry **SHACL** (Shapes Constraint
Language) definitions. Running a SHACL validator over a model catches common
mistakes automatically—a reactor missing an outlet, a clarifier missing its
sludge port, a pipe joining incompatible media, or constituent percentages that
exceed 100%.

Currently, WaTr focuses on **design intent and plant structure** rather than
hydraulic balances, reaction stoichiometry, or regulatory permit compliance.
See [Inference and Validation](../lifecycle/inference-and-validation.md) for
what is checked today—and
[open an issue](https://github.com/DataDrivenCPS/water-ontology/issues) if you
have a use case that calls for additional modeling or validation support.
