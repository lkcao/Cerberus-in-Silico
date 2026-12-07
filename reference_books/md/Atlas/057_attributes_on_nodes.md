# II Graph Representations > Extended Graphs > Attributes on Nodes

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 116-117. Cite as [Atlas/057_attributes_on_nodes.md p.N].

<!-- p.116 -->
116
the atlas for the aspiring network scientist
previous windows. Works well when the effect of an edge never
expires, even after the edge has not been active for a long time.
Note how these different techniques generate radically different
“histories” for the network in Figure 7.13(a) to (d), even when the
edge activation times are identical.
7.5
Attributes on Nodes
Earlier I defined what a bipartite network is: a network with two
node types and edges connecting exclusively nodes of unlike type.
You could consider the node type as a sort of binary attribute on the
node. Once you make the step of adding some metadata to the nodes,
why stopping at just two values? And why constraining how edges
can connect nodes depending on their attributes? Welcome to the
world of node attributes!
A
A
A
A
A
B
B
B
B
(a)
3
5
2
4
4
3
4
4
3
(b)
Figure 7.14: (a) A network with
qualitative node attributes,
represented by node labels
and colors. (b) A network with
quantitative node attributes,
represented by node labels and
sizes.
Here we do not have the requirement of only establishing edges
between nodes with unlike attribute values. Moreover the attributes
don’t have to be binary. They also don’t have to be qualitative at all
(as in Figure 7.14(a)): they can be quantitative, as in Figure 7.14(b).
For instance, the number of times a user logged into their social me-
dia profile. Finally, nodes can have an arbitrary number of attributes
attached to them, not just one.
Consider for instance a trade network. The nodes in this network
are the various countries. They connect together if one country ex-
ports goods to another. We can have multiple quantitative attributes
on each country. For instance, it can be its GDP per capita, its pop-
ulation, its total trade volume. On the other hand, we can also put
countries in different categories: in which world region are they lo-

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
