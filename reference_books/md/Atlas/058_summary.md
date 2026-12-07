# II Graph Representations > Extended Graphs > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 117-118. Cite as [Atlas/058_summary.md p.N].

<!-- p.117 -->
extended graphs
117
cated? Are they democracies or not? Of which trade agreement are
they part of?
In this case, our graph changes form again: G = (V, E, A). We
can see each v ∈V not as a simple entity, but as a vector of attribute
values: v = (a1, a2, a3, ...). In this representation, a1 is the value for v
of the first attribute in A. a1 can be a real, integer, or a category.
Node attributes are important because nodes might have tenden-
cies of connecting – or refusing to connect – to nodes with similar
attribute values. We’ll explore this topic in the forms of “homophily”
in Chapter 30 for qualitative attributes, and “assortativity” in Chapter
31 for quantitative attributes. This is different from bipartite networks
because in bipartite networks edges between nodes with the same
attribute value are forbidden, while in these cases edges are simply
correlated with attribute values. Moreover, bipartite networks are only
defined for qualitative attributes, not quantitative.
To wrap up, no one forces you to use a single of these more com-
plex graph models at a time. You can merge them together to fit your
analytical needs. For instance, you can create this monster graph
type: Gn = (V1, V2, E, L, W, A): a bipartite graph with V1 and V2
nodes, each with attributes in A, which is weighted (W) multilayer
with |L| layers and – for good measure – is also a hypergraph, allow-
ing edges in E with more than two nodes. And, of course, you can
observe it at multiple time intervals (G1, G2, ...). Yikes.
7.6
Summary
1. Bipartite networks are networks with two node types. Edges can
only connect two nodes of different types. You can generalize
them to be n-partite, and have n node types.
2. In multigraphs we allow to have multiple (parallel) edges be-
tween nodes. We can have labeled multigraphs when we attach
labels to nodes and edges. Labels on nodes can be qualitative or
quantitative attributes.
3. If we only allow one edge with a given label between nodes we
have a multiplex or multilayer network: the edge label informs us
about the layer in which the edge appears.
4. Multilayer networks are networks in which different nodes can
connect in different ways. To track which node is “the same”
across layers we use inter-layer couplings. Couplings can connect
a node in a layer to multiple nodes in another, making a many-to-
many correspondence.

<!-- p.118 -->
118
the atlas for the aspiring network scientist
5. Signed networks are a special type of multilayer network with
two layers: one positive (e.g. friendship) and one negative (e.g.
enmity).
6. Hypergraphs are graphs whose (hyper)edges can connect more
than two nodes at the same time. You can consider hyperedges as
cliques or bipartite edges.
7. Simplicial complexes, like hypergraphs, allow nodes to connect in
many-to-many relationships called simplices. Simplices are more
powerful than hyperedges because a simplex of 4 nodes logically
contain all of its smaller simplices – called “faces”.
8. Dynamic graphs are graphs containing temporal information on
nodes and edges. This information tells you when the node/edge
was present in the network. There are many ways to aggregate this
information to create snapshots of your evolving system.
7.7
Exercises
1. The network in http://www.networkatlas.eu/exercises/7/1/
data.txt is bipartite. Identify the nodes in either type and find the
nodes, in either type, with the most neighbors.
2. The network in http://www.networkatlas.eu/exercises/7/2/
data.txt is multilayer. The data has three columns: source and
target node, and edge type. The edge type is either the numerical
id of the layer, or “C” for an inter-layer coupling. Given that this is
a one-to-one multilayer network, determine whether this network
has a star, clique or chain coupling.
3. The network in http://www.networkatlas.eu/exercises/7/3/
data.txt is a hypergraph, with a hyperedge per line. Transform it
in a unipartite network in which each hyperedge is split in edges
connecting all nodes in the hyperedge. Then transform it into a
bipartite network in which each hyperedge is a node of one type
and its nodes connect to it.
4. The network in http://www.networkatlas.eu/exercises/7/4/
data.txt is dynamic, the third and fourth columns of the edge
list tell you the first and last snapshot in which the edge was
continuously present. An edge can reappear if the edge was
present in two discontinuous time periods. Aggregate it using a
disjoint window of size 3.
