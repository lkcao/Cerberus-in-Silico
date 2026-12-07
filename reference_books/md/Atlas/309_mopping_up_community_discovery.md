# X Communities > Multilayer Community Discovery > Mopping Up Community Discovery

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 583-585. Cite as [Atlas/309_mopping_up_community_discovery.md p.N].

<!-- p.583 -->
multilayer community discovery
583
2
4
1
3
5
(a)
1
3
2
4
5
(b)
Figure 40.11: Two examples of
different types of multilayer
density. The edge color encodes
the layer in which the edge
appears. (a) A high redundancy
case. (b) A high complementar-
ity case.
pairs in the community, which is 10, since we have 5 nodes. Thus the
redundancy is 18/30 = 0.6.
Figure 40.11(b) is instead a high complementary case. Variety is 1
by definition, since the community contains all layers of the network.
Exclusivity is 9/10, because there is one pair of nodes (nodes 2 and 3)
which is connected in two layers, and thus it is not counted. Finally,
the standard deviation of the distribution of the edges in c across
layers is the standard deviation of the vector [5, 1, 5], since there are
five edges in the red and green layer, and only one in the blue layer.
This is ∼1.88, which is exactly two thirds of the maximum possible,
leaving us with a total homogeneity of 0.33. Thus, complementarity
is 1 × 0.9 × 0.33 = 0.297, penalized by the low representation of the
blue layer in the community.
40.5
Mopping Up Community Discovery
We have finally reached the end of this extremely simplified trip
through community discovery. It all started with a simple, nothing-
up-my-sleeve definition of what communities are in complex net-
works:
Communities are groups of nodes densely connected to each other and
sparsely connected to nodes outside the community.
Yet, as we progressed in this journey, we realized that there is a
gazillion ways in which such definition needs to be stretched, it is
not the full story, or simply does not work. To sum up our list of
grievances:
• The standard definition implies assortative communities: nodes
in the same communities tend to connect to each other more than
random. However, disassortative communities are a thing as well:
nodes in a disassortative community tend to connect to nodes in
different communities (Section 35.1).

<!-- p.584 -->
584
the atlas for the aspiring network scientist
• If our network is evolving, communities are evolving too. The
information from past communities should be taken somehow
into account, making the communities at time t + 1 a compromise
between their density and their similarity with the communities at
time t (Section 35.4).
• Communities can be local (Section 35.5), meaning that we might
prevent ourselves from discovering all members of a community
and thus leaving out some parts of the network that would make
the community denser.
• Measures defined with the idea of maximizing density and exter-
nal sparsity have counter-intuitive behavior, for instance modular-
ity has resolution limit, degeneracy of good solutions, and limits in
its field of vision (Section 36.1).
• We want communities to be interpretable and/or to tell us some-
thing about the real world properties of the entities we are group-
ing. This can be achieved by finding the communities maximizing
the normalized mutual information of some other data we have
about nodes. While this is a worthwhile task for many real world
applications, it can – and most often does – clash with the in-
ternal density requirement (Section 36.4). This is because node
“meta”data is just data, and it doesn’t necessarily have any rele-
vance to the edge creation process of your network.
• Many networks have a hierarchical community structure, where
we can find communities of communities. However, by definition,
these communities must be more sparsely connected that the
communities forming them. This should not make them any less
valid, as they are a useful tool to explain many natural structures
(Chapter 37).
• It is equally a fact that many real world networks have overlap-
ping communities: nodes can be part of multiple communities
at the same time. But if it is true that the more communities two
nodes have in common the more likely they are to connect, we end
up with networks in which the overlap of communities is denser
than the communities themselves, which contradicts our original
definition (Chapter 38).
• We can find communities in bipartite networks as well. However,
by definition, these communities will be somewhat sparse, given
that we forbid connections between nodes of the same type. We
need to modify our definition of density accordingly (Chapter 39).
• However, there are proper ways to find bipartite communities –
and even regular unipartite communities – by adapting classical

<!-- p.585 -->
multilayer community discovery
585
data clustering algorithms from data mining. These algorithms
will simply take as input the adjacency matrix of the graph as if it
was an attribute table. The meaning of the communities found this
way would change, though: these are not any more nodes densely
connected to each other, but rather nodes connected to the same
neighbors (Section 39.4).
• Finally, as we saw in this chapter, we need to adapt density to the
multilayer case as well. However, this is necessarily an ambiguous
operation with multiple valid alternatives, as multilayer density
can be intended both in a “redundancy” and in a “complemen-
tary” sense.
The moral of this story is that you can intend “communities”
in complex networks in a thousand different ways. Performing
community discovery is not a neutral operation you would do like
adding two numbers. It is a complex problem that starts from the
question: what is a community for me? Or for my data? What am I
actually looking for? Just picking an algorithm because someone tells
you so, or because it is the most used, is guaranteed to misfire.
This is also why, if you encounter somebody who uncritically
tells you the classical definition or uses it in their paper without at
least a mention of these caveats, you should tell them they’re wrong,
otherwise Michele would have written these 100 pages for nothing.
40.6
Summary
1. Multilayer community discovery is the adaptation of community
discovery for networks with multiple edge types. The simplest
approach is to flatten the multilayer structure by collapsing all
layers into a weighted simple graph.
2. Alternatively, you can find communities using a non-multilayer
algorithm on each of your layers separately. Then, you would
merge the results.
3. One can adapt modularity to multilayer networks by adding a
term that takes into account the inter-layer connection strength,
binding the nodes in the communities across layers. There are
similar adaptations for random walks and label percolation ap-
proaches.
4. The concept of “multilayer density” is intrinsically ambiguous.
One could intend it as the requirement of all nodes connected
through all layers at the same time, or in a single different layer for
each node pair.
