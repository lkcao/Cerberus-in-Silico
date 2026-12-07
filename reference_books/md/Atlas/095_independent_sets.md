# III Simple Properties > Density > Independent Sets

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 187-188. Cite as [Atlas/095_independent_sets.md p.N].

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

<!-- p.188 -->
188
the atlas for the aspiring network scientist
9 Tommy R Jensen and Bjarne Toft.
Graph coloring problems, volume 39. John
Wiley & Sons, 2011
belong to at least an independent set. I could find a larger indepen-
dent set, for instance the purple node could make an independent set
with the two red nodes it isn’t connected to – since they are not con-
nected to each other. The task of finding an independent set coverage
of a graph is called graph coloring and it’s a classical graph theory
problem9. Solving graph coloring tells you, for instance, how many
colors you need to use for your map such that no two neighboring
countries share the same hue – in this case you represent countries as
nodes and connect two countries if they share a land border.
When it comes to independent sets, you should not confuse the
maximal independent set with the maximum independent set. A maxi-
mal independent set, just like a maximal clique, is an independent set
to which you cannot add any node and still make it an independent
set. The green set in Figure 12.11 is maximal because the two green
nodes are connected to all other nodes in the graph.
On the other hand, the maximum independent set is simply the
largest possible independent set you can have in your network. In
Figure 12.11, the red set is the maximum independent set, or at least
one of the many possible independent sets of size 3. Finding the
largest possible independent set is an interesting problem, because it
tells you something about the connectivity of the graph. It also has
applications in graph mining – see Section 41.5.
12.5
Summary
1. We define a network’s density as the number of its edges divided
by the total possible amount of edges, which is a different number
depending whether your network is directed or not.
2. Real world networks tend to be sparse, meaning that the density is
usually lower than a few percentage points.
3. A way to estimate a local density by looking at the neighborhood
of a node is the clustering coefficient: the number of common
neighbors around node u connected to each other. There are
global, local, and average versions of the clustering coefficient,
sometimes known as transitivity.
4. Differently from density, many real world networks have very
high clustering.
5. A (sub)graph with density equal to one is a clique: a set of nodes
all connected to each other. Bipartite networks have bicliques.
6. The opposite of a clique is an independent set: a group of nodes
none of which connects to any other member of the group.
