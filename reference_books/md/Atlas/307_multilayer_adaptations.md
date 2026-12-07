# X Communities > Multilayer Community Discovery > Multilayer Adaptations

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 575-581. Cite as [Atlas/307_multilayer_adaptations.md p.N].

<!-- p.575 -->
multilayer community discovery
575
10 Andrea Tagarelli, Alessia Amelio,
and Francesco Gullo. Ensemble-based
community detection in multilayer
networks. Data Mining and Knowledge
Discovery, 31(5):1506–1543, 2017
11 Dane Taylor, Saray Shai, Natalie
Stanley, and Peter J Mucha. Enhanced
detectability of community structure
in multilayer networks through layer
aggregation. Physical review letters, 116
(22):228301, 2016
12 Desislava Hristova, Mirco Musolesi,
and Cecilia Mascolo. Keep your friends
close and your facebook friends closer:
A multiplex network approach to the
analysis of offline and online social ties.
In Eighth International AAAI Conference
on Weblogs and Social Media, 2014
13 Peter J Mucha, Thomas Richardson,
Kevin Macon, Mason A Porter, and
Jukka-Pekka Onnela. Community
structure in time-dependent, multiscale,
and multiplex networks. science, 328
(5980):876–878, 2010
The last solution for this section is inspired by ensemble cluster-
ing. Again, we have a community per layer. Then we use the same
strategy I outlined in Section 35.6: we consider each community
partition in each layer as a valid clustering of the same underlying re-
lationship via different datasets10. We then find the “true” clustering,
which is the partition that is the closest one to the combination of all
partitions.
Aggregating communities across layers has some benefits. For
instance, it might solve the resolution problem of modularity11 that
I discussed in Section 36.1. However, all these methods have the
downside of relying more or less on the same assumption: that the
layers are correlated to each other. While this might not be a bad
assumption to start with12, disassortative layers exist and might
represent a problem.
40.3
Multilayer Adaptations
Multilayer Modularity
I already mentioned how obsessed networks scientists are with mod-
ularity, so you know what’s coming next: multilayer modularity13.
Suppose we’re using the Louvain method, which grows communities
node by node. If we found a triangle in a layer, can we extend it by
taking a node in a different layer? Intuitively yes, the edge should
count because the node is the same. However, if we were to represent
this as a flat network, the new node is not densely connected to the
rest of the triangle: a node couples only with itself, not with its com-
munity fellows. So the coupling edges have to count in some special
way.
In practice, standard modularity works well in each layer sepa-
rately. Consider Figure 40.3: in modularity, the part testing for the
density of the community is Auv −kukv
2|E| . If we use this same part for
the inter-layer coupling, we would end up with a case in which the
community cannot be expanded across layers, because there are only
sparse connections between layers. A node couples only with itself in
a different layer, not connecting to its community members, making a
multi-layer community sparser than it actually is. So we need to add
something that will allow us to count the coupling links, so that we
don’t end up with the trivial result of all mono-layer communities.
The full formulation of multilayer modularity is the following:
1
2(|E| + |C|) ∑
vusr

Avus −γs
kvskus
2|Es|

δsr + Cvsrδuv

δ(cus, cvr).

<!-- p.576 -->
576
the atlas for the aspiring network scientist
1
2|E|∑
vu [ Avu−k v ku
2|E|]δ(cv ,cu)
This applies only inside a layer
Need to add something to 
consider special coupling 
links
Figure 40.3: The issues in apply-
ing modularity to the multilayer
case. The part looking at the
community density only ap-
plies inside a single layer, thus
we need to add something to it
to consider the special coupling
edges.
Let’s break it down – and you can check Figure 40.4 for a graphical
representation and you can always go back to Section 36.1 to read
more about the notation of classical modularity and compare it with
this formulation. E and C are the sets of (intra-layer) edges and (inter-
layer) couplings. Avus is our multilayer adjacency tensor, it is equal to
1 if nodes u and v are connected in layer s, and it is 0 otherwise. kus
and kvs are the degrees of u and v in layer s, respectively. |Es| is the
number of edges in s.
1
2(|E|+|C|)∑
vusr[(Avus−γs
k vskus
2|Es|)δsr+Cvsrδuv]δ(cus,cvr)
s,r = Layers
u,v = Nodes
If s=r → same layer
Modularity in s
Importance of s
If u=v → same node
Coupling strength
If node u in layer s is in 
the same community as 
node v in layer r
Normalized by number 
of links and coupling 
links
Figure 40.4: The adaptation of
modularity to the multilyer set-
ting. Each part of the formula
is underlined with a color corre-
sponding to its interpretation.
The major complication in multilayer modularity is that we have
many Kronecker deltas (δ). The first is δsr: its role is to make sure
that standard modularity is applied inside a layer (when s = r,
δsr = 1, because s and r are the same layer). The second is δuv and it
checks whether we are looking at two nodes that are coupled across
layers: δuv is 1 if u = v. Note that δsr and δuv are mutually exclusive.
If s = r we are in the same layer and so it must be that u̸ = v,
because we don’t have self loops. On the other hand, if u = v then

