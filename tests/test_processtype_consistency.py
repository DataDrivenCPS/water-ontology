"""Structural consistency checks on the compiled water ontology.

Complements the SHACL validation tests by asserting one structural invariant:

For every equipment class that constrains ``watr:hasProcess``, and for every
process an ancestor equipment class requires *of every value* (a bare
``sh:class`` on the property shape), at least one of the equipment's own
required processes must be the same as, or a (transitive) subclass of, that
ancestor-required process. In other words, a subclass may only *refine* (never
contradict) the process rules it inherits (e.g.
``BiologicalAeratedFilter.hasProcess`` must be a subclass of
``Filter.hasProcess``'s required class).

An equipment may pin more than one process (e.g. ``MembraneBioreactor`` requires
both a filtration and a biofiltration process); each ancestor-required process
just needs to be refined by *one* of them.

Only bare ``sh:class`` ancestors impose this, because a bare ``sh:class`` has to
hold for every ``watr:hasProcess`` value -- so a child requiring an unrelated
process could never validate. An ancestor whose slot is a
``sh:qualifiedValueShape`` constrains only *some* value, so a child is free to
require a process unrelated to it: the instance simply carries both. That is the
"outcome + mechanism" pattern (``Thickener``/``BeltThickener``,
``DewateringUnit``/``BeltFilterPress``) documented in
``docs/model/treatment-function.md``, and it is deliberately not a refinement.

So a failure here means a genuine contradiction -- an equipment that no instance
can satisfy -- not merely a subclass that adds a process of its own.

Process rules are read from both the legacy shape (``sh:class`` directly on the
``hasProcess`` property shape) and the qualified-cardinality shape
(``sh:qualifiedValueShape`` carrying ``sh:class`` or an ``sh:in`` list).
"""
import sys
from pathlib import Path

import pytest
from rdflib import Graph, Namespace, URIRef


ROOT = Path(__file__).resolve().parents[1]
WATER_DIR = ROOT / "ontology"
WATR = Namespace("https://watermetadata.org/ontology/watr#")


CACHE = {}


def _qname(g: Graph, uri) -> str:
    try:
        prefix, _, local = g.compute_qname(uri)
        return f"{prefix}:{local}"
    except Exception:
        return str(uri)


def _find_equipments(g: Graph):
    """Return a set of all equipment classes."""
    q = """
    PREFIX watr: <https://watermetadata.org/ontology/watr#>
    PREFIX s223: <http://data.ashrae.org/standard223#>
    PREFIX sh: <http://www.w3.org/ns/shacl#>

    SELECT DISTINCT ?cls WHERE {
        ?cls a watr:Class .
        ?cls rdfs:subClassOf* s223:Equipment .
    }
    """
    if 'equipments' not in CACHE:
        CACHE['equipments'] = set(row.cls for row in g.query(q))
    return CACHE['equipments']


def _find_process_of_equip(equip_cls: URIRef, g: Graph):
    """Return the set of process classes required by an equipment via watr:hasProcess.

    Handles the legacy shape (``sh:class`` on the property shape) and the
    qualified-cardinality shape (``sh:qualifiedValueShape`` carrying ``sh:class``
    or an ``sh:in`` list of alternatives).
    """
    q = """
    PREFIX watr: <https://watermetadata.org/ontology/watr#>
    PREFIX sh: <http://www.w3.org/ns/shacl#>
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

    SELECT DISTINCT ?process WHERE {
        ?equip_cls sh:property ?shape .
        ?shape sh:path watr:hasProcess .
        {
            ?shape sh:class ?process .
        } UNION {
            ?shape sh:qualifiedValueShape/sh:class ?process .
        } UNION {
            ?shape sh:qualifiedValueShape/sh:in/rdf:rest*/rdf:first ?process .
        }
    }
    """
    if ('process_of_equip', equip_cls) not in CACHE:
        CACHE[('process_of_equip', equip_cls)] = set(
            row.process for row in g.query(q, initBindings={'equip_cls': equip_cls})
        )
    return CACHE[('process_of_equip', equip_cls)]


