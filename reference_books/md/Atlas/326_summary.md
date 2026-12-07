# XI Graph Mining > Shallow Graph Learning > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 619-620. Cite as [Atlas/326_summary.md p.N].

<!-- p.619 -->
shallow graph learning
619
25 Hongyang Gao and Shuiwang Ji.
Graph u-nets. In international conference
on machine learning, pages 2083–2092.
PMLR, 2019
26 Hongyang Gao, Yi Liu, and Shuiwang
Ji. Topology-aware graph pooling
networks. IEEE Transactions on Pattern
Analysis and Machine Intelligence, 43(12):
4512–4518, 2021
27 Juanhui Li, Yao Ma, Yiqi Wang, Charu
Aggarwal, Chang-Dong Wang, and
Jiliang Tang. Graph pooling with
representativeness. In 2020 IEEE
International Conference on Data Mining
(ICDM), pages 302–311. IEEE, 2020
Node Drop Pooling
Another way to eventually end up with a fixed-size embedding is to
apply a three step strategy:
1. Score nodes by how relevant they are for the structure;
2. Select the least relevant nodes;
3. Coarsen the graph by dropping the nodes you just selected.
You stop when you have the desired number of nodes. Step #2
is usually trivial, you just select the k nodes with the lowest scores.
Most of the work is done in step #1: we need to find good scoring
rules. In Figure 42.15 I show an example of a simple scoring rule, by
dropping nodes with the lowest betweenness centrality.
Figure 42.15: A step of node
drop pooling. The size of each
node is proportional to its be-
tweenness centrality. Nodes in
red have betweenness centrality
of zero, so we will drop them.
A general difference in how to calculate the scores is whether
you’re looking at the graph holistically in a single pass25, or whether
you do multiple passes. In the latter case, a typical approach is to do
two passes, to score the relevance of nodes for their local structure
(e.g. a community) and then globally for the whole network26. For
instance, a bridge nodes might be completely irrelevant locally
because it’s sparsely connected to the community, but crucial globally
because it is the sole node keeping the community connected with
the rest of the network.
While most attention is devoted to step #1, occasionally step #3
can be important. For instance, there are approaches that do not
only drop the selected nodes. They will also drop some of the non-
selected nodes, under the assumption that the selected nodes are
“weird” by definition, and we want to build the graph embedding
with a sample that is “representative”, whatever representative
means for our current analysis27.
42.5
Summary
1. A node embedding is a vector of numbers representing a node.
It should be small (with length d << |V|), dense, not dependent

<!-- p.620 -->
620
the atlas for the aspiring network scientist
on the order in which you explore the nodes, and representative
of the node attributes and position in the network – similar nodes
should have spatially close embeddings.
2. Depending on how you build them, embeddings can have multi-
ple meanings and facilitate different analyses. For instance, you
can use embeddings to determine node communities, or identify
structurally equivalent nodes.
3. We want good node embeddings because they allow us to use any
machine learning techniques to learn patterns in a complex net-
work, which cannot be fed directly into those types of algorithms.
4. One way to build embeddings is to formulate a loss function that
can be minimized by finding the eigenvectors of a corresponding
transformation of the adjacency (or Laplacian) matrix of the graph.
This is spectral embeddings.
5. To get edge embeddings you can perform simple combinations
of the embeddings of the nodes they connect. To get graph em-
beddings you need to pool information from all the nodes in the
network.
6. Pooling options for graph are: flat, where you don’t look too hard
at the structure of the graph; node clustering, where you collapse
nodes into virtual nodes in a smart way; and node drop, where
you recursively remove nodes that aren’t salient for the network.
42.6
Exercises
1. Build a 2D node embedding for the network at http://www.
networkatlas.eu/exercises/42/1/data.txt. You should build
it by taking the first two singular values of the D−1/2AD−1/2
matrix.
2. Compare the embeddings you obtained from the previous exercise
with the ones you get by taking the second and third eigenvectors
of (I −A)T(I −A). Which one has the lowest loss according to
∑
u

Zu −∑
v ZvAuv
2
?
3. Compare the embeddings you obtained from the previous two
exercises with the ones you get by taking the first two eigenvectors
of D−1/2LD−1/2. Which one has the lowest loss according to
1
2 ∑
u (Zu −Zv)2 Auv?