<!-- p.577 -->
multilayer community discovery
577
s̸ = r, because by definition coupling connections go across layers,
thus s and r must refer to different layers. Both deltas can be zero if
we’re looking at uncoupled nodes in different layers. The final delta,
δ(cus, cvr) is the same as in standard modularity, it is equal to 1 only
if we are looking at nodes inside the same community, i.e. cus = cvr.
With γs we can regulate how important each layer s is for the
community. In practice, γ is a vector of weights, one per layer s of the
network.
Cvsr is the strength of the coupling link, which is a parameter just
like γ is: you can decide how strong the layer couplings should be.
It matters only when we’re looking at the same node connected by
a coupling link across layer (u = v), and so δuv is 1. In this case,
nothing else matters, because δsr is 0 (because s̸ = r), so the standard
modularity part cancels out.
Just like in standard modularity, only nodes in the same commu-
nity contribute to the sum, so when node u in layer s is in the same
community as node v in layer r (meaning that δ(cus, cvr) = 1). This
is normalized by the number of edges (|E|) across all layers plus all
coupling links (|C|).
(a)
(b)
Figure 40.5: The effect of the
Cvsr parameter on multilayer
modularity. (a) High values im-
ply pillar communities. (b) Low
values imply flat communities
(right).
If you decide that your inter layer couplings are very strong,
you’ll end up with “pillar communities” where nodes tend to favor
grouping with themselves across layers: the inter layer couplings
trump any intra-layer regular edge. If your inter layer couplings
are weak (low Cvsr) then you’ll end up with “flat communities” as
nodes prefer to group with other nodes in the same layer. I show an
example in Figure 40.5.
Instead, γ allows you to indicate some layers as more important
than others, as I show in Figure 40.6. If the purple layer is more
important than the green one, multilayer modularity will group in
the community a node that is not connected with the two nodes in
the green layer. If we flip the γ values to make green more important
than purple, the situation is reversed, and modularity will return

<!-- p.578 -->
578
the atlas for the aspiring network scientist
(a)
(b)
Figure 40.6: The effect of the γs
parameter on multilayer mod-
ularity. (a) High γ for the top
(purple) community and low
for the mid (green) community.
(b) Low γ for the top (purple)
community and high for the
mid (green) community.
14 Inderjit S Jutla, Lucas GS Jeub, and
Peter J Mucha. A generalized louvain
method for community detection imple-
mented in matlab. URL http://netwiki.
amath. unc. edu/GenLouvain, 2011
15 Zhana Kuncheva and Giovanni
Montana. Community detection
in multiplex networks using locally
adaptive random walks. In ASONAM,
pages 1308–1315. ACM, 2015
16 Manlio De Domenico, Andrea Lan-
cichinetti, Alex Arenas, and Martin
Rosvall. Identifying modular flows on
multilayer networks reveals highly over-
lapping organization in interconnected
systems. Physical Review X, 5(1):011027,
2015a
17 Lucas GS Jeub, Michael W Mahoney,
Peter J Mucha, and Mason A Porter.
A local perspective on community
structure in multilayer networks.
Network Science, 5(2):144–163, 2017
different communities.
An alternative way to adapt modularity maximization to multi-
layer networks is to adapt the Louvain algorithm (see Section 37.1) to
handle networks with multiple relation types14.
Other Approaches
Modularity is not the only algorithm that can be adapted to multi-
layer networks. Following the same strategy we applied for bipartite
networks, we can adapt the kitchen sink of community discovery to
multilayer structures.
The random walks approach can be multilayer15,16. In practice, we
have a random walker that normally selects edges in the same layer,
but it has a special rule that sometimes allows it to go through a
coupling edge, and then resume its normal random walk. Figure 40.7
shows an example of such a move. Many ways have been proposed
to expand random walks to multilayer networks, and a special set of
algorithms focuses on local-first community discovery. We center our
focus on a specific (set of) query nodes and we find the communities
surrounding them17,18.
Similarly, one could propagate labels across layers with special
Figure 40.7: In multilayer ran-
dom walk community discov-
ery, the random walker (orange)
has a certain probability to
perform a layer jump (brown).