def _find_unqualified_process_of_equip(equip_cls: URIRef, g: Graph):
    """Return the processes an equipment requires of *every* watr:hasProcess value.

    That is only the bare ``sh:class`` form; a ``sh:qualifiedValueShape`` slot
    constrains one value, not all of them, and so imposes nothing on what other
    processes a subclass may additionally require.
    """
    q = """
    PREFIX watr: <https://watermetadata.org/ontology/watr#>
    PREFIX sh: <http://www.w3.org/ns/shacl#>

    SELECT DISTINCT ?process WHERE {
        ?equip_cls sh:property ?shape .
        ?shape sh:path watr:hasProcess .
        ?shape sh:class ?process .
    }
    """
    if ('unqualified_process_of_equip', equip_cls) not in CACHE:
        CACHE[('unqualified_process_of_equip', equip_cls)] = set(
            row.process for row in g.query(q, initBindings={'equip_cls': equip_cls})
        )
    return CACHE[('unqualified_process_of_equip', equip_cls)]


def _find_equipment_class_ancestor_set(cls: URIRef, g: Graph):
    """Return the proper equipment superclasses of an equipment class."""
    q = """
    PREFIX watr: <https://watermetadata.org/ontology/watr#>
    PREFIX s223: <http://data.ashrae.org/standard223#>
    PREFIX sh: <http://www.w3.org/ns/shacl#>

    SELECT DISTINCT ?ancestor WHERE {
        ?cls rdfs:subClassOf* ?ancestor .
        ?ancestor rdfs:subClassOf* s223:Equipment .
        FILTER (?ancestor != ?cls) .
        FILTER (?ancestor != s223:Equipment) .
    }
    """
    return set(row.ancestor for row in g.query(q, initBindings={'cls': cls}))


def _find_process_class_ancestor_set(cls: URIRef, g: Graph):
    """Return the superclasses of a process class, including the class itself."""
    q = """
    PREFIX watr: <https://watermetadata.org/ontology/watr#>

    SELECT DISTINCT ?ancestor WHERE {
        ?cls rdfs:subClassOf* ?ancestor .
        FILTER (?ancestor != ?cls)
    }
    """
    ancestors = set(row.ancestor for row in g.query(q, initBindings={'cls': cls}))
    ancestors.add(cls)  # a process trivially refines itself
    return ancestors


@pytest.fixture(scope="module")
def water_graph() -> Graph:
    g = Graph()
    for path in sorted(WATER_DIR.glob("*.ttl")):
        g.parse(path, format="ttl")
    return g


def test_equipment_process_constraints_are_consistent(water_graph: Graph) -> None:
    g = water_graph
    equipments = _find_equipments(g)
    process_of_equip = {e: _find_process_of_equip(e, g) for e in equipments}
    # Only an ancestor's bare sh:class constrains every value, so only those
    # processes have to be refined by the subclass.
    unqualified_of_equip = {
        e: _find_unqualified_process_of_equip(e, g) for e in equipments
    }
    equipment_ancestors = {e: _find_equipment_class_ancestor_set(e, g) for e in equipments}

    referenced = set().union(*process_of_equip.values()) if process_of_equip else set()
    process_ancestors = {p: _find_process_class_ancestor_set(p, g) for p in referenced}

    # (equip, ancestor, ancestor_process, equip_processes)
    violations = []
    for equip, processes in process_of_equip.items():
        if not processes:
            continue
        for ancestor in equipment_ancestors[equip]:
            for ancestor_process in unqualified_of_equip.get(ancestor, set()):
                # At least one of the equipment's processes must be the same as,
                # or a subclass of, the process the ancestor requires.
                refines = any(
                    ancestor_process in process_ancestors[p] for p in processes
                )
                if not refines:
                    violations.append((equip, ancestor, ancestor_process, processes))

    if not violations:
        return

    lines = [f"{len(violations)} watr:hasProcess refinement inconsistency(ies):"]
    for equip, ancestor, ancestor_process, processes in violations:
        procs_str = ", ".join(sorted(_qname(g, p) for p in processes))
        lines.append(f"- {_qname(g, equip)} (subClassOf* {_qname(g, ancestor)})")
        lines.append(f"    ancestor requires: {_qname(g, ancestor_process)}")
        lines.append(f"    but equipment's processes are: {procs_str}")
        lines.append(
            f"    -> none of them is rdfs:subClassOf* {_qname(g, ancestor_process)}"
        )
    pytest.fail("\n".join(lines))
