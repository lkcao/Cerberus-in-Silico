# II Graph Representations > Extended Graphs > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 118-119. Cite as [Atlas/059_exercises.md p.N].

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

<!-- p.119 -->
8
Matrices
Graphs, with their fancy nodes and edges, are not the only way to
represent a network. One can do so also by using matrices. In fact,
ask some people and they will tell you that everything is a matrix.
What’s a number if not a zero-dimensional tensor (Section 5.3)? I
mean, come on!
Unfortunately, I am not one of those people, so this chapter will
contain only the bare minimum for you to smile and nod while
talking to them.
The reason of having this chapter is because sometimes operations
are more natural to understand with the graph models, and some-
times they are just matrix operations. Which perspective is more
useful – graph vs matrix – often depends on the perspective used by
the researcher(s) discovering a given property of developing a given
tool. So in the book I’ll often switch back and forth between these
two representations, and this chapter is your map not to get lost once
I start rambling about the “supra adjacency matrix”, whatever the
hell that means.
In each of the sections of this chapter we will see a different way
of making a matrix that has a meaningful correspondence to more
and more advanced network structures. These will enable interesting
operations via the linear algebra techniques I introduced in Chapter
5.
8.1
Adjacency Matrix
Basics
The adjacency matrix is a deceptively simple object. Suppose that you
have a group of friends and you want to keep a tally of who’s friend
with whom. You can make a table with one friend per row and one
friend per column. If two people say they know each other, you can
just put a cross in the corresponding cell, as my example shows in
