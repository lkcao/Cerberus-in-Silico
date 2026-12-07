# XI Graph Mining > Shallow Graph Learning > Pooling

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 615-619. Cite as [Atlas/325_pooling.md p.N].

<!-- p.615 -->
shallow graph learning
615
10 Xiaotong Zhang, Han Liu, Xiao-Ming
Wu, Xianchao Zhang, and Xinyue
Liu. Spectral embedding network for
attributed graph clustering. Neural
Networks, 142:388–396, 2021
11 Sam T Roweis and Lawrence K Saul.
Nonlinear dimensionality reduction by
locally linear embedding. Science, 290
(5500):2323–2326, 2000
12 Mikhail Belkin and Partha Niyogi.
Laplacian eigenmaps and spectral tech-
niques for embedding and clustering. In
Advances in neural information processing
systems, pages 585–591, 2002
proaches, most notably ways to include node attributes in the con-
struction of the embedding10. But, once you got a few basic examples
laid down, you’re equipped to think about spectral embeddings
techniques in general.
Locally Linear Embedding
In Locally Linear Embedding11, assume that you have your Z embed-
dings. Then, the loss function you want to minimize is:
∑
u
Zu −∑
v
ZvAuv

2
.
Here, the straight bars mean that we are taking the length of
the vector Zu −∑
v ZvAuv and then we square it. In practice, your
loss is the difference between Zu and Zv, weighted by how strongly
they are connected in the graph (Auv). If u and v are connected by
a high Auv link strength, we better have a low Zu −Zv difference
to cancel it out! It turns out that finding Z, the matrix containing
the embeddings Z for all our nodes can be solved as an eigenvector
problem. Specifically, you can take the smallest eigenvectors of the
matrix (I −A)T(I −A) – but discarding the actual smallest one –,
with I being the identity matrix.
Laplacian Eigenmaps
Laplacian Eigenmaps12 change the loss function, which means the
objective is still the eigenvector decomposition of a matrix, but the
matrix itself is built differently. In this case, the loss function is:
1
2 ∑
u
|Zu −Zv|2 Auv,
which gives more weight to the Zu −Zv difference than before –
because it squares it before multiplying it with the Auv link strength.
Also in this case you can solve the problem by taking the smallest
eigenvector of the normalized Laplacian D−1/2LD−1/2, with D being
the degree diagonal matrix of the graph G.
42.4
Pooling
You might have noticed that so far I have exclusively talked about
generating node embeddings. However, in many cases, you don’t
want to have node embeddings. Maybe you want to have edge em-
beddings to do link prediction – trying to figure out if there is a key
function distinguishing the embedding of edges that exists from

