# X Communities > Overlapping Coverage > Explicit Structural Approaches

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 548-551. Cite as [Atlas/290_explicit_structural_approaches.md p.N].

<!-- p.548 -->
548
the atlas for the aspiring network scientist
(a)
(b)
(c)
Figure 38.5: A simple run of the
overlapping label propagation.
The node’s color is a pie chart
representing the belonging
coefficient of the node to a
label.
16 Imre Derényi, Gergely Palla, and
Tamás Vicsek. Clique percolation in
random networks. Physical review letters,
94(16):160202, 2005
38.3
Explicit Structural Approaches
In the class of structural approaches we find methods that have a
definition of what an overlapping community should look like, and
try to find such a structure in the network. The idea is different
from modularity maximization, because it is not primarily driven
by the optimization of a function. I add the word “explicit” because
these approaches exclusively look at the structure as it is, and try
to find the communities there. In the next section we’ll see “latent”
structural approaches which assume that the observed structure is
the result of a hidden one driving the connections.
The explicit structural approach is historically the oldest solution
to overlapping community discovery. I can think of fundamentally
two subclasses: the famous clique percolation approach, and node
splitting.
Clique Percolation
Clique percolation starts from the observation that communities
should be dense. What is the densest possible subgraph? The clique.
In a clique, all nodes are connected to all other nodes. So the problem
of community discovery more or less reduces to the problem of
finding all cliques in the network. However, this is a bit too strict:
there are subgraphs in the network that, while being very dense and
close to being a clique, are not fully connected. It would be a pity to
split them into many small substructures.
Thus researchers developed the more sophisticated k-clique perco-
lation algorithm16. Clique percolation says that communities must be
cliques of at least k nodes, with k being a parameter you can freely
set. In the first step, the algorithm finds all cliques of size k, whether
they are maximal or not. Then, it attempts to merge two communities
in the same community if the two communities share at least a k −1

<!-- p.549 -->
overlapping coverage
549
17 Tim S Evans. Clique graphs and
overlapping communities. Journal
of Statistical Mechanics: Theory and
Experiment, 2010(12):P12037, 2010
18 Marta C González, Hans J Herrmann,
J Kertész, and Tamás Vicsek. Commu-
nity structure and ethnic preferences in
school friendship networks. Physica A,
379(1):307–316, 2007
19 Shihua Zhang, Xuemei Ning, and
Xiang-Sun Zhang. Identification of
functional modules in a ppi network
by clique percolation clustering. Com-
putational biology and chemistry, 30(6):
445–451, 2006
clique.
For instance, consider the example in Figure 38.6, setting the
parameter k = 5. The blue and green 5-cliques only share two nodes,
so it cannot be a 4-clique. But the green and purple do share a 4-
clique, so they are merged (top row). And there is another purple
5-clique that can now be merged with the green community (bottom
row).
(a)
(b)
(c)
(d)
Figure 38.6: An example of
clique percolation. 5-Cliques
are highlighted by outlines.
Green cliques percolate with
purple cliques because they
share k −1 = 4 nodes.
This is generally implemented via the creation of a clique graph17.
The nodes of a clique graph are the cliques in the original graph.
We connect two cliques if they share nodes. For instance, if we only
connect cliques sharing k −1 nodes, then we can efficiently find
all communities by finding all connected components in the clique
graph.
This algorithm works well in practice. It has been used to study
overlapping friendship patterns in school systems18 – due to class-
room being quasi-cliques: pupils have rare but significant friendships
across classes –, and in metabolic networks19. However, it has a
couple of downsides.
First, finding all cliques in a network is computationally expensive.
One could fix this problem by setting k to be relatively high. If we
set k = 5 we know that nodes with degree three or less cannot be
in any community, because they need at least four edges to be part
of a 5-clique. Since most networks have broad degree distributions
(Section 9.3), this means that we can safely ignore the vast majority of
the network, thus reducing the number of operations we need to find
communities. This is a suboptimal solution because it implies that
one will not classify most nodes into communities. For this reason,

<!-- p.550 -->
550
the atlas for the aspiring network scientist
20 Jussi M Kumpula, Mikko Kivelä,
Kimmo Kaski, and Jari Saramäki.
Sequential algorithm for fast clique
percolation. Physical Review E, 78(2):
026109, 2008
21 Fergal Reid, Aaron McDaid, and Neil
Hurley. Percolation computation in
complex networks. In 2012 IEEE/ACM
International Conference on Advances in
Social Networks Analysis and Mining,
pages 274–281. IEEE, 2012
22 Steve Gregory. An algorithm to find
overlapping community structure in
networks. In European Conference on
Principles of Data Mining and Knowledge
Discovery, pages 91–102. Springer, 2007
23 Steve Gregory. Finding overlapping
communities using disjoint community
detection algorithms. In Complex
networks, pages 47–61. Springer, 2009
there are developments of this algorithm20,21 that are a bit more
computationally efficient.
Second, it has limited coverage for sparse networks. That means
that it might end up being unable to classify nodes in networks
because they are not part of any clique. If you set your k relatively
low, e.g. k = 4, all nodes with degree equal to one cannot be part
of any community. This is because a node with degree equal to one
cannot be part of a 3-clique. Thus it will never be merged into any
4-clique, which are the basis of our communities.
Node Splitting
Another approach is to simply recognize that a node is part of multi-
ple communities if it has different identities. This is extremely similar
to the approach of overlapping Infomap. In that case we represented
the two identities of the node by giving it two different codes: one
per community to which it belongs. Here we literally split it in two.
We modify the structure of the network in such a way that, when we
are done, by performing a normal non-overlapping community dis-
covery we recover the overlapping clusters. In the resulting structure
we have multiple nodes all referring to the same original one.
If we want to split nodes, we need to answer two questions: which
nodes do we split and how. First we identify the nodes most likely
to be in between communities. If you remember the definition of
betweenness, you’ll recollect that nodes between communities are the
gatekeepers of all shortest paths from one community to the other. So
they are the best candidates to split. There are many ways to perform
the split, but I’ll focus on the one that involves calculating a special
betweenness: pair betweenness22,23. Pair betweenness is a measure
for a pair of edges: the number of shortest paths that use both of
them.
2
4
3
5
1
(a)
2
2
0
0
2
2
3
5
4
2
(b)
Figure 38.7: Attempting to find
the best node to split in (a). Se-
lecting node 1 as the candidate,
we build a pair betweenness
graph (b). I label each edge in
(b) with its pair betweenness.
For instance, consider the graph in Figure 38.7(a). The most central
node is node 1. To try and split it, we build its split graph. Meaning
that we remove node 1 and we connect all nodes that were connected
by 1. Each edge has a weight: the number of shortest paths in the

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
