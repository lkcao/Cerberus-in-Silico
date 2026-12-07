# IX Mesoscale > Hierarchies > Global Reach Centrality

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 467-468. Cite as [Atlas/251_global_reach_centrality.md p.N].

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

<!-- p.468 -->
468
the atlas for the aspiring network scientist
12 Michele Coscia. Using arborescences
to estimate hierarchicalness in directed
complex networks. PloS one, 13(1):
e0190825, 2018
degeneracy of cycle-based hierarchy measures. In both toy examples
from Figure 33.5, GRC is well behaved, returning values of 0.555 and
0.22, respectively.
Figure 33.6: A network we
could consider a perfect hierar-
chy, for which GRC fails to give
a perfect score.
However, GRC has a blind spot of its own. Since we’re averaging
the differences between the most central node against all others, we
know we will never get a perfect GRC score if there is more than one
node with non-zero local reach centrality. Consider Figure 33.6. I
don’t know about you, but to me it looks like a pretty darn perfect
hierarchy. Yet, we know that the two nodes connected by the root
don’t have a zero local reach centrality. In fact, the GRC for that
network is 0.89.
So, if cycle-based flow hierarchy is too lenient – every directed
acyclic graph is a perfect hierarchy –, GRC is too strict: even flawless
hierarchies might fail to get a 100% score. If for cycle-based flow
hierarchy the perfect hierarchy is a DAG, for GRC the only perfect
hierarchy is a star: a central node connected to everything else, and
no other connections in the network.
33.4
Arborescences
We introduced the concept of arborescence in Section 10.2, as a
stricter definition of a directed acyclic graph. To sum up: an arbores-
cence is a directed tree in which all nodes have in-degree of one,
except the root, which has in-degree of zero. For instance, Figure 33.6
is an arborescence. Given their properties, arborescences seem partic-
ularly well suited to inform us about hierarchies. Every arborescence
is a perfect hierarchy: all nodes have a single boss, there are no cycles,
and there is one node with no bosses – the CEO.
That is why I used them to create my own hierarchicalness score12.
