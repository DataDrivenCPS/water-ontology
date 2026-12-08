# Creating a WaTr Model

A WaTr model is an RDF graph, usually stored as a plain-text **Turtle**
(`.ttl`) file. Regardless of how big your plant is, the best way to get started
is to **model one treatment segment first**—a single unit process or a short
chain of equipment with a few sensors—validate it, and then expand outward.

Before writing anything, gather the source documents for the segment you want
to represent:

- A **P&ID** (equipment list, pipe connectivity, valve/pump locations, sensor
  placements),
- A **PFD** (treatment stages, processes, stream media, design ratings), and
- A **SCADA or historian point list** (tag names and engineering units, if you
  want to link telemetry).

## Ways to Author a Model

You do **not** have to hand-write every RDF triple yourself. Choose the
authoring workflow that matches your background and the size of your plant—every
approach produces standard Turtle (`.ttl`) that works with the same validation
and query tools.

| Approach | Best for | Tools |
| --- | --- | --- |
| **Hand-authored Turtle** | Learning WaTr, small pilot models, reviewing diffs in Git | Any text editor + [`shifty-lsp`](https://github.com/gtfierro/shifty-lsp) |
| **Typed Python DSL** | Building and maintaining models in Python without writing raw RDF | [`plumb`](https://github.com/gtfierro/plumb) ([docs](https://gtfierro.github.io/plumb/)) |
| **Reusable templates** | Repeating standard assemblies across large plants or tables | [BuildingMOTIF](https://github.com/NREL/BuildingMOTIF) + [WaTr templates](../libraries/index.rst) |
| **Direct RDF graph API** | Converting existing CSVs, CAD exports, databases, or simulators | [`rdflib`](https://rdflib.readthedocs.io/) (or any RDF library) |
| **Agent / LLM-assisted** | Drafting models directly from P&ID PDFs, PFDs, and tag sheets | [`metadata-annotator`](https://github.com/DataDrivenCPS/metadata-annotator), or any LLM pointed at these docs + `shifty` |

### 1. Write a Turtle File Directly

For a small pilot or when learning WaTr, writing a `.ttl` file directly is the
most transparent option because you see every triple in the graph. Pairing your
editor with [`shifty-lsp`](https://github.com/gtfierro/shifty-lsp) gives live
SHACL diagnostics as you edit.

Save the following as `plant.ttl`. It models a feed pump connected by a pipe to
a primary clarifier with an effluent turbidity meter:

```turtle
@prefix : <urn:example/quickstart#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix quantitykind: <http://qudt.org/vocab/quantitykind/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix s223: <http://data.ashrae.org/standard223#> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix watr: <https://watermetadata.org/ontology/watr#> .

:feedPump a watr:Pump ;
    rdfs:label "Clarifier feed pump" ;
    s223:cnx :pumpIn, :pumpOut .

:pumpIn a s223:InletConnectionPoint ;
    rdfs:label "Pump suction" ;
    s223:hasMedium s223:Fluid-Water .

:pumpOut a s223:OutletConnectionPoint ;
    rdfs:label "Pump discharge" ;
    s223:hasMedium s223:Fluid-Water ;
    s223:cnx :feedPipe .

:feedPipe a s223:Pipe ;
    rdfs:label "Clarifier feed line" ;
    s223:hasMedium s223:Fluid-Water .

:primaryClarifier a watr:Clarifier ;
    rdfs:label "Primary clarifier" ;
    s223:hasRole watr:Role-Primary ;
    s223:cnx :clarifierIn, :clarifierOverflow, :clarifierSludgeOut .

:clarifierIn a s223:InletConnectionPoint ;
    rdfs:label "Clarifier inlet" ;
    s223:hasMedium s223:Fluid-Water ;
    s223:cnx :feedPipe .

:clarifierOverflow a s223:OutletConnectionPoint ;
    rdfs:label "Clarified effluent outlet" ;
    s223:hasMedium s223:Fluid-Water ;
    s223:hasProperty :effluentTurbidity .

:clarifierSludgeOut a s223:OutletConnectionPoint ;
    rdfs:label "Primary sludge outlet" ;
    s223:hasMedium watr:Fluid-Sludge .

:turbidityMeter a watr:TurbidityMeter ;
    rdfs:label "Effluent turbidity meter" ;
    s223:hasObservationLocation :clarifierOverflow ;
    s223:observes :effluentTurbidity .

:effluentTurbidity a s223:QuantifiableObservableProperty ;
    rdfs:label "Clarifier effluent turbidity" ;
    s223:ofMedium s223:Fluid-Water ;
    qudt:hasQuantityKind quantitykind:Turbidity ;
    qudt:hasUnit unit:NTU .
```

Notice what you did *not* have to write by hand:
- Using `s223:cnx` lets S223 inference derive `hasConnectionPoint`,
  `isConnectionPointOf`, `connectsFrom`, and `connectsTo`.
- Typing `:primaryClarifier` as `watr:Clarifier` lets WaTr inference supply
  `watr:Process-Settling` and `watr:TreatmentObjective-Clarification`.

### 2. Use a Typed Python DSL (`plumb`)

If you prefer writing Python instead of raw Turtle,
[**`plumb`**](https://github.com/gtfierro/plumb)
([documentation](https://gtfierro.github.io/plumb/)) provides a typed,
object-oriented Python DSL generated directly from WaTr, ASHRAE 223P, and QUDT.
You get IDE autocomplete, hover definitions, type checking, automatic
connection-point and pipe creation, built-in `shifty` validation, and SVG
flowsheet diagrams—all emitting standard WaTr `.ttl` files:

```python
from plumb import Model, connect
from plumb.qudt import quantity_kinds, units
from plumb.watr import Pump
from plumb.watr.drinking_water import ClarificationStage, CoagulationStage

with Model("urn:example:plant#") as model:
    intake = Pump("intake-pump")
    coagulation = CoagulationStage("coagulation")
    clarifier = ClarificationStage("clarifier")

raw_water = connect(intake, coagulation.inlet, name="raw-water")
connect(coagulation.outlet, clarifier.inlet, name="coagulated-water")
raw_water.sensor(
    "raw-water-flow",
    kind=quantity_kinds.VolumeFlowRate,
    unit=units.M3_PER_DAY,
)

model.save("plant.ttl")
print(model.validate())
```

### 3. Instantiate Reusable Templates (BuildingMOTIF)

When a plant repeats many similar units—dozens of filter bays, pumps with VFDs,
or sensor assemblies—[**BuildingMOTIF**](https://github.com/NREL/BuildingMOTIF)
lets you stamp out validated graph fragments from parameterized YAML templates
(or bind them in bulk from spreadsheets).

This repository ships a starter library of WaTr templates in
`libraries/templates/`; browse their parameters and graphs in the
[Template Libraries reference](../libraries/index.rst).

### 4. Generate Triples Programmatically (`rdflib`)

Every higher-level Python modeling tool sits on top of a general RDF graph
library such as [`rdflib`](https://rdflib.readthedocs.io/). When you are
translating an existing structured source—a SCADA tag export, database table,
CAD bill of materials, or process simulator—into WaTr, you can build the graph
directly with `rdflib` and serialize it to `plant.ttl`:

```python
from rdflib import Graph, Literal, Namespace
from rdflib.namespace import RDF, RDFS

EX = Namespace("urn:example/from-script#")
S223 = Namespace("http://data.ashrae.org/standard223#")
WATR = Namespace("https://watermetadata.org/ontology/watr#")

g = Graph()
g.bind("", EX)
g.bind("s223", S223)
g.bind("watr", WATR)

g.add((EX.primaryClarifier, RDF.type, WATR.Clarifier))
g.add((EX.primaryClarifier, RDFS.label, Literal("Primary clarifier")))
g.add((EX.primaryClarifier, S223.hasRole, WATR["Role-Primary"]))
g.add((EX.primaryClarifier, S223.cnx, EX.clarifierIn))
g.add((EX.primaryClarifier, S223.cnx, EX.clarifierOverflow))
g.add((EX.primaryClarifier, S223.cnx, EX.clarifierSludgeOut))

g.add((EX.clarifierIn, RDF.type, S223.InletConnectionPoint))
g.add((EX.clarifierIn, S223.hasMedium, S223["Fluid-Water"]))
g.add((EX.clarifierOverflow, RDF.type, S223.OutletConnectionPoint))
g.add((EX.clarifierOverflow, S223.hasMedium, S223["Fluid-Water"]))
g.add((EX.clarifierSludgeOut, RDF.type, S223.OutletConnectionPoint))
g.add((EX.clarifierSludgeOut, S223.hasMedium, WATR["Fluid-Sludge"]))

g.serialize("plant.ttl", format="turtle")
```

### 5. Draft Models with an LLM or Coding Agent

Because plant metadata usually starts as unstructured or semi-structured
engineering documents (P&ID PDFs, PFDs, control narratives, SCADA tag exports),
LLMs are often the fastest way to produce a first draft—especially because WaTr
provides formal SHACL validation to catch mistakes immediately:

- **Guided workflow:** [**`metadata-annotator`**](https://github.com/DataDrivenCPS/metadata-annotator)
  wraps BuildingMOTIF, `shifty`, and an LLM of your choice into a structured
  scaffolding loop for annotating plant metadata.
- **Direct agent workflow:** Point your LLM or coding agent at this
  documentation site (the build also generates a single-file `llms.txt` bundle
  for agents) and the ontology (`https://watermetadata.org/ontology/watr`),
  upload your P&ID, PFD, or tag sheet, and ask it to emit a `plant.ttl` file.
  Then run SHACL validation (below) and feed any reported violations or
  warnings back to the agent until the model conforms cleanly.

## Infer, Validate, and Query Your Model

Once you have a `plant.ttl` file—no matter which workflow produced it—the
verification and query pipeline is the same.

### 1. Prepare the Ontology Environment

From a checkout of `water-ontology`, install dependencies and compile the
ontology so [OntoEnv](https://github.com/gtfierro/ontoenv-rs) has the full
import closure (WaTr + ASHRAE 223P + QUDT) indexed locally:

```sh
uv sync
make build-ontology
```

### 2. Run Inference and SHACL Validation

Load `plant.ttl` from disk, run SHACL-AF inference with
[`shifty`](https://github.com/gtfierro/shifty), and validate the inferred
graph:

```python
from ontoenv import OntoEnv
from rdflib import Graph, Namespace
import shifty

S223 = Namespace("http://data.ashrae.org/standard223#")
WATR = Namespace("https://watermetadata.org/ontology/watr#")
EX = Namespace("urn:example/quickstart#")

model = Graph().parse("plant.ttl", format="turtle")

ontology = Graph().parse("build/watr.ttl", format="turtle")
with OntoEnv.connect(".", read_only=True) as env:
    shapes, _imports = env.get_dependencies(ontology, fetch_missing=False)
shapes += ontology

# Materialize S223 topology links and WaTr class defaults
inferred = shifty.infer(model, shapes_graph=shapes).graph()

# Validate against SHACL shapes (allowing sh:Info notices on boundary ports)
valid, report, text = shifty.validate(
    inferred, shacl_graph=shapes, minimum_severity="warning"
)
assert valid, text
print(text)
```

`minimum_severity="warning"` fails on violations and warnings while allowing
benign `sh:Info` findings such as unconnected ports at the boundary of a
partial plant model. Calling `shifty.infer` explicitly before `shifty.validate`
makes the inferred triples available for queries below.

### 3. Query the Inferred Graph

Combine the inferred model with the ontology graph so SPARQL queries can follow
class hierarchies (`rdfs:subClassOf*`):

```python
query_graph = inferred + shapes

rows = list(
    query_graph.query(
        """
PREFIX s223: <http://data.ashrae.org/standard223#>
PREFIX watr: <https://watermetadata.org/ontology/watr#>

SELECT ?upstream ?pipe ?downstream ?process ?objective WHERE {
    ?pipe s223:connectsFrom ?upstream ;
          s223:connectsTo ?downstream .
    ?downstream watr:hasProcess ?process ;
                watr:hasTreatmentObjective ?objective .
}
"""
    )
)
for row in rows:
    print(row.upstream, "->", row.downstream, "|", row.process, "|", row.objective)
```

## Next Steps

- [Inference and Validation](inference-and-validation.md) explains every rule
  that ran above, how severity levels work, and how WaTr handles S223
  workarounds for pumps and filters.
- [Querying WaTr Models](querying.md) collects copy-pasteable SPARQL queries
  for topology, sensors, treatment function, constituents, and systems.
- [Modeling Patterns & Applications](../patterns/tanks-and-clarifiers.md) walks
  through complete, validated models from `examples/`.
