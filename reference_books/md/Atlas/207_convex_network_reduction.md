# VIII The Hairball > Network Backboning > Convex Network Reduction

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 388-389. Cite as [Atlas/207_convex_network_reduction.md p.N].

<!-- p.388 -->
388
the atlas for the aspiring network scientist
 0
 20
 40
 60
 80
 100
 120
 140
 160
 180
 0
 0.2
 0.4
 0.6
 0.8
 1
# Edges
HSS Score
Figure 27.7: A typical “horns”
plot for the edge weight distri-
bution in HSS. The plot reports
how many edges (y axis) are
part of a given share of shortest
path trees (x axis).
12 Frank Harary, Juhani Nieminen,
et al. Convexity in graphs. Journal of
Differential Geometry, 16(2):185–190, 1981
close to one your skeleton might end up being too sparse and it is
difficult to add more edges without lowering the threshold close to
zero.
27.4
Convex Network Reduction
A subgraph of a network G is convex if it contains all shortest paths
existing in the main network G between its V′ ⊆V nodes12. We can
expand this concept of convexity to apply to a full network G. To
do so, we need to introduce the concept of “induced” subgraph: an
induced subgraph is a graph formed from a subset of the vertices
of the graph and all of the edges connecting pairs of vertices in that
subset. Figure 27.8 shows an example of the inducing procedure.
3
2
5
4
1
1 1
1 2
8
7
1 0
9
6
(a)
8
9
6
3
2
(b)
Figure 27.8: An example of
induced graph. (a) The original
graph. I highlight in red the
nodes I pick for my induced
graph. (b) The induced graph
of (a), including only nodes in
red and all connections between
them.
A network is convex if all its connected induced subgraphs are
convex. No matter which set of nodes you pick: as long as they are
part of a single connected component, they are all going to be convex.
This might look like a weird and difficult to understand concept, but
you can grasp it with the help of elementary building blocks you
already saw in this book.
Figure 27.9 shows the two basic alternatives for a convex network.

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
