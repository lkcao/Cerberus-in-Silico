# X Communities > Multilayer Community Discovery > Multilayer Density

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 581-583. Cite as [Atlas/308_multilayer_density.md p.N].

<!-- p.581 -->
multilayer community discovery
581
24 Manel Hmimida and Rushed
Kanawati. Community detection in
multiplex networks: A seed-centric
approach. NHM, 10(1):71–85, 2015
25 Xiaowen Dong, Pascal Frossard,
Pierre Vandergheynst, and Nikolai
Nefedov. Clustering on multi-layer
graphs via subspace analysis on
grassmann manifolds. IEEE Transactions
on signal processing, 62(4):905–918, 2013
in practice, the parameter ϵ regulates the weight we want to give to
the number of the shared layers of edges uk and vk, over the local
multilayer clustering of nodes u and v. If ϵ = 1 we only care about
clustering together node pairs that connect through the same sets of
layers.
4
5
2
6
7
3
1
Figure 40.10: A multilayer
network, with the edge color
encoding the layer in which it
appears.
Let us consider Figure 40.10 and attempt to estimate the similarity
of node pairs (1, 2) and (1, 3). The pairs share two out of four pos-
sible layers, thus βuk,vk = 0.5. There are also four other paths going
from 1 to 3 that do not use node 2. Both node 1 and 3 have degree
equal to four – remember we don’t count the connections going
through node 2 –, thus |Puv¯k,2| = 4/4 = 1. If we were to set z = 0.6
and ϵ = 0.4, then S(u,k),(v,k) = (0.4 × 0.60.5) + ((1 −0.4) × 1) ∼0.91.
Other adaptations I’m not going to discuss in details are an exten-
sion of local community discovery to multilayer network24. This is
based on redefining the simple concepts of degree and neighborhood
for the multilayer case, and then apply a classical local exploration
approach, as the one we saw in Section 35.5.
Another class of solutions include representing multilayer graphs
in a lower dimensional space with a technique known as “Grassmann
manifold”25.
40.4
Multilayer Density
We have talked about how to find communities in multilayer net-
works. Implicitly, we’re resting on our definition, which is based on
density. But what actually is multilayer density? This turns out to be
an ambiguous concept.
Let’s go back to Figure 40.8 for a moment. Is a group of nodes
“multilayer densely” connected when they are connected in all layers
(Figure 40.8(a))? Or is it that you need to look at all connections
across layers (Figure 40.8(b))? To use a different perspective, let’s
represent multilayer networks with a labeled multigraph. In our
first example, we have a multigraph with connections in all labels.
In the second example we sill have a triangle, so the multigraph is

<!-- p.582 -->
582
the atlas for the aspiring network scientist
26 Michele Berlingerio, Michele Coscia,
and Fosca Giannotti. Finding redundant
and complementary communities
in multidimensional networks. In
Proceedings of the 20th ACM international
conference on Information and knowledge
management, pages 2181–2184, 2011b
dense. But the two concepts are not the same. Which of the two are
we looking at?
This is another case when one has to make their own judgment.
The answer depends on the type of analysis, and the type of data,
you are looking at. In some cases, you want connections in all layers.
In some others, you are ok with looking at all layers to find commu-
nities. You cannot rely on a fixed definition of communities based on
density, because it cannot apply to all scenarios.
Thus, you need to have measures to determine when you are in
one case and when you are in another. I proposed a couple in a paper
of mine26. We decided to call them “redundancy” and “complemen-
tarity”. Note that this redundancy here has nothing to do with the
cousin of the local clustering coefficient we talked about in Section
12.2.
Redundancy is the easiest of the two. To consider a set of nodes
to be densely connected in a multilayer network, we require that
the edges appear in all the layers we are interested in. If we have a
community c containing a set of nodes, and we test it over the set of
layers L, redundancy is simply the share of actual edges over all the
edges we would need to connect every pair of nodes through every
layer:
ρc = ∑
u,v∈Pc
|{l : ∃(u, v, l) ∈E}|
|L| × Pc
,
where Pc is the set of all node pairs in c.
Complementarity is a little trickier, because it is the intersection
of three concepts: variety, exclusivity, and homogeneity. Variety is
through how many different layers nodes in community c connect to
each other. This is simply the number of layers in c divided by the
number of layers in the network: |Lc| −1
|L| −1 . Exclusivity counts how
many pairs of nodes connect in just one layer within c: if Pc,l is the
number of node pairs in c which connect only in layer l, the exclu-
sivity is ∑l∈L Pc,l
|Pc|
. Finally, homogeneity estimates how uniformly the
edges in c distribute across layers, which is 1 −
σc
σmax
c
. Here, σc is the
standard deviation of the distribution of the edges in c across layers,
and it is normalized by its theoretical maximum.
Let’s see some examples to put all these Greek letters to good
use. Let’s consider Figure 40.11, assuming that the network has a
total of three layers. In Figure 40.11(a) we have a high redundancy
case. Since the community includes all layers of the network, the
numerator of redundancy is simply the count of edges: 18. The
denominator is 3 (the number of layers) times the number of node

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
