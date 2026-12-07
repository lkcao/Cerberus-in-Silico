# VIII The Hairball > Network Backboning > High-Salience Skeleton

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 386-388. Cite as [Atlas/206_high_salience_skeleton.md p.N].

<!-- p.386 -->
386
the atlas for the aspiring network scientist
meaning that A + ϵ →A, the normalization of A + ϵ does not
converge.
Note also that a doubly stochastic matrix must be square. This
is easy to see: if all rows sum to one, then the sum of all entries in
the matrix must be the number of rows. On the other hand, if all
columns sum to one, the sum of all the entries of the matrix must be
the number of columns. Thus, the number of rows and the number
of columns are the same number. This cheeky proof means that you
cannot apply the doubly stochastic backboning to bipartite networks,
unless |V1| = |V2|.
Doubly stochastic matrices have other fun properties. If you
remember Section 11.1, the leading left eigenvector of a stochastic
adjacency matrix is the stationary distribution, while the leading
right eigenvector is a constant – assuming the graph is connected. In
a doubly stochastic matrix, both the left and the right eigenvectors
are equal to a constant or, in other words, the stationary distribution
of a doubly stochastic matrix is constant. This isn’t really a necessary
thing to know while doing network backboning, but I though it was
cool, so do with this information what you will.
27.3
High-Salience Skeleton
The intuition behind the high salience skeleton (HSS) is that a
network is a structure facilitating the exchange of information or
goods. Thus, some connections are more important than others
because they keep the network together in a single component. The
main imperative is to allow all nodes to reach all other nodes in the
most efficient and high-throughput way possible. Thus you need
to interrogate each node and ask them what are the most efficient
paths from their perspective. This cannot be done repurposing
measures such as edge betweenness – whose objective is also telling
us how structurally important an edge is (Section 14.2) – because
these measures adopt a “global” point of view: they are the salient
connections for the network as a whole, but they might leave some
nodes poorly served.
To build an HSS we loop over the nodes and we build their short-
est path tree: a tree originating from a node, touching all other nodes
in the minimum number of hops possible and maximum amount of
edge weight possible. In practice we start exploring the graph with
a BFS and note down the total edge weight of each path. When we
reach a node that we already visited we consider the edge weights of
the two paths and the one with the highest one wins.
Note that we have the constraint of the structure originating from
a node to be a tree. Thus it cannot contain a triangle. Consider Figure

<!-- p.387 -->
network backboning
387
11 Daniel Grady, Christian Thiemann,
and Dirk Brockmann. Robust clas-
sification of salient links in complex
networks. Nature communications, 3:864,
2012
27.6 as an example. In the bottom example, we might want to save
two edges at the same time. Our origin node, the one at the top of
the network connects strongly with one node which also connects
strongly to the node on the left. However, we cannot have both
edges in the shortest path tree, as that would create a cycle. The final
salience skeleton is allowed to have triangles and cycles, because it is
the sum of all the shortest path trees.
+
+
+
Figure 27.6: An example of
High Salience Skeleton network
backboning. The original graph
is used to create a shortest path
tree for each node in the net-
work. In each tree, I highlight
the focus node with the orange
outline. The trees are then
summed, and the result is new
edge weights for the original
graph that can be thresholded.
We perform this operation for all nodes in the network and we
obtain a set of shortest path trees. We sum them so that each edge
now has a new weight: the number of shortest path trees in which
it appears11. The network can now be thresholded with these new
weights.
Forbidding the creation of cycles in shortest path trees causes the
main difference with the edge betweenness measure (Section 14.2).
One could think that the edges are simply sorted according to their
contributions to all shortest paths in the network, but that is not the
case. By forcing the substructures to be trees, we are counting the
edges that are salient from each node’s local perspective, rather than
the network’s global perspective. The authors in the paper show
the subtle difference between shortest path tree counts and edge
betweenness, also showing how a hypothetical skeleton extracted
using edge betweenness performs more poorly.
The HSS makes a lot of sense for networks in which paths are
meaningful, like infrastructure networks. However, it requires a
lot of shortest path calculations – which makes it computationally
expensive. Moreover, the edges are either part of (almost) all trees or
of (almost) none of them. Figure 27.7 shows an example of this edge
weight distribution, showcasing the typical “horns” shape of the HSS
score attached to the original edges. You can see clearly that there
are two peaks: one at zero – the edge is in no shortest path tree –; the
other at one – the edge is part of all shortest path trees.
This can be nice, because it means HSS can be almost parameter
free: the thresholding operation does not have many degrees of
freedom. On the other hand, when there are few edges with weights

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
