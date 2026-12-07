# X Communities > Multilayer Community Discovery > Layer by Layer

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 573-575. Cite as [Atlas/306_layer_by_layer.md p.N].

<!-- p.573 -->
multilayer community discovery
573
(a)
(b)
Figure 40.1: (a) A multilayer
network. (b) A weighted flatten-
ing of (a). An edge’s width is
proportional to its weight.
5 Marya Bazzi, Mason A Porter, Stacy
Williams, Mark McDonald, Daniel J
Fenn, and Sam D Howison. Community
detection in temporal multilayer
networks, with an application to
correlation networks. Multiscale Modeling
& Simulation, 14(1):1–41, 2016
layer version of it such that its clustering coefficient is maximized.
As with the bipartite case, simplistic solutions create problems.
The issue is the same: we lose information. When we translate a
layer into a weight, we don’t know any more which type of links
we’re looking at. Some types of links might contribute differently
to the communities. Moreover, flattening is not always possible,
or at least not straightforward. If a node in one layer is coupled
with multiple nodes in another layer, how do we represent it in the
flattened network?
40.2
Layer by Layer
There is another solution that is slightly more sophisticated than flat-
tening a multilayer network but that at the same time doesn’t require
you to go fully multidimensional in your analysis. It is performing
community discovery separately on each layer of your network and
then somehow combine your results. This is sort of like the approach
of dynamic community discovery where you perform your detection
on each snapshot of the network and then you aggregate the results
(Section 35.4).
In fact, one could see each snapshot of the network as a layer –
or vice versa: each layer as a snapshot. Thus anything we do on an
evolving network we could also do on a multilayer one. And – why
not? – we could even have evolving multilayer networks, putting
the two together5. The solution is not ideal, though, because there
are many assumptions you have on a dynamic networks that you
might break on a multilayer network – and vice versa. For instance,
in a dynamic graph you have some sort of continuity assumption:
one snapshot should be, in principle, similar to the next. There is no
requirement of similarity between layers: in fact, they can even be
strongly anti-correlated.
For these reasons, you need some specialized community discov-
ery approaches. In one approach, one could build a matrix where

<!-- p.574 -->
574
the atlas for the aspiring network scientist
6 Lei Tang, Xufei Wang, and Huan Liu.
Community detection via heteroge-
neous interaction analysis. Data mining
and knowledge discovery, 25(1):1–33, 2012
7 Michele Berlingerio, Fabio Pinelli, and
Francesco Calabrese. Abacus: frequent
pattern mining-based community dis-
covery in multidimensional networks.
Data Mining and Knowledge Discovery, 27
(3):294–320, 2013c
8 Arlei Silva, Wagner Meira Jr, and
Mohammed J Zaki. Mining attribute-
structure correlated patterns in large
attributed graphs. Proceedings of the
VLDB Endowment, 5(5):466–477, 2012
9 Zhiping Zeng, Jianyong Wang, Lizhu
Zhou, and George Karypis. Coherent
closed quasi-clique discovery from large
dense graph databases. In Proceedings
of the 12th ACM SIGKDD international
conference on Knowledge discovery and
data mining, pages 797–802. ACM, 2006
each row is a node and each column is the partition assignment for
that node in a specific layer6. This is then a |V| × |C| matrix. Then one
could perform kMeans on it, finding clusters of nodes that tend to be
clustered in the same communities across layers.
A similar approach7 uses frequent pattern mining, a topic we’ll see
more in depth in Section 41.4. For now, suffice to say that we again
perform community discovery on each layer separately. Each node
can then be represented as a simple list of community affiliations. We
then look for sets of communities that are frequently together: these
are communities sharing nodes across layers.
Node
L1
L2
L3
1
C1L1
C1L2
C1L3
2
C1L1
C1L2
C1L3
3
C1L1
C1L2
C1L3
4
C2L1
C1L2
C1L3
5
C2L1
C1L2
C2L3
6
C2L1
C1L2
C3L3
7
C1L1
C2L2
C3L3
8
C2L1
C2L2
C3L3
9
C2L1
C2L2
C3L3
10
C1L1
C2L2
C2L3
(a)
MLComm
SLComms
MLC1
C1L1, C1L2, C1L3
MLC2
C2L1, C1L2
MLC3
C2L2, C3L3
(b)
MLComm
Nodes
MLC1
1, 2, 3
MLC2
4, 5, 6
MLC3
7, 8, 9
(c)
Figure 40.2: (a) The communi-
ties found in each layer of each
node. (b) The merged multi-
layer communities. (c) The final
node-community affiliation.
Figure 40.2 shows an example. In Figure 40.2(a) we have the
communities found for each layer for each node. Then we decide that
we want to merge communities if they have at least three nodes in
common, i.e. they appear in at least three rows of the table.
Figure 40.2(b) shows the multilayer communities mapping and
there are many interesting things happening. First, we only want
maximal sets, meaning that we aren’t interested in returning C1L1 by
itself if we also find it in a larger set of communities. Second, we are
ok if a community gets merged in different sets – i.e. the multilayer
communities can overlap –: C1L2 is part of two maximal sets, MLC1
and MLC2. Figure 40.2(c) shows the final output: the multilayer com-
munity affiliation. A node is part of a multidimensional community
if it is part of all communities composing it.
Node 10 is an example of a final interesting thing: it is part of
no multidimensional community because its affiliation is a weird
combination of communities. We can decide to let it be without com-
munity affiliation, or to allow it to be part only of its non-multilayer
communities.
There are other algorithms solving the same problem and inspired
by frequent pattern mining8,9.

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
