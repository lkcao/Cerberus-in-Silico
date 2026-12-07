# II Graph Representations

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 90-91. Cite as [Atlas/044_ii_graph_representations.md p.N].

<!-- p.90 -->
Part II
Graph Representations

<!-- p.91 -->
1 John Adrian Bondy, Uppaluri Siva Ra-
machandra Murty, et al. Graph theory
with applications, volume 290. Citeseer,
1976
2 Douglas Brent West et al. Introduction
to graph theory, volume 2. Prentice hall
Upper Saddle River, 2001
3 Reinhard Diestel. Graph theory.
Springer Publishing Company, Incorpo-
rated, 2018
4 Jonathan L Gross and Jay Yellen. Graph
theory and its applications. CRC press,
2005
5 The understatement of the century.
6
Basic Graphs
6.1
Simple Graphs
Every story should start from the beginning and, in this case, in
the beginning was the graph1,2,3,4. To explain and decompose the
elements of a graph, I’m going to use the recurrent example of social
networks. The same graph can represent different networks: power
grids, protein interactions, financial transactions. Hopefully, you can
effortlessly translate these examples into whatever domain you’re
going to work.
Let’s start by defining the fundamental elements of a social net-
work. In society, the fundamental starting point is you. The person.
Following Euler’s logic that I discussed in the introduction, we want
to strip out the internal structure of the person to get to a node. It’s
like a point in geometry: it’s the fundamental concept, one that you
cannot divide up into any sub-parts. Each person in a social network
is a node – or vertex; in the book I’ll treat these two terms as syn-
onyms. We can also call nodes “actors” because they are the ones
interacting and making events happen – or “entities” because some-
times they are not actors: rather than making things happen, things
happen to them. “Actor” is a more specific term which is not an
exact synonym of “node”, but we’ll see the difference between the
two once we complicate our network model just a bit5, in Section 7.2.
To add some notation, we usually refer to a graph as G. V indi-
cates the set of G’s vertices. Since V is the set of nodes, to refer to the
number of nodes of a graph we use |V| – some books will use n, but
I’ll try to avoid it. Throughout the book, I’ll tend to use u and v to
indicate single nodes.
So far, so good. However, you cannot have a society with only one
individual. You need more than one. And, once you have at least two
people, you need interactions between them. Again, following Euler,
for now we forget about everything that happens in the internal struc-
ture of the communication: we only remember that an interaction is
