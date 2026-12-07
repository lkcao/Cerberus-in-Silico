# III Simple Properties > Density > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 188-189. Cite as [Atlas/096_summary.md p.N].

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

<!-- p.189 -->
density
189
12.6
Exercises
1. Calculate the density of hypothetical undirected networks with
the following statistics: |V| = 26, |E| = 180; |V| = 44, |E| = 221;
|V| = 8, |E| = 201. Which of these networks is an impossible
topology (unless we allow it to be a multigraph)?
2. Calculate the density of hypothetical directed networks with the
following statistics: |V| = 15, |E| = 380; |V| = 77, |E| = 391;
|V| = 101, |E| = 566. Which of these networks is an impossible
topology (unless we allow it to be a multigraph)?
3. Calculate the global, average and local clustering coefficient for
the network in http://www.networkatlas.eu/exercises/12/3/
data.txt.
4. What is the size in number of nodes of the largest maximal clique
of the network used in the previous question? Which nodes are
part of it?
5. What is the size in number of nodes of the largest independent
set of the network used in the previous question? (Approximate
answers are acceptable) Which nodes are part of it?
