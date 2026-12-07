# VIII The Hairball > Network Backboning > Disparity Filter

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 389-391. Cite as [Atlas/208_disparity_filter.md p.N].

<!-- p.389 -->
network backboning
389
(a)
(b)
Figure 27.9: Two examples of
convex networks. (a) A tree. (b)
A clique.
13 Lovro Šubelj. Convex skeletons of
complex networks. Journal of The Royal
Society Interface, 15(145):20180422, 2018
In a tree – Figure 27.9(a) – any set of connected nodes is a convex
subgraph. There are no other edges in G you can use to make short-
cuts, because they’d create a cycle and trees cannot contain a cycle.
A clique – Figure 27.9(b) – is a convex network as well: all possible
connections are part of G, so picking any subset V′ of nodes will
also result in a clique. Since all nodes are connected to each other
in a clique, you have all the shortest paths between them, making it
convex.
You can build an arbitrary convex network by stitching together
trees and cliques. In practice, it’s just stitching together cliques,
because the “tree-like” parts are nothing more than 2-cliques.
One could use the concept of convex networks to create a skeleton
of a real world network13. Convex networks are almost impossible in
nature, because adding a single edge to a tree or removing a single
edge from a clique completely destroys convexity. However, one
could make a real world network into a convex network by finding
the minimal set of edges to remove to reduce the network into a tree
of cliques. This is a possible way of backboning your network.
27.5
Disparity Filter
In this and the following section, we’re slightly turning the perspec-
tive on network backboning. You could consider these as a different
subclass of the problem. They all apply a general template to solve
the problem of filtering out connections, which relate to the “noise
reduction” application scenario of network backboning. Up until
now, we adopted a purely structural approach which re-weights
edges according to some topological properties of the graph. Here,
instead, given a weighted graph, we adopt a template composed by
three main steps: (1) define a null model based on node distribution
properties; (2) compute a p-value (Section 3.3) for every edge to de-
termine the statistical significance of properties assigned to edges

<!-- p.390 -->
390
the atlas for the aspiring network scientist
14 M Ángeles Serrano, Marián Boguná,
and Alessandro Vespignani. Extracting
the multiscale backbone of complex
weighted networks. Proceedings of the
national academy of sciences, 106(16):
6483–6488, 2009
from a given distribution; (3) filter out all edges having p-value above
a chosen significance level, i.e. keep all edges that are least likely to
have occurred due to random chance.
1
1
2
2
3
4
(1+2+3+4+1+2) / 6
~ 2.16
Figure 27.10: A schematic sim-
plification of Disparity Filter
network backboning. The node
determines its customized
threshold by building an expec-
tation of its average connection
strength. Every edge weight
higher than this expectation in
a statistically significant way is
kept.
The disparity filter (DF) is the first example in this class of solu-
tions. It takes a node-centric approach. Each node has a different
threshold to accept or reject its own edges. This is done by modeling
an expected typical “node strength”, for instance the average of its
edge weights. Then we keep only those edges which are higher than
the expected edge weight for this node, making sure that this differ-
ence is statistically significant14. Figure 27.10 depicts a simplification
of the method.
More precisely, the disparity filter defines u’s p-value for an edge
u, v of weight wu,v as:
p((u, v), u) =


1 −
wu,v
∑
v′∈Nu
wu,v′



(|Nu|−1)
,
where Nu is the set of u’s neighbors (thus, |Nu| is a fancy way to
represent u’s degree). The original paper also shows how to calculate
the expected edge weight and its variance, from which you can
derive this p-value, but the procedure is a bit too convoluted to be
included here. All you need, really, is the p-value. You can easily see
that, if |Nv|̸ = |Nu| and/or
∑
v′∈Nu
wu,v′̸ =
∑
v′∈Nv
wv,v′, the p-values for
the same edge u, v will be different depending whether we focus on u
or on v.
The disparity filter doesn’t take into account that some nodes have
inherently stronger connections. For instance, consider a mobility
network, tracking commuters between cities in the United States.
Figure 27.11 provides an example. New York has a lot of people
and thus will have strong mobility links with any place in the US.
In the disparity filter, edges are checked twice from both nodes’
perspectives: few of New York’s links are stronger than its average,
but almost all of them are the strongest in the perspective of the
smaller towns to which New York connects.

<!-- p.391 -->
network backboning
391
Figure 27.11: An example of
hub dominance in the DF filter-
ing schema. Edge thickness is
proportional to the weight. We
check the same edge from both
perspectives (blue arrows).
15 Navid Dianati. Unwinding the hairball
graph: pruning algorithms for weighted
complex networks. Physical Review E, 93
(1):012304, 2016
16 Valerio Gemmetto, Alessio Cardillo,
and Diego Garlaschelli. Irreducible
network backbones: unbiased graph
filtering via maximum entropy. arXiv
preprint arXiv:1706.00230, 2017
17 Michele Coscia and Frank MH Neffke.
Network backboning with noisy data. In
2017 IEEE 33rd International Conference
on Data Engineering (ICDE), pages
425–436. IEEE, 2017
We check New York against a small town in the south, for instance
Franklington in Louisiana. Let’s say that New York’s connections, on
average, involve 10k travelers. The traveler traffic with Franklington
involves only 1k. This is way less than New York’s average so, when
we check this edge from New York’s perspective, we mark it for dele-
tion. However, on average, Franklington’s connections involve only
500 travelers. Thus, when we check the edge from Franklington’s
perspective, we will find it significant and so we will keep it.
Since you need one success out of the two attempts to keep the
edge, you end up with strong hubs connected to the entire net-
work, and few peripheral connections (hub-spoke structure, or core-
periphery, with no communities). In other words, the disparity filter
tends to create networks with high centralization (Section 14.8),
broad degree distributions, and weak communities. In many cases,
that is fine. For some other scenarios, we might want to consider an
alternative.
In summary, this means that the disparity filter ignores the
weights of the neighbors of a node when deciding whether to keep
an edge or not. There is a collection of alternatives15,16 that take this
additional piece of information into account and are thus less biased.
In this section I explained the disparity filter only in the case of
undirected networks. You can apply the same technique also for di-
rected networks. In this case, you need to make sure that you’re prop-
erly accounting for direction in your p-value calculation: the edge
must be significant either when compared to the out-connections of
the node sending the edge, or when compared to the in-connection
weights of the node receiving it.
27.6
Noise-Corrected
The noise-corrected (NC) approach attempts to fix the issues of the
disparity filter17. In spirit, it is very similar to it. However, the focus
is shifted towards an edge-centric approach: each edge has a different
