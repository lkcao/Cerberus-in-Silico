# IV Centrality > Shortest Paths > Classic Combinatorial Problems

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 204-205. Cite as [Atlas/104_classic_combinatorial_problems.md p.N].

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

<!-- p.205 -->
shortest paths
205
example, with two Hamiltonian paths of different costs highlighted
in red and green.
Such problems have a huge importance in computer science
because they are classical examples of NP-hard problems. These
problems have no known polynomial-time solution, meaning that
we can usually only find approximate solutions in a reasonable time.
Finding the best solution would require brute force algorithms whose
time complexity make them unsuitable for problems of large size –
i.e. if your graph has more than a handful nodes.
Combinatorics and graphs have a much deeper relationship that
this one, though. A vast number of problems in combinatorics can be
represented as a graph problem, and often graphs are the best tool to
solve them. Two other examples are the classic SAT problem, where
we want to know if there is a true/false assignment so that a set of
logical propositions is not contradictory; and vehicle routing, where
we want to find the optimal set of routes for several vehicles to reach
their destinations from their origins.
13.6
Summary
1. There are many ways to explore a graph structure. Breadth-First
Search means to explore all neighbors of a node before exploring
their neighbors; Depth-First Search means to explore a neighbor’s
neighbors before moving on to the next direct neighbor; random
node and edge access means to explore one node or edge at a time
ignoring the graph’s topology.
2. Shortest paths are the paths connecting two arbitrary nodes in the
network using the minimum possible number of edges. In directed
networks you have to respect the edge’s direction, in weighted
networks you have to minimize (or maximize, depending on the
problem definition) the sum of the edge weights.
3. The most common algorithms to solve shortest path finding are
Dijkstra (if you have a fixed origin and destination) or Floyd-
Warshall (if you are calculating the shortest paths between all pairs
of nodes in the network).
4. Two important network connectivity measures are the diameter
and the average path length. The diameter is the length of the
longest shortest path. The average path length is the average
length of all shortest paths in the network.
5. A minimum spanning tree is a tree connecting all nodes in the
network which minimizes the sum of edge weights.