<!-- p.579 -->
multilayer community discovery
579
18 Roberto Interdonato, Andrea Tagarelli,
Dino Ienco, Arnaud Sallaberry, and
Pascal Poncelet. Local community
detection in multilayer networks.
DMKD, 31(5):1444–1479, 2017
19 Oualid Boutemine and Mohamed
Bouguessa. Mining community struc-
tures in multidimensional networks.
TKDD, 11(4):51, 2017
20 Nazanin Afsarmanesh and Matteo
Magnani. Finding overlapping com-
munities in multiplex networks. arXiv
preprint arXiv:1602.03746, 2016
21 Caterina De Bacco, Eleanor A Power,
Daniel B Larremore, and Cristopher
Moore. Community detection, link
prediction, and layer interdependence
in multilayer networks. Physical Review
E, 95(4):042317, 2017
22 Natalie Stanley, Saray Shai, Dane
Taylor, and Peter J Mucha. Cluster-
ing network layers with the strata
multilayer stochastic block model.
IEEE transactions on network science and
engineering, 3(2):95–105, 2016
rules19, and thus adapt the fast label propagation algorithm to find
multilayer communities. First, we cannot use synchronous label
propagation: like in the bipartite case, also for multilayer networks
we could be stuck with label oscillation (Section 39.3), this time across
layers. Second, the authors define a quality function that regulates
the propagation of labels. This is done because there might be layers
that are relevant for a community and layers that are not. We do not
want a community, which is very strong in some layers, to “evaporate
away” just because in most layers the nodes are not related.
Next on the menu is k-clique percolation20. In this scenario, we
need to redefine a couple of concepts, particularly what a clique is
in a multilayer network, and how we determine when two multiplex
cliques are adjacent. For the first case, we need to talk about k-l-
cliques: a set of k nodes all connected through a specific set of l
layers. Moreover, there are two ways for nodes to be all connected
via the layers: all pairs of nodes could be connected in all layers at
the same time, or they could be connected in only one layer at a time.
The first type of clique is an k-l-AND-clique, the second type is a
k-l-OR-clique. Figure 40.8 shows an example.
(a)
(b)
Figure 40.8: (a) A 3-3-AND-
clique. (b) A 3-3-OR-clique.
It becomes clear that two k-l-cliques might share (k −1) nodes
across different layers. In such a case, we need some care in defining
a parameter to regulate percolation. We need a minimum number
m of shared layers to allow the percolation. If the two cliques do not
share at least m layers, even if they share k −1 nodes they are not
considered adjacent. Figure 40.9 shows an example.
3
1
2
4
(a)
1
2
4
3
(b)
Figure 40.9: Two 2,2-cliques
sharing a 1,2-clique. The edge
color represents the edge layer.
If m = 1 (a) does NOT percolate
because the rightmost clique
does not share a layer with
the leftmost clique; (b) DOES
percolate, since the two cliques
share the blue layer.
The final adaptation we consider is the stochastic blockmodels21,22.
Just like we saw for overlapping and bipartite SBMs, we need to
add an additional matrix into our expectation maximization frame-

<!-- p.580 -->
580
the atlas for the aspiring network scientist
23 Raul J Mondragon, Jacopo Iacovacci,
and Ginestra Bianconi. Multilink
communities of multiplex networks.
PloS one, 13(3):e0193821, 2018
work. For overlapping and hierarchical SBMs it was a community-
community matrix telling us how strongly communities connect to
each other. In this case, instead, we have a layer-layer matrix telling
how likely it is for two layers to have the same edges.
This is neat, because it allows us to model assortative, disassorta-
tive, and non-assortative layer relationships. In the first case, being
connected in a layer increases the chances of being connected in
the other layer: it is more likely to be friends on Facebook if we are
also friends in real life. The second case is the opposite: a relation
in one layer makes it harder to be connected on another: if you at-
tack me in an online game it’s less likely that we’ll be friend. The
non-assortative case covers the scenario in which being connected in
a layer gives us no information on whether we’re connected in the
other.
All these cases – the special layer-layer jump probability in random
walks, the quality function in label propagation, and the layer-layer
probability matrix in SBM – allow us to select the relevant layers for
a multilayer community. Thus, we can keep a node group together
even if in many layers the nodes don’t connect to each other, proba-
bly because those layers were disassortative with the layers in which
the community appears.
Still an adaptation of already existing methods, but more properly
multilayer, is the approach of multilink similarity23. This is heavily
inspired by the hierarchical link clustering we saw in the overlapping
case (Section 38.5). The objective is the same: to define a link-link
similarity measure that we can use to progressively merge link
communities in a hierarchical fashion.
The similarity measure for multilayer networks is:
S(u,k),(v,k) = ϵzβuk,vk + (1 −ϵ)|Puv¯k,2|.
Here, ϵ and z are parameters between 0 and 1 you can set. The real
work is made by βuk,vk and P. βuk,vk takes values between 0 and 1,
and it is one minus the share of layers in common connecting uk and
vk. So, for instance, if the node pairs uk and vk connect in mutually
exclusive layers – i.e. no layers in common – then βuk,vk = 1. On the
other hand, if they connect in exactly the same layers and no other
layer, then βuk,vk = 0. Since our parameter z is between 0 and 1, the
whole term tells us how much we weight in the link-link similarity
the absence of layers, because mutually exclusive layer set will just be
z1 = z.
|Puv¯k,2| is instead the count of paths of length 2 between u and v
that do not pass through k, plus the number of layers in which u and
v connect directly to each other. This is normalized by the lowest
degree between u and v, excluding all connections going to k. Thus,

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
