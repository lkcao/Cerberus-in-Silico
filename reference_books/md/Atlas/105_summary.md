# IV Centrality > Shortest Paths > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 205-206. Cite as [Atlas/105_summary.md p.N].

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

<!-- p.206 -->
206
the atlas for the aspiring network scientist
13.7
Exercises
1. Label the nodes of the graph in Figure 13.12(a) in the order of
exploration of a BFS. Start from the node in the bottom right
corner.
2. Label the nodes of the graph in Figure 13.12(a) in the order of
exploration of a DFS. Start from the node in the bottom right
corner.
3. Calculate all shortest paths for the graph in Figure 13.12(a).
4. What’s the diameter of the graph in Figure 13.12(a)? What’s its
average path length?
