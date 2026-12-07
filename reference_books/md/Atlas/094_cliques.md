# III Simple Properties > Density > Cliques

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 186-187. Cite as [Atlas/094_cliques.md p.N].

<!-- p.186 -->
186
the atlas for the aspiring network scientist
clustering coefficient and can measure the presence of structural
holes around a node. The redundancy of node v is the average num-
ber of edges from a neighbor of v to the other neighbors of v. Con-
sidering again Figure 12.8, one can calculate the redundancy of node
1. It has 4 neighbors, so that’s the denominator. Nodes 2 and 4 are
connected with only one of node 1’s neighbors. Node 3 is connected
with two neighbors of node 1. Finally, node 5’s degree with node 1’s
neighbors is zero. Putting everything together: (1 + 1 + 2 + 0)/4 = 1.
De facto, local clustering is a normalized redundancy. If Rv is the
redundancy, then CCv = Rv/(kv −1) – redundancy can be at most
kv −1 because a neighbor of v can only connect to that many other
neighbors of v, it cannot connect with itself, hence the minus one.
12.3
Cliques
When it comes to clustering and density, you cannot do any better
than having all possible edges among the nodes in your network.
A network will contain many subsets of nodes for which this is
true: you pick k nodes in the network and all possible connections
among them are present. This happens often in social networks:
these complete graphs – as we call them – represent tightly knit
groups of friends. They also get a special name: cliques.
(a) 2-clique.
(b) 3-clique.
(c) 4-clique.
(d) 3,2-clique.
Figure 12.9: The clique zoo.
Formally, the definition of a clique is a subgraph of k nodes and
k(k −1)/2 edges – assuming we’re in the usual case of undirected
unipartite networks. The most general way to refer to a clique of
size k is by calling it a k-clique. So an edge, which is a clique of size
two, is a 2-clique (Figure 12.9(a)). A clique with three nodes is a 3-
clique (Figure 12.9(b)), with four nodes we have a 4-clique (Figure
12.9(c)) and, hopefully, you can generalize from that. A few cliques
get special names too, given to their popularity. We already named
the 3-clique in the previous section as a triangle.
The case of bipartite networks is a peculiar one worth mentioning.
As we know from Section 7.1, in bipartite graphs we’re not allowed
to connect nodes of the same type. So, when we define a clique as
a subset of nodes where “all possible connections among them are
present”, we mean something radically different in a bipartite net-
work. Here, we simply mean that all nodes of V1 type are connected

<!-- p.187 -->
density
187
8 Chris Godsil and Gordon F Royle.
Algebraic graph theory, volume 207.
Springer Science & Business Media,
2013
to all nodes of V2 type. So we call this structure a biclique. Figure
12.9(d) shows an example of biclique made of three nodes of type
1 and two nodes of type 2. We need to modify the way to refer to
specific instances of a biclique: from k-clique to n, m-clique. So the
one in Figure 12.9(d) is a 3,2-clique.
Figure 12.10: An example of
maximal 6-clique containing
a non-maximal 4-clique, high-
lighted with the blue outline.
It follows from the definition of a clique that any k-clique will
contain many (k −1)-cliques, down to 2-cliques. If you have all
possible edges between six nodes, you can pick any five (four, three,
...) of those six nodes and they’re all connected to each other – by
definition. Figure 12.10 provides a depiction of this reasoning. We
want to distinguish between cliques that are contained in other
cliques, and cliques that aren’t. We call the latter maximal cliques:
the set of nodes to which you cannot add any other node and still
make it a clique.
12.4
Independent Sets
Just like matter has anti-matter, also cliques have anti-cliques. By
definition, a clique is a set of nodes all connected to each other. The
anti-clique, which we call “independent set” is a set of nodes none
of which are connected to each other8. Figure 12.11 shows a possible
subdivision of a graph into independent sets.
Note that, in Figure 12.11, I force each node to have a color, i.e. to
Figure 12.11: A graph with
several independent sets, rep-
resented by the color of the
nodes.
