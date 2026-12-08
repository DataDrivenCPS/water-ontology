"""Generate Markdown vocabulary reference pages from the WaTr source modules."""

from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS, SH, SKOS

ROOT = Path(__file__).resolve().parents[1]
WATR = Namespace("https://watermetadata.org/ontology/watr#")
S223 = Namespace("http://data.ashrae.org/standard223#")


def _bind_prefixes(graph: Graph) -> None:
    graph.bind("watr", WATR, replace=True)
    graph.bind("s223", S223, replace=True)
    graph.bind("rdfs", RDFS, replace=True)
    graph.bind("rdf", RDF, replace=True)
    graph.bind("sh", SH, replace=True)


def _curie(graph: Graph, node: URIRef) -> str:
    return graph.namespace_manager.normalizeUri(node)


def _is_internal_shape(graph: Graph, term: URIRef) -> bool:
    """True for pure SHACL shapes/rules that are not user-facing vocabulary terms."""
    types = set(graph.objects(term, RDF.type))
    if not types:
        return True
    if OWL.Ontology in types:
        return True
    # Pure sh:NodeShape / sh:PropertyShape (not a watr:Class, rdfs:Class, or rdf:Property)
    user_types = {WATR.Class, RDFS.Class, RDF.Property}
    return bool(types <= {SH.NodeShape, SH.PropertyShape} or not (types & user_types))


def _extract_qualified_requirements(graph: Graph, term: URIRef, predicate: URIRef) -> list[str]:
    """Return CURIEs required directly on `term` via sh:property for `predicate`."""
    results: list[str] = []
    for prop_shape in graph.objects(term, SH.property):
        if (prop_shape, SH.path, predicate) not in graph:
            continue
        # Qualified shape: sh:qualifiedValueShape [ sh:class X ] or sh:or / sh:in
        qvs = graph.value(prop_shape, SH.qualifiedValueShape)
        if qvs is not None:
            for cls in graph.objects(qvs, SH["class"]):
                if isinstance(cls, URIRef):
                    results.append(f"`{_curie(graph, cls)}`")
            in_list = graph.value(qvs, SH["in"])
            if in_list is not None:
                items = list(graph.items(in_list))
                if items:
                    joined = " or ".join(
                        f"`{_curie(graph, i)}`" for i in items if isinstance(i, URIRef)
                    )
                    if joined:
                        results.append(joined)
        # Direct sh:class with sh:minCount >= 1
        min_count = graph.value(prop_shape, SH.minCount)
        if min_count is not None and int(min_count) >= 1:
            for cls in graph.objects(prop_shape, SH["class"]):
                if isinstance(cls, URIRef):
                    results.append(f"`{_curie(graph, cls)}`")
    return sorted(set(results))


def _render_term(graph: Graph, term: URIRef) -> list[str]:
    label = str(graph.value(term, RDFS.label) or _curie(graph, term))
    description = graph.value(term, RDFS.comment) or graph.value(term, SKOS.definition)
    lines = [
        f"## {label}",
        "",
        f"**Term:** `{_curie(graph, term)}`",
        "",
    ]

    if (term, OWL.deprecated, Literal(True)) in graph:
        replacement = graph.value(term, DCTERMS.isReplacedBy)
        if isinstance(replacement, URIRef):
            lines.append(
                f"**Deprecated:** Replaced by `{_curie(graph, replacement)}`."
            )
        else:
            lines.append("**Deprecated:** Yes.")
        lines.append("")

    if description is not None:
        lines.append(f"**Description:** {description}")
        lines.append("")

    parents = sorted(
        (p for p in graph.objects(term, RDFS.subClassOf) if isinstance(p, URIRef)),
        key=lambda p: _curie(graph, p),
    )
    if parents:
        names = ", ".join(f"`{_curie(graph, p)}`" for p in parents)
        lines.append(f"**Superclasses:** {names}")
        lines.append("")

    # Equipment requirements (direct)
    req_procs = _extract_qualified_requirements(graph, term, WATR.hasProcess)
    if req_procs:
        lines.append(f"**Required process:** {', '.join(req_procs)}")
        lines.append("")

    req_objs = _extract_qualified_requirements(graph, term, WATR.hasTreatmentObjective)
    if req_objs:
        lines.append(f"**Required objective:** {', '.join(req_objs)}")
        lines.append("")

    req_roles = _extract_qualified_requirements(graph, term, S223.hasRole)
    if req_roles:
        lines.append(f"**Required role:** {', '.join(req_roles)}")
        lines.append("")

    # Process -> objective and compound process steps
    achieves = sorted(
        (o for o in graph.objects(term, WATR.achievesTreatmentObjective) if isinstance(o, URIRef)),
        key=lambda o: _curie(graph, o),
    )
    if achieves:
        names = ", ".join(f"`{_curie(graph, o)}`" for o in achieves)
        lines.append(f"**Implies objective:** {names}")
        lines.append("")

    includes = sorted(
        (p for p in graph.objects(term, WATR.includesProcess) if isinstance(p, URIRef)),
        key=lambda p: _curie(graph, p),
    )
    if includes:
        names = ", ".join(f"`{_curie(graph, p)}`" for p in includes)
        lines.append(f"**Includes steps:** {names}")
        lines.append("")

    # Objective -> constituent target
    targets = sorted(
        (c for c in graph.objects(term, WATR.targetsConstituent) if isinstance(c, URIRef)),
        key=lambda c: _curie(graph, c),
    )
    if targets:
        names = ", ".join(f"`{_curie(graph, c)}`" for c in targets)
        lines.append(f"**Targets constituent:** {names}")
        lines.append("")

    # Medium -> declared constituents
    constituents = sorted(
        {
            c
            for prop in graph.objects(term, S223.composedOf)
            for c in graph.objects(prop, S223.ofConstituent)
            if isinstance(c, URIRef)
        },
        key=lambda c: _curie(graph, c),
    )
    if constituents:
        names = ", ".join(f"`{_curie(graph, c)}`" for c in constituents)
        lines.append(f"**Declared constituents:** {names}")
        lines.append("")

    return lines


