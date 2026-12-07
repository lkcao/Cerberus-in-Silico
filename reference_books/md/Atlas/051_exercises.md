# II Graph Representations > Basic Graphs > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 102-103. Cite as [Atlas/051_exercises.md p.N].

<!-- p.102 -->
102
the atlas for the aspiring network scientist
6.5
Summary
1. The mathematical representation of a network is the graph: a
collection of nodes – the actors of the network –, and edges – the
connections among those actors. In a simple graph, no additional
feature can be added, and there is only one edge between a pair of
nodes.
2. If connections are not symmetric, meaning that if you consider
me your friend I don’t necessarily consider you mine, then we
have directed graphs. In directed graphs, edges have a direction so
relations flow one way, unless there is a reciprocal edge pointing
back.
3. In weighted graphs, connections can be more or less strong, indi-
cated by the weight of the edge, a numerical quantity. It doesn’t
have to be a discrete number, nor necessarily positive: for instance
in correlation networks you can have negative continuous weights.
4. Weights can have two meanings: proximity – the edge is the
strength of a friendship –, or distance – the edge is a cost to pay
to cross from one node to another. Different semantics imply that
some algorithms’ results should be interpreted differently.
5. Simple networks are networks whose topology can be fully de-
scribed with simple rules. For instance, in regular lattices you
place nodes uniformly in a space and you connect them with their
nearest neighbors.
6.6
Exercises
1. Calculate |V| and |E| for the graph in Figure 6.1(c).
2. Mr. A considers Ms. B a friend, but she doesn’t like him back. She
has a reciprocal friendship with both C and D, but only C con-
siders D a friend. D has also sent friend requests to E, F, G, and
H but, so far, only G replied. G also has a reciprocal relationship
with A. Draw the corresponding directed graph.
3. Draw the previous graph as undirected and weighted, with the
weight being 2 if the connection is reciprocal, 1 otherwise.
4. Draw a correlation network for the vectors in http://www.networkatlas.
eu/exercises/6/4/data.txt, by only drawing edges with positive
weights, ignoring self loops.

<!-- p.103 -->
7
Extended Graphs
The world of simple graphs is... well... simple. The only thing com-
plicating it a bit so far was adding some information on the edges:
whether they are asymmetric – meaning (u, v)̸ = (v, u) – and whether
they are strong or weak. Unfortunately, that’s not enough to deal
with everything reality can throw your way. In this chapter, I present
even more graph models, which go beyond the simple addition of
edge information.
7.1
Bipartite Graphs
So far we have talked about networks in which relations run between
peers: nodes are all the same to us. But nodes might belong to two
distinct classes. And connections can only be established between
members of different classes. Figure 7.1 provides an example. In
a social network without node attributes nor types, anybody can
be friend with anybody else and there isn’t much to distinguish
two nodes. But if we want to connect cops with the thieves they
catch, then we are establishing additional connecting rules. Thieves
don’t catch each other. And, hopefully, cops aren’t thieves. Another
example could be connecting workers to the buildings hosting their
offices.
Stripping down the model to a minimum, bipartite networks are
(a)
(b)
Figure 7.1: (a) A simple graph
representing a social network
with no additional constraints.
(b) A cop-thief bipartite net-
work: nodes can be either a cop
or a thief, and cops can only
catch (connect to) thieves.
