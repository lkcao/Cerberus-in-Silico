# IX Mesoscale > Hierarchies > Cycles

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 465-467. Cite as [Atlas/250_cycles.md p.N].

<!-- p.465 -->
hierarchies
465
mation or messages to the lower levels. We call it a “flow” hierarchy
because you can see the highest level node as the origin of a flow,
which hits first the nodes at the level directly beneath it, and so on
until it reaches the leaves of the network: the nodes at the bottom
layer.
5
7
6
4
1
2
8
3
9
(a)
8
6
5
7
4
3
2
1
9
(b)
Figure 33.3: (a) A toy network.
(b) Its flow hierarchy.
Figure 33.3 provides an example of detecting a flow hierarchy in a
toy network. Note how it tends to have high centrality nodes on top,
like the order hierarchy, but it creates a substantially different orga-
nization. Nodes directly connected to a given level tend to belong to
the level immediately beneath it, no matter their different centrality
values. One could think that the order hierarchy is a special case of
flow hierarchy, but that is incorrect: in a flow hierarchy all nodes
belonging to a level need to connect to the level directly below and
above, while that’s not the case for the order hierarchy. Moreover,
the order hierarchy is just something we add on top of a node-level
measure (centrality), while the flow hierarchy is a meso-level analysis:
it describes how groups of nodes – the ones at different hierarchical
levels – relate to each other.
Since this concept is not covered elsewhere in this book, I focus
on flow hierarchies for the rest of this chapter. There are four main
approaches to detect hierarchies and quantify the hierarchicalness of
real world directed networks. They are: cycle-based Flow Centrality,
Global Reach Centrality (GRC), Agony, and Arborescence.
From now on, we always assume that the network we’re analyzing
is directed.
33.2
Cycles
I introduced the concept of cycles in Section 10.2: special paths
that start and end in the same node. Cycles are natural enemies of
hierarchies. There is no way to have a perfect hierarchy if you have
a cycle in your network. In a perfect hierarchy, you can always tell
who’s your boss. Your boss will never take orders from you, nor from

<!-- p.466 -->
466
the atlas for the aspiring network scientist
10 Jianxi Luo and Christopher L Magee.
Detecting evolving patterns of self-
organizing networks by flow hierarchy
measurement. Complexity, 16(6):53–61,
2011
your peer, and even less so from any of your underlings.
However, if you have a cycle, that is not true. A cycle means
that your boss gives you an order, you pass it down to one of your
underlings and, somehow, they give it back to your boss. This is clear
nonsense and should be avoided at all costs.
3
1 2
1
2
9
6
1 3
1 5
7
1 1
5
1 4
1 0
4
8
1 6
(a)
3
1
9
1 0
1 1
1 6
8
7
2
2
(b)
Figure 33.4: (a) A directed net-
work. In the figure, I highlight
in blue the edges partaking
in cycles. (b) The condensed
version of (a), where all nodes
part of a strongly connected
component are condensed in a
node (colored in blue).
Thus, the simplest way to estimate the hierarchicalness of a di-
rected network is to count the number of edges involved in a cycle.
The fewer edges are part of a cycle in a network, the more hierarchi-
cal it is10. You can see in Figure 33.4(a) that the somewhat hierarchi-
cal network has only a handful of edges involved in cycles.
You can calculate the flow hierarchicalness of a network by simply
condensing the graph. Graph condensation follows two steps. First,
you reduce all the graph’s strongly connected components each to
a single node. Then you connect that node to all nodes that were
connected to a node part of that component. When condensing the
graph in Figure 33.4(a), you’ll obtain the graph in Figure 33.4(b).
Note that, if you’re merging two edges, you need to keep track of
this information, for instance in the edge weight. The (2, 5) and (2, 6)
edges collapse in a single edge outgoing form node 2, which now
must have a weight of two.
The ratio between the sum of the edge weights in the condensed
graph and the number of edges in the original graph is the flow
hierarchy of your network. The original graph in Figure 33.4(a) had
20 edges. Since the condensed graph in Figure 33.4(b) has 11 edges
with a total weight sum of 12 (because of the edge of weight two
coming out of node 2), we can conclude that the network’s flow
hierarchy is equal to 12/20 = 0.6.
A consequence of this definition is that any directed network
composed by a single strongly connected component has a hierarchi-
calness of zero by definition.
Flow hierarchy has a major flaw: it’s too lenient. In fact, it says
that any and all directed acyclic graphs are perfect hierarchies. It

<!-- p.467 -->
hierarchies
467
11 Enys Mones. Hierarchy in directed
random networks. Physical Review E, 87
(2):022817, 2013
is very easy to construct toy examples of less-than-ideal structures
that this cycle-based flow hierarchy will consider perfect. Figure 33.5
shows two of such examples.
(a)
(b)
Figure 33.5: Two directed
acyclic graphs not conforming
to our intuition of a perfect
hierarchy. (a) A wheel graph
with one flipped edge. (b) A
“hierarchy” with more bosses
than workers.
In Figure 33.5(a) we have no cycles because I flipped one edge.
However, arguably, one should not be able to go from a perfect
hierarchy to less than 50% hierarchicalness by simply flipping one
direction. Figure 33.5(b) shows another case where there are more
bosses than workers: you don’t need to have a master in management
to see that this is no way to run an organization! Yet, since they
are both directed acyclic graphs, for this cycle-based definition of
hierarchy, both toy examples are ideal hierarchies.
33.3
Global Reach Centrality
I introduced the concept of reach centrality back in Section 14.3:
the reach centrality of node v in a directed network is the fraction
of nodes it can reach using directed paths originating from itself.
This measure is often dubbed “local” reach centrality, because the
same authors defined a “global” reach centrality11 (GRC). GRC
is not a measure for nodes any more: it is a way to estimate the
hierarchicalness of a network.
The intuition behind GRC is simple. A network has a strong
hierarchy if there is a node which has an overwhelming reaching
power compared to the average of all other nodes. Or, to put it in
other words, if there is an overseer that sees all and knows all. To
calculate GRC you first estimate the local reach centrality of all nodes
in the network. You then find the maximum value among them, say
LRCMAX. Then:
GRC =
1
|V| −1 ∑
v∈V
LRCMAX −LRCv.
In practice, you average out its difference with all reach centrality
values in the network. This is an effective way of counteracting the