<!-- p.616 -->
616
the atlas for the aspiring network scientist
13 Daniele Grattarola, Daniele Zambon,
Filippo Maria Bianchi, and Cesare
Alippi. Understanding pooling in graph
neural networks. IEEE transactions on
neural networks and learning systems, 2022
14 Chuang Liu, Yibing Zhan, Jia
Wu, Chang Li, Bo Du, Wenbin Hu,
Tongliang Liu, and Dacheng Tao. Graph
pooling for graph neural networks:
Progress, challenges, and opportunities.
arXiv preprint arXiv:2204.07321, 2022
15 Takeshi D Itoh, Takatomi Kubo, and
Kazushi Ikeda. Multi-level attention
pooling for graph neural networks:
Unifying graph representations with
multiple localities. Neural Networks, 145:
356–373, 2022
16 Muhan Zhang, Zhicheng Cui, Marion
Neumann, and Yixin Chen. An end-
to-end deep learning architecture for
graph classification. In Proceedings of the
AAAI conference on artificial intelligence,
volume 32, 2018b
edges that don’t, which will tell you which non-existing links are
likely to exist. Or you might want to have an embedding for the en-
tire network. A classical case is trying to classify molecules to predict
some of their characteristics. A molecule is a network of atoms, so
you want to embed the entire structure.
To do this, you need to perform what we call “pooling”. The
role of a pooling function is to take a bunch of embeddings and
return one that is a good representation of all of them. Pooling for
edges is relatively straightforward, since we only have two node
embeddings to deal with and not much complexity. For edge (u, v),
you have embeddings Zu and Zv. To get to a Zuv embedding you can
average them (Zuv = (Zu + Zv)/2) or multiply them element-wise
(Zuv = Zu × Zv), or take the L1 or L2 norm, you get the idea. To give
you an example, I take the node embeddings from Figure 42.1(b) and
I create a bunch of edge embeddings out of them in Figure 42.11.
Edge
AVG Pool
Prod Pool
L1 Norm
L2 Norm
(1, 4)
{0.94, 0.84}
{0.88, 0.69}
{1.88, 1.69}
{1.33, 1.21}
...
...
...
...
...
(4, 5)
{0.74, 0.83}
{0.48, 0.66}
{1.48, 1.66}
{1.11, 1.20}
(5, 6)
{0.24, 0.33}
{0.00, 0.00}
{0.48, 0.66}
{0.48, 0.66}
(6, 7)
{0.21, 0.05}
{0.00, 0.00}
{0.42, 0.10}
{0.42, 0.10}
...
...
...
...
...
Figure 42.11: A few different
ways of pooling the node em-
beddings from Figure 42.1(b)
into edge embeddings.
Pooling information for graphs is... a bit more complicated. The
structure of a single edge is trivial. The structure of a graph is not.
It could have an arbitrary number of nodes and edges, distributed
in an arbitrary way. A good pooling function needs to take this
into account to build the final embedding. We’re going to see a few
methods briefly, and you can read some surveys out there13,14 to gain
a deeper understanding.
Flat Pooling
The algorithms that do flat pooling for graphs all think: nah, Michele
is wrong, pooling graphs ain’t that different from pooling edges. In this
strategy, “flat” means that all vectors are aggregated in a manner that
doesn’t really take the network into account. So you could apply any
of the functions that I mentioned before to all the node embeddings
of a graph.
Slightly more sophisticated methods try to weight some of these
embeddings differently depending on some characteristic that can be
discovered with a neural network, using the attention mechanism15 –
which I haven’t explained to you, yet. Another approach16 sorts the
node embeddings in increasing order and then performs a convolu-

