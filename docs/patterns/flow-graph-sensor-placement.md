# Application: Extracting Flow Graphs for Sensor Placement

Choosing where to place flow meters so every stream in a treatment plant can be
measured or computed—using as few sensors as possible—is a classic graph
problem. The plant is abstracted into a **flow graph** whose nodes are
equipment and junctions and whose edges are the flows between them. The
abstraction here follows the WWTP1 case in
["Optimal flow sensor placement on wastewater treatment plants" by Villez et al. (2016)](https://doi.org/10.1016/j.watres.2016.05.068).

This page shows how two short SPARQL queries extract that flow graph directly
from any inferred WaTr model, returning `(?from, ?conn, ?to)` edge rows ready
for an external optimization algorithm.

## Step 1: Collapse Equipment-Port-Pipe Paths into Flow Edges

In a WaTr model, a stream passes through five nodes:

```text
Equipment -> OutletConnectionPoint -> Connection -> InletConnectionPoint -> Equipment
```

Because S223 inference adds `s223:connectsFrom` and `s223:connectsTo` directly
from each `Connection` to the equipment at its ends, one query collapses each
pipe or channel into a single directed edge:

```sparql
PREFIX s223: <http://data.ashrae.org/standard223#>

SELECT ?from ?conn ?to WHERE {
    ?conn s223:connectsFrom ?from ;
          s223:connectsTo ?to .
}
```

Run S223 inference before executing this query so `s223:connectsFrom` and
`s223:connectsTo` are materialized from `s223:cnx`.

## Step 2: Close the Plant Boundary with an `:Environment` Node

A material balance holds at every node only when every flow has both a source
and a sink. Streams entering or leaving the modeled plant have only one end in
the graph (an unconnected inlet or outlet port).

Introduce a synthetic `:Environment` node standing for everything outside the
plant boundary, and attach every unconnected, unmapped port to it:

```sparql
PREFIX : <urn:example/flow-graph#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX s223: <http://data.ashrae.org/standard223#>

SELECT ?from ?conn ?to WHERE {
    {
        ?port rdf:type s223:OutletConnectionPoint .
        ?from s223:hasConnectionPoint ?port .
        FILTER NOT EXISTS { ?port s223:connectsThrough ?anyConnection }
        FILTER NOT EXISTS { ?port s223:mapsTo ?mapped }
        BIND(?port AS ?conn)
        BIND(:Environment AS ?to)
    }
    UNION
    {
        ?port rdf:type s223:InletConnectionPoint .
        ?to s223:hasConnectionPoint ?port .
        FILTER NOT EXISTS { ?port s223:connectsThrough ?anyConnection }
        FILTER NOT EXISTS { ?port s223:mapsTo ?mapped }
        BIND(?port AS ?conn)
        BIND(:Environment AS ?from)
    }
}
```

Notice the `FILTER NOT EXISTS { ?port s223:mapsTo ?mapped }` guard: ports on
contained inner equipment that map to their container's ports are skipped so
boundary flows are not double-counted.

On the inferred {download}`A2/O train <../../examples/a2o-train.ttl>`, the
first query returns the nine internal edges between zones, clarifier, pumps,
and valves, and the second returns the three boundary edges (influent into the
anaerobic zone, plus effluent and waste sludge leaving the clarifier).

## Before and After

The raw WaTr topology graph, with explicit connection points and pipes:

![Raw WaTr RDF topology graph](../images/WTS1.png)

The extracted flow graph, with direct equipment-to-equipment edges and the
`:Environment` node closing the boundary:

![Extracted flow graph with Environment boundary node](../images/Process_Graph.png)

```{note}
Because any port left unconnected by mistake will appear as a boundary edge to
`:Environment`, review S223's `sh:Info` unconnected-port findings before
feeding the extracted graph into a sensor-placement optimizer.
```
