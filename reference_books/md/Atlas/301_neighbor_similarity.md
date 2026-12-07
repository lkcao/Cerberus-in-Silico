# X Communities > Bipartite Community Discovery > Neighbor Similarity

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 568-570. Cite as [Atlas/301_neighbor_similarity.md p.N].

<!-- p.568 -->
568
the atlas for the aspiring network scientist
15 Simone Daminelli, Josephine Maria
Thomas, Claudio Durán, and Carlo Vit-
torio Cannistraci. Common neighbours
and the local-community-paradigm for
topological link prediction in bipartite
networks. New Journal of Physics, 17(11):
113037, 2015
with ηuvz = 1 + suvz. In practice, the number of possible squares
(in the denominator) is the number of actual squares plus how many
additional squares you could have given u’s and v’s free edges, edges
not involved in any square. Here, u and v are the nodes of the same
type.
a
b
z
d
c
u
v
Figure 39.5: An example of
bipartite network on which we
can calculate the local cluster-
ing coefficient of node z.
Consider Figure 39.5. In the figure, suvz = 1, because nodes u, v,
and z are involved in one square. As a consequence, ηuvz = 2. Since
ku = 4 and kv = 3, we know that there could be suvz + (ku −ηuvz) +
(kv −ηuvz) = 1 + (4 −2) + (3 −2) = 4 squares between the nodes:
uvza (which exists), uvzb, uvzc, and uvzd (which do not exist). Since
z has no additional neighbors, its local clustering coefficient is thus
1/4.
Once you have a properly defined local node clustering measure,
you can use it to derive the corresponding edge clustering measure.
Then, you can apply the same edge splitting algorithm we explored
in the hierarchical community discovery case to find hierarchical
bipartite communities.
39.4
Neighbor Similarity
A wholly different category of approaches tries to look at the adja-
cency matrix of a bipartite graph under a different perspective. The
point of a community in a bipartite network is not that the nodes
connect densely to each other, but that they connect to the same
neighbors – nodes of the other type. Thus it’s not much about inter-
nal density as it is about structural similarity (Section 15.2). Some
approaches use some sort of common neighbor approach15.
Figure 39.6 shows a way to perform such a mental pivot. In a
regular unipartite network – Figure 39.6(a) – we’re looking at a
community as a set of nodes that connect to each other. In a bipartite
network – Figure 39.6(b) – we’re looking at a community as a set of
nodes that connect to the same nodes. Thus, in a bipartite community,
we don’t require two nodes that are part of the same community to
connect to each other.
This is a fully valid definition of community that can be translated

<!-- p.569 -->
bipartite community discovery
569
(a)
(b)
Figure 39.6: (a) A classical
unipartite community. (b) A
bipartite community.
16 Hugo Steinhaus. Sur la division des
corp materiels en parties. Bull. Acad.
Polon. Sci, 1(804):801, 1956
17 James MacQueen et al. Some methods
for classification and analysis of multi-
variate observations. In Berkeley symp on
math statistics and probability, volume 1,
pages 281–297. Oakland, CA, USA, 1967
18 Stuart Lloyd. Least squares quan-
tization in pcm. IEEE transactions on
information theory, 28(2):129–137, 1982
19 Martin Ester, Hans-Peter Kriegel, Jörg
Sander, Xiaowei Xu, et al. A density-
based algorithm for discovering clusters
in large spatial databases with noise. In
Kdd, volume 96, pages 226–231, 1996
20 Inderjit S Dhillon. Co-clustering
documents and words using bipartite
spectral graph partitioning. In SIGKDD,
pages 269–274, 2001
21 Inderjit S Dhillon, Subramanyam
Mallela, and Dharmendra S Modha.
Information-theoretic co-clustering. In
SIGKDD, pages 89–98, 2003
22 Yuval Kluger, Ronen Basri, Joseph T
Chang, and Mark Gerstein. Spectral
biclustering of microarray data: coclus-
tering genes and conditions. Genome
research, 13(4):703–716, 2003
23 Joan Bruna and X Li. Community
detection with graph neural networks.
stat, 1050:27, 2017
to unipartite networks, which generates another way to look at
the community discovery problem. I have showed this as a valid
“community” of community discovery algorithms in Section 35.6.
The change in perspective might seem small at first, but it opens
up a sea of possibilities. When you look at an adjacency matrix as a
simple set of feature vectors, you can perform data clustering on it.
Meaning that you can see a node as a point in a multidimensional
space, a space with as many dimensions as there are nodes of the
other type in the network. Then you can pick any of your favorite
machine learning algorithms, spanning from k-means16,17,18 to
dbscan19, and interpret their clusters as communities.
You should also be encouraged to look at bi-clustering (or co-
clustering) techniques20,21,22. The advantage of such techniques is
that they will cluster the rows and the columns of your matrix at the
same time. In this way, you don’t have to manually map the clusters
you found by looking at the |V1| × |V2| matrix with the ones you
found in the |V2| × |V1| matrix.
The way these methods find clusters is usually by estimating the
pairwise distance (Euclidean or otherwise) between data points. Then
clusters are sets of points that lump together in this complex space.
Hopefully, boundaries between clusters are clear, as few points are
equidistant from multiple cluster centers. In community discovery,
your data points are the nodes. Figure 39.7 shows an example.
Besides old data clustering techniques, there is a lot of excitement
for the application of neural network approaches to community
discovery23. However, usually, adjacency matrices are too sparse
and constrained to provide a proper input to neural networks. Thus,
most of the deep learning attacks to community detection use more
sophisticated representations of the relations between nodes in the
graph, in the form of graph embeddings, which we’ll explore more in
depth later on (in Chapter 42).
To wrap up this chapter, let’s recall again our definition of commu-
nities in complex networks:

<!-- p.570 -->
570
the atlas for the aspiring network scientist
4
5
2
1
7
3
6
8
9
1 0
7
9
8
1 1
1 2
5
4
2
3
6
1
(a)
(b)
(c)
Figure 39.7: (a) A bipartite net-
work. (b) Its adjacency matrix.
(c) A 2D spatial representation
of the circular nodes, using
their adjacencies to determine
the position. Node color is its
cluster, as identified by spatial
clustering (dashed line).
Communities are groups of nodes densely connected to each other and
sparsely connected to nodes outside the community.
The bipartite community discovery introduces another issue with
the standard definition of community based on density. On the one
hand, nodes of the same type cannot connect in a bipartite graph –
so they have density of zero –, but they can and will be part of the
same community. Figure 39.8 has many missing links, but it is still
a valid bipartite community. On the other hand, we are looking at a
community definition that is more based on neighborhood similarity
than on internal density. So again this criterion of internal density is
a bit flaky.
Figure 39.8: A possible bipartite
community.
39.5
Summary
1. In bipartite networks, nodes of the same type cannot connect to
each other. However, they could still be in the same community,
because they have lots of common neighbors. Thus we need to
adapt modularity and other community quality measures to take
this into account.
2. One way to perform bipartite community discovery is by project-
ing the bipartite network into unipartite form and then perform
community discovery there. However, the resulting network will
be too dense and we will lose information in the projection.
3. We can adapt clique percolation by percolating bi-cliques. We
can perform random walks by making them perform two steps
