# IV Centrality > Shortest Paths > Spanning Trees & Other Filtered Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 201-204. Cite as [Atlas/103_spanning_trees_other_filtered_graphs.md p.N].

<!-- p.201 -->
shortest paths
201
20 Lars Backstrom, Paolo Boldi, Marco
Rosa, Johan Ugander, and Sebastiano
Vigna. Four degrees of separation. In
Proceedings of the 4th Annual ACM Web
Science Conference, pages 33–42. ACM,
2012
series of envelopes. He handed a destination address to people in
the Midwest of the United States. The destination was in Boston,
Massachusetts. The idea was that each recipient needed to attempt
to have the letter reach its final destination. However, they could
not mail it directly: they needed to hand it over to a person they
knew on a first name basis. So they needed to figure out who in
their acquaintances was most likely to know somebody (who knew
somebody, who knew somebody, ...) in Massachusetts. Each handler
of the envelope would have to write their name on it. When the
envelope reached the destination, counting the names in it would
give an approximation of the degrees of separation between the
origin and destination individuals.
The number turned out to be 5.5 on average, which gave fuel to
the “six degrees of separation” urban legend. However, the experi-
ment was arguably a failure given that, of the more than 400 letters
sent, less than a hundred actually arrived at the destination. The
problem is that obviously there is no way to account for the fact that
a letter might not successfully reach its target because some people
in the chain were unreliable, rather than unconnected with the desti-
nation. Fascinating as it is, this theory might be wrong because the
degrees of separation could be lower than six: people have proposed
four20, as we see in Facebook (Figure 13.11).
Diameter and average path length are only the two most famous
and most used measures derived from the shortest path length
distribution. There is a collection of other measures you might find
in network science papers and books. Two other examples are the
eccentricity of a node and the radius of a network. You can think of
the eccentricity as a node-level diameter. It is the longest shortest
path leading from node u to the farthest possible node v in the
network. Thus, by definition the diameter is equal to the highest
eccentricity among the nodes of the network. The radius of a network
is, conversely, equal to the smallest eccentricity in the network.
13.4
Spanning Trees & Other Filtered Graphs
I conclude this chapter with a look at spanning trees and other
ways to filter down a graph. These methods are usually deployed to
reduce a network to its minimum terms and finding its fundamental
structure in a way that is parsable by humans. They are also at the
basis of some network backboning techniques (Chapter 27).
A spanning tree of an undirected graph is a subgraph that: (i) is
a tree (see Section 10.2), and (ii) it includes all of the vertices of the
graph. In practice, it is that subgraph that can connect all nodes of
the graph with the minimum number of edges, and no cycles.

<!-- p.202 -->
202
the atlas for the aspiring network scientist
(a)
(b)
(c)
Figure 13.12: (a) A graph with
one of its possible spanning
trees highlighted in green. (b)
The minimum spanning tree
of a weighted graph, with the
edge width proportional to
its weight. (c) The maximum
spanning tree of a weighted
graph.
21 Ronald L Graham and Pavol Hell. On
the history of the minimum spanning
tree problem. Annals of the History of
Computing, 7(1):43–57, 1985
22 Otakar Bor˚uvka. O jistém problému
minimálním. 1926
23 Robert Clay Prim. Shortest connection
networks and some generalizations. Bell
system technical journal, 36(6):1389–1401,
1957
24 Joseph B Kruskal. On the shortest
spanning subtree of a graph and the
traveling salesman problem. Proceedings
of the American Mathematical society, 7(1):
48–50, 1956
25 Bernard Chazelle. A minimum
spanning tree algorithm with inverse-
ackermann type complexity. Journal of
the ACM (JACM), 47(6):1028–1047, 2000
26 Eugene L Lawler, Jan Karel Lenstra,
AHG Rinnooy Kan, David Bernard
Shmoys, et al. The traveling salesman
problem: a guided tour of combinatorial
optimization, volume 3. Wiley New York,
1985
Figure 13.12(a) shows you an example of a spanning tree inside a
graph. If your graph has multiple connected components you cannot
find a single spanning tree, because you don’t have a way to connect
nodes in different components. However, you can make a spanning
forest, by finding the spanning trees of each component separately.
Spanning trees are nice, but they get used mostly in weighted
networks. In that case, you have to distinguish between weights
as proximities and weights as distances (Section 6.3): is an edge
with a high weight expressing the cost of going from u to v, or is
it saying how much u and v interact? In the first case we have a
“distance” weight: we want to minimize costs. Imagine finding the
tree connecting all your road intersections that minimizes driving
distance – the cost of an edge.
When your weights are distances you want a minimum spanning
tree21: the spanning tree among all spanning trees of a graph that
has the minimum possible total edge weight. Figure 13.12(b) shows
an example. When your weights are proximities – maybe because
they tell you the capacity of the road – then you want the maximum
spanning tree: the spanning tree among all spanning trees of a graph
that has the maximum possible total edge weight. Figure 13.12(c)
shows an example.
Of course, the algorithm to find the minimum and the maximum
spanning tree is the same, you just flip the sign of the comparison.
There’s a good range of algorithms, from classical ones to more mod-
ern which use special data structures: Bor˚uvka22, Prim23, Kruskal24,
Chazelle25. They are usually all implemented in standard network
analysis libraries.
Note that finding the minimum spanning tree doesn’t really solve
the traveling salesman problem26, although it sounds like it should.
A quick recap: the traveling salesman problem is the quest to find
the shortest possible route that visits each city and returns to the

