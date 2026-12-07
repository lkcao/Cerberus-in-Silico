# X Communities > Overlapping Coverage > Latent Structural Approaches

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 551-553. Cite as [Atlas/291_latent_structural_approaches.md p.N].

<!-- p.551 -->
overlapping coverage
551
4
0
2
3
4-5
2
(a)
8
4-5
2-3
(b)
2
1
5
3
4
1
(c)
Figure 38.8: (a-b) Merging the
nodes connected by the weakest
pair betweenness edges. (c) The
resulting split in the original
graph.
original graph that passed through node 1. In this case, there are
two shortest paths using the (4, 1) and (1, 3) edges: the one going
from node 4 to node 3 and the one going from node 3 to node 4. We
can represent the pair betweenness of all neighbors of node 1 with a
weighted clique (Figure 38.7(b)).
To find the split we use a simple algorithm: we identify the edges
with the lowest pair betweenness and we merge the nodes connected
by those edges (Figures 38.8(a-b)). At each merge, we sum up the
pair betweennesses of all edges that got merged together by the merg-
ing of the node. Once we have one remaining edge, the resulting
split is the best one. The reason is that edges with low pair between-
ness are likely to be in the same community. Once you identify the
split (Figure 38.8(c)), it is easy to find disjoint communities and then
merge them into overlapping.
38.4
Latent Structural Approaches
In this section we have a collection of methods that make an as-
sumption: the observed community division of the network is the
result of a latent structure. In this latent structure, we have nodes
assigned to communities. Then, the probability of observing an edge
between two nodes is proportional to the number of communities the
two nodes have in common in the latent structure. The two classes
of approaches in this category I consider are Mixed Membership
Stochastic Blockmodels (MMSB) and the community affiliation graph.
Mixed Membership Stochastic Blockmodels
The description of the latent structural approaches I just wrote
should turn on a light bulb in your head. The idea that the proba-
bility of connecting two nodes is dependent on a latent community
partition is not new: it is exactly the starting point of the stochastic
blockmodel approach. In SBM, we assume there is a partition of
nodes and we assign a higher probability of connection between

<!-- p.552 -->
552
the atlas for the aspiring network scientist
24 Edoardo M Airoldi, David M Blei,
Stephen E Fienberg, and Eric P Xing.
Mixed membership stochastic block-
models. Journal of Machine Learning
Research, 9(Sep):1981–2014, 2008
25 Wenjie Fu, Le Song, and Eric P
Xing. Dynamic mixed membership
blockmodel for evolving networks. In
Proceedings of the 26th annual interna-
tional conference on machine learning,
pages 329–336. ACM, 2009
26 Eric P Xing, Wenjie Fu, Le Song,
et al. A state-space mixed membership
blockmodel for dynamic network
tomography. The Annals of Applied
Statistics, 4(2):535–566, 2010
27 Qirong Ho, Le Song, and Eric Xing.
Evolving cluster mixed-membership
blockmodel for time-evolving networks.
In Proceedings of the Fourteenth Interna-
tional Conference on Artificial Intelligence
and Statistics, pages 342–350, 2011
28 Kevin S Xu and Alfred O Hero.
Dynamic stochastic blockmodels:
Statistical models for time-evolving
networks. In International conference
on social computing, behavioral-cultural
modeling, and prediction, pages 201–210.
Springer, 2013
29 Tracy M Sweet, Andrew C Thomas,
and Brian W Junker. Hierarchical mixed
membership stochastic blockmodels for
multiple networks and experimental
interventions. Handbook on mixed
membership models and their applications,
pages 463–488, 2014
30 Jae Dong Noh, Hyeong-Chai Jeong,
Yong-Yeol Ahn, and Hawoong Jeong.
Growing network model for community
with group structure. Physical Review E,
71(3):036131, 2005
31 Jaewon Yang and Jure Leskovec.
Overlapping community detection at
scale: a nonnegative matrix factorization
approach. In Proceedings of the sixth ACM
international conference on Web search and
data mining, pages 587–596. ACM, 2013
nodes in the same partition than the one between nodes in different
partitions. The little problem we need to solve now is how to make
this mathematical machinery work when we want to allow nodes
to be part of multiple communities. That solution constitutes the
Mixed Membership Stochastic Blockmodels24, an object that I already
mentioned in Section 18.2.
The trick here is that we represent each node’s membership as
a vector. The vector tells us how much the node belongs to a given
community. Then, we also have a community-community matrix,
that tells us the probability of a node belonging to community c1
to connect to a node belonging to a community c2. These are the
two ingredients that replace the simple community partition in the
regular SBM. From this moment on, you attempt to find the set
of community affiliation vectors and the community-community
probability matrix that are most likely to reproduce your observed
data, exactly as you do in SBM.
Just like we saw in Section 35.4, we can have dynamic MMSB,
adding time to the mix25,26,27,28: the community affiliation vectors
and the community-community matrix can change over time. There
is also a hierarchical (Chapter 37) variant of MMSB, allowing a nested
community structure29.
Community Affiliation Graph
Affiliations graphs have been often used to describe the overlapping
community structure of real world networks30. In a community
affiliation graph you assume that you can describe your observed
network with a latent bipartite network. In this bipartite network,
the nodes of one type are the nodes of your observed network. The
other type, the latent nodes, represent your communities. Nodes are
connected to the communities they belong to. This is the community
affiliation graph, because it describes the affiliations to communities
of your nodes.
Figure 38.9 shows a representation of a community affiliation
graph. Of course, you can build such a graph easily once you already
know to which communities the nodes belong. The hard part is
finding out the best representation. There are a few ways to do so,
usually relying on the expectation maximization algorithm that is
also at the basis of the MMSB. One such approach is BigClam31,
which uses non-negative matrix factorization as the guiding principle
(see Section 5.6 for a refresher).

<!-- p.553 -->
overlapping coverage
553
2
8
3
7
4
5
6
1
1 1
1 0
1 2
9
1 3
(a)
2
3
4
5
1
1 3
1 2
1 1
1 0
9
8
7
6
(b)
Figure 38.9: (a) A graph with
overlapping communities indi-
cated by the colored outlines.
(b) Its corresponding com-
munity affiliation graph. The
community latent nodes are
triangular and their color cor-
responds to the color used in
(a).
32 TS Evans and Renaud Lambiotte. Line
graphs, link partitions, and overlapping
communities. Physical Review E, 80(1):
016105, 2009
38.5
Clustering Links
An alternative approach is to look at edges. Why looking at edges?
Because people can be in multiple communities, as we saw: work
mates, school mates, etc. However, a link usually is created for one
single reason: you met that person in one situation and that’s the
defining characteristic of your relationship. You originally met u as
a work colleague, and v as a school mate. So one can cluster links
with a non-overlapping method and say that a person is part of all
the communities to which their edges belong.
There can be many similarity measures and link communities
can be found by adapting and optimizing such functions to the link
community case.
Line Graphs
To cluster the edges rather than the nodes we can transform the
network into its corresponding line graph32. In a line graph, as we
saw in Section 6.1, the edges become nodes and they are connected
if they’re incident on the same node. A way to do so is to generate a
weighted line graph.
2
4
3
5
1
(a)
5
4
1
2-3
1-3
1-2
1-4
4-5
3
2
1-5
(b)
Figure 38.10: (a) A simple
graph. (b) A bipartite version of
(a) connecting each node to its
edges.
To create a line graph you first transform the network into bi-
partite connecting the nodes to the edges they are connected to, as
Figure 38.10 shows. Then you project this network over the edges.
The most important thing to define is how to weight the edges in