def render(
    graph: Graph,
    title: str,
    intro: str,
    *,
    predicate_filter=None,
) -> str:
    _bind_prefixes(graph)
    lines = [f"# {title}", "", intro, ""]
    terms = sorted(
        (
            t
            for t in set(graph.subjects(RDFS.label, None))
            if isinstance(t, URIRef)
            and not _is_internal_shape(graph, t)
            and (graph.value(t, RDFS.comment) or graph.value(t, SKOS.definition)) is not None
            and (predicate_filter is None or predicate_filter(graph, t))
        ),
        key=lambda t: (str(graph.value(t, RDFS.label) or "").lower(), str(t)),
    )
    for term in terms:
        lines.extend(_render_term(graph, term))
    return "\n".join(lines).rstrip() + "\n"


def _load(*modules: str) -> Graph:
    graph = Graph()
    for module in modules:
        graph.parse(ROOT / "ontology" / f"{module}.ttl")
    return graph


def main() -> None:
    out_dir = ROOT / "docs" / "reference"

    specs = [
        (
            "relations_documentation.md",
            "Relations and Properties",
            "RDF properties defined in the `watr:` namespace. See the [Data Model](../model/design-principles.md) for usage examples.",
            _load("watr", "substances"),
            lambda g, t: (t, RDF.type, RDF.Property) in g,
        ),
        (
            "equipment_documentation.md",
            "Equipment Classes",
            "Equipment classes defined by WaTr (`ontology/equipment.ttl` and `watr:UnitProcess`). Direct process, objective, and role requirements are listed below; subclasses inherit their superclasses' requirements.",
            _load("equipment", "watr"),
            lambda g, t: (
                t == WATR.UnitProcess
                or (
                    (t, RDF.type, WATR.Class) in g
                    and (t, RDF.type, RDF.Property) not in g
                )
            ),
        ),
        (
            "processes_documentation.md",
            "Process Vocabulary",
            "Treatment activities (`watr:Process-*`) asserted with `watr:hasProcess`. See the [Processes and Treatment Objectives map](process_objective_map.md) for the full tree view.",
            _load("processtypes"),
            None,
        ),
        (
            "objectives_documentation.md",
            "Treatment Objectives",
            "Treatment objectives (`watr:TreatmentObjective-*`) asserted with `watr:hasTreatmentObjective`. See the [Processes and Treatment Objectives map](process_objective_map.md) for the full tree view.",
            _load("objectives"),
            None,
        ),
        (
            "substances_documentation.md",
            "Substances, Media, and Constituents",
            "Aqueous media, sludges, treatment chemicals, and stream constituents defined in `ontology/substances.ttl`.",
            _load("substances"),
            lambda g, t: (t, RDF.type, RDF.Property) not in g,
        ),
        (
            "enumerations_documentation.md",
            "Roles and Data-Processing Enumerations",
            "Installation roles (`watr:Role-*`), aggregation semantics (`watr:Aggregation-*`), and data-processing aspects (`watr:DataProcessing-*`) defined in `ontology/enumerationkinds.ttl`.",
            _load("enumerationkinds"),
            None,
        ),
    ]

    for filename, title, intro, graph, filt in specs:
        path = out_dir / filename
        path.write_text(render(graph, title, intro, predicate_filter=filt))
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