<!-- p.617 -->
shallow graph learning
617
17 David K Duvenaud, Dougal Maclau-
rin, Jorge Iparraguirre, Rafael Bom-
barell, Timothy Hirzel, Alán Aspuru-
Guzik, and Ryan P Adams. Convolu-
tional networks on graphs for learning
molecular fingerprints. In NIPS, pages
2224–2232, 2015
18 Yujia Li, Daniel Tarlow, Marc
Brockschmidt, and Richard Zemel.
Gated graph sequence neural networks.
arXiv preprint arXiv:1511.05493, 2015
19 Michaël Defferrard, Xavier Bresson,
and Pierre Vandergheynst. Convolu-
tional neural networks on graphs with
fast localized spectral filtering. In NIPS,
pages 3844–3852, 2016
20 Martin Simonovsky and Nikos
Komodakis. Dynamic edge-conditioned
filters in convolutional neural networks
on graphs. In Proceedings of the IEEE
conference on computer vision and pattern
recognition, pages 3693–3702, 2017
21 Filippo Maria Bianchi, Daniele
Grattarola, and Cesare Alippi. Spectral
clustering with graph neural networks
for graph pooling. In International
conference on machine learning, pages
874–883. PMLR, 2020
22 Hao Yuan and Shuiwang Ji. Structpool:
Structured graph pooling via condi-
tional random fields. In Proceedings of the
8th International Conference on Learning
Representations, 2020
tion until you get to the desired number of dimensions – solving the
issue that networks with a different number of nodes would generate
a graph embedding with different dimensions.
Other clever methods involve hashing the node embedding so that
it becomes an index and then update the corresponding index in the
graph embedding17. Figure 42.12 shows how this happens in practice.
Nodes 1 and 3 happen to get the same hash and so update the same
part of the graph embedding. This is fine and expected – if you have
a graph embedding with 256 entries, but a graph with two million
nodes, you’re expecting a ton of hash collisions.
Node
Embedding
Graph
Embedding
1
[1, 2, 3, ...]
6
hash
2
5
[3, 6, 8, ...]
hash
3
6
[0, 4, 2, ...]
hash
1
2
3
4
5
6
Figure 42.12: The pooling ap-
proach determining the index
of the graph embedding to be
updated by hashing the node
embedding.
The downside of this approach is that, if you have a small graph,
the resulting graph embedding will be sparse. You can see it in
the figure, where more than half of the resulting embedding is not
updated.
There are more approaches in this class, but you get the idea: here
the structure of the network doesn’t matter that much. Let’s see a
couple of examples where instead it matters a lot.
Node Clustering Pooling
You can see the flat pooling approach I presented in the previous
section using a different perspective. Averaging all node embeddings
is equivalent to say that there exists a “virtual node” connected to
all nodes in the network, whose embedding is the average of all its
neighbors18 – i.e. all the nodes of the network. That will give you
the same result as averaging all node embeddings. You can see this
perspective in Figure 42.13(a).
Once you adopt this perspective, you see immediately how to
make a smarter choice. What if we decide to have not one but a
fixed number of virtual nodes? In that way, we can have a fixed size
graph embedding. If we choose those nodes wisely, we get a good
embedding that is representative of the structure of the network. This
is what we’re doing in this section, and Figure 42.13(b) shows you
how to visually think in these terms.
Specifically, we choose virtual nodes via node clustering19,20,21,22,

<!-- p.618 -->
618
the atlas for the aspiring network scientist
(a)
(b)
Figure 42.13: (a) Flat pooling
via a virtual node (in red) con-
nected with all nodes in the
network by virtual edges (thin
dashed lines). (b) Node clus-
tering pooling with a fixed
number of virtual nodes (in red,
blue, and green) connected to
dense subgraphs.
23 Zhitao Ying, Jiaxuan You, Christopher
Morris, Xiang Ren, Will Hamilton,
and Jure Leskovec. Hierarchical
graph representation learning with
differentiable pooling. Advances in neural
information processing systems, 31, 2018b
24 Chenhui Deng, Zhiqiang Zhao,
Yongyu Wang, Zhiru Zhang, and Zhuo
Feng. Graphzoom: A multi-level spectral
approach for accurate and scalable
graph embedding. arXiv preprint
arXiv:1910.02370, 2019
connecting each virtual node with a dense subgraph of the network –
as we expect those node embeddings to be coherent with each other.
The criterion to choose to which nodes a virtual node connects seems
awfully familiar: it’s quite literally community discovery (Part X). In
fact, many special things you can do to find smarter communities
might help you in finding better virtual nodes.
For instance, virtual nodes can share neighbors. You can see that
the red and blue virtual nodes in Figure 42.13(b) share one, because
it is a node well connected to two clusters. If you want to allow
that, you can pick an overlapping community discovery algorithm
(Chapter 38). And you don’t have to give up the idea of having a
single embedding for the entire graph. If you adopt a hierarchical
community discovery mindset (Chapter 37), you can make virtual
nodes aggregating information from virtual nodes – see Figure 42.14.
This is essentially what DiffPool23 does, with the difference that
DiffPool doesn’t use an off-the-shelf hierarchical community dis-
coverer, but learns the hierarchical structure together with the node
embeddings. This is advantageous, because the properties you want
to capture with the embeddings might not be all that correlated
with the structure. For instance, if you want spectral embeddings,
you should coarsen your graph with a technique that preserves it
spectrum24.
Figure 42.14: A hierarchical
node clustering pooling.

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