<!-- p.203 -->
shortest paths
203
27 Michele Tumminello, Tomaso Aste,
Tiziana Di Matteo, and Rosario N Man-
tegna. A tool for filtering information
in complex systems. Proceedings of the
National Academy of Sciences, 102(30):
10421–10426, 2005
origin city, given a list of cities and the distances between each pair of
cities. We can represent the problem as a weighted graph, with city
distances as edge weights. The minimum spanning tree doesn’t solve
the problem: it creates a tree, which has no cycles. Thus, to get back
to the origin city, you have to backtrack all the way through the tree –
not ideal.
1 2
1 2
6
Figure 13.13: An example of
a weighted graph with a non
unique minimum spanning
tree.
Another thing to keep in mind is that rarely minimum/maximum
spanning trees are unique: a weighted network can and will have
multiple alternative minimum/maximum spanning trees. Consider
the graph in Figure 13.13. Suppose we want to find its minimum
spanning tree. The first choice is obvious: we use the edge of weight
6. Then, we have to connect the final node. Each of the edges of
weight 12 is a valid addition to the tree: they will connect the node
and the result will be a tree, an acyclic graph. So the graph has two
valid minimum spanning trees.
There is an easy rule to remember to know whether a graph
will have a unique minimum/maximum spanning tree or not. If
each edge has a distinct weight then there will be only one, unique
minimum spanning tree. As soon as you have two edges with the
same weight, you open the door to the possibility of having more
than one minimum spanning tree. In fact, in an unweighted graph
where we assume that all edges have the same weight equal to one,
then every spanning tree of that graph is minimum.
Spanning trees have some closely related cousins that are worth-
while mentioning. The first one is the planar maximally filtered
graph27. As the name suggests, this is a technique to reduce any arbi-
trary graph into a planar version of itself, such that the edge weight
sum is maximal (or minimal, depending on the meaning of your edge
weights). Since a spanning tree is a tree, it means that it must have
|V| −1 edges. On the other hand, a planar maximally filtered graph
must have 3(|V| −2) or fewer edges.
Just like in the case of the tree, also in this case some motifs cannot
appear. In a tree you cannot have cycles. In a planar graph you
cannot have a motif that is impossible to draw as planar – i.e. on a
2D surface without edge crossings –, for instance a 5-clique or a 3,3-

<!-- p.204 -->
204
the atlas for the aspiring network scientist
(a)
(b)
Figure 13.14: Two examples
of non planar graphs that can-
not be included in any planar
maximally filtered graph. (a) A
5-clique; (b) a 3,3-biclique.
28 Guido Previde Massara, Tiziana
Di Matteo, and Tomaso Aste. Network
filtering for big data: Triangulated
maximally filtered graph. Journal of
complex Networks, 5(2):161–178, 2016
biclique. Look at Figure 13.14 and try to draw those graphs in two
dimensions without having any edge crossing another one. You’ll
find out that is not possible.
The second cousin of spanning trees is the triangulated maximally
filtered graph28. This was originally proposed as a more efficient
algorithm to extract planar maximally filtered graphs from larger
graphs. However, it also allows to specify different topological con-
straints, which are not necessarily making the graph planar.
13.5
Classic Combinatorial Problems
Graph exploration in general, and shortest paths in particular, are
linked with some of the most famous problems discussed in com-
puter science. We already saw one in Section 12.4 – graph coloring:
how many colors do I need to make sure that I don’t give the same
one to two connected nodes? Here I mention another, related to the
classic Traveling Salesman Problem. In the Traveling Salesman Prob-
lem, we have a set of cities and we want to find the path that allows
us to visit all cities by covering the minimum possible distance.
Figure 13.15: A graph with two
Hamiltonian cycles highlighted
using the edge color. Red =
minimum Hamiltonian; green
= maximum Hamiltonian. The
edge’s thickness is proportional
to its weight.
In this scenario, we are assuming that cities live in a two dimen-
sional space and there is a path between any two cities. However, we
could impose the existence of a road graph that makes some city-city
connections impossible. In this case, we want to find the path of
minimum cost in a graph that visits each node exactly once (i.e. the
minimum Hamiltonian path – see Chapter 10). Figure 13.15 shows an
