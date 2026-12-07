# XI Graph Mining > Random Walk Embeddings > Variants on Simple Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 625-628. Cite as [Atlas/330_variants_on_simple_graphs.md p.N].

<!-- p.625 -->
random walk embeddings
625
6 Aditya Grover and Jure Leskovec.
node2vec: Scalable feature learning for
networks. In Proceedings of the 22nd
ACM SIGKDD international conference
on Knowledge discovery and data mining,
pages 855–864. ACM, 2016
43.2
Variants on Simple Graphs
If we wanted to improve over DeepWalk, what would we do? For
now, let’s keep things simple and assume we only deal with simple
graphs – graphs with a single edge type. We deal with heterogeneous
/ multilayer network later. We have a few options, the most common
being to deploy high order random walks. This is popular because,
depending on how the high order is implemented, you can get node
embeddings with radically different meanings and properties.
Node2Vec
Node2vec6 notices that DeepWalk uses uniform random walks,
picking the next step of the walk completely at random. However,
there is something to gain by performing higher order random walks
(Chapter 34). Figure 43.3 shows you an example.
3
4
1
2
1/p
1
1/q
Figure 43.3: The biased random
walk implemented in Node2Vec.
The gray arrow is the step we
just took. The colored arrows
show the reweighting of the
various possibilities, with the
p and q parameters. Blue for
backtrack, green for common
neighbor, purple for not shared
neighbors.
In a high order random walk what matters is not only the node
you’re currently in, but also the node you come from. Node2Vec uses
two parameters to exploit this information, p and q. In practice, it
tries to modulate between a BFS-like strategy and a DFS-like one
(Section 13.1). In Figure 43.3 you just followed the gray arrow to go
from node 2 to node 1. How do you pick the next step?
Parameter p tells us how much we hate to backtrack. The step
bringing you back to node 2 is weighted 1/p. So if p is high, 1/p
is low, and so it is unlikely we backtrack. But if p is below 1, it is
more likely to backtrack, which is what a BFS exploration would do.
Parameter q, instead, tells us how much we hate to explore parts of
the network we haven’t seen yet. Among all of node 1’s neighbors,
those that are not also neighbor with node 2 will get a 1/q weight
to be explored. With low q we’re trying to get as far from node 2 as
possible – which is how DFS would behave. With high q we’re more
likely to explore a common neighbor between nodes 1 and 2.
DeepWalk is equal to Node2Vec when we set p = q = 1, so
each neighbor of node 1 is treated equally. But setting p and q with
various combinations leads to different random walks and, as a con-
sequence, different embeddings Z which privilege some information
about the network over some other.

<!-- p.626 -->
626
the atlas for the aspiring network scientist
7 Haochen Chen, Bryan Perozzi, Yifan
Hu, and Steven Skiena. Harp: Hierarchi-
cal representation learning for networks.
In Thirty-Second AAAI Conference on
Artificial Intelligence, 2018
8 Shaosheng Cao, Wei Lu, and Qiongkai
Xu. Grarep: Learning graph representa-
tions with global structural information.
In Proceedings of the 24th ACM interna-
tional on conference on information and
knowledge management, pages 891–900,
2015
9 Zhilin Yang, William W Cohen, and
Ruslan Salakhutdinov. Revisiting semi-
supervised learning with graph embed-
dings. arXiv preprint arXiv:1603.08861,
2016b
10 Shirui Pan, Jia Wu, Xingquan Zhu,
Chengqi Zhang, and Yang Wang. Tri-
party deep network representation.
Network, 11(9):12, 2016
HARP
HARP7 is a meta-strategy that one can apply to improve any other
random walk embedding method, including DeepWalk and Node2Vec.
The idea is to employ a smarter way to initialize the weights of the
function summarizing your nodes – before you start performing
your random walks. The way HARP does it is basically as a sort
of “reverse pooling”. If you remember Section 42.4, node clustering
pooling takes node embeddings and combines them hierarchically to
obtain a graph embedding. Here, instead, we coarsen the graph hier-
archically before we calculate the embeddings. We then calculate the
embeddings on the coarsened graph. Then we refine the embeddings
for each node on the original graph.
The coarsening is done with two approaches: edge and star col-
lapsing, which I show in Figure 43.4. The idea is to preserve both
first order relationship (edges) and second order relationships (paths
of length two).
2,3
4,6
1,5
1,5
2
4,6
3
6
3
4
1
5
2
Star Collapse
Edge Collapse
Figure 43.4: The star and edge
collapse processes in HARP.
Nodes in the blue outlines
merge during the star collapse
phase, nodes in the green out-
lines merge in the edge collapse
phase.
First one does star collapsing, where pairs of structurally equiva-
lent nodes of degree one are merged. This means that, if you have k
of them, you perform log2 k merges. Then, you can do edge collaps-
ing. First, you create set E′ ⊂E such that no two edges in E′ share
a node. Then you collapse each edge in E′ into a single node. You
have to do star collapsing first because, if you did not, you’d have
to perform k merges here instead of log2 k. So this ordering of oper-
ations is mostly a convenience to reduce computational complexity.
On the other hand, the order in which one explores the graph matters
for the final result, as the same graph can generate different E′ sets
depending on how you explore it. However, this turns out not to be
too consequential, as the resulting embeddings normally aren’t that
sensitive to this choice.
An alternative approach tries to include in the random walk
the global structure of the graph by raising the stochastic matrix
to several powers and using these k step transition matrix to build
the embedding8. You can also integrate node attributes in your
representation9,10.

<!-- p.627 -->
random walk embeddings
627
11 Jian Tang, Meng Qu, Mingzhe Wang,
Ming Zhang, Jun Yan, and Qiaozhu
Mei. Line: Large-scale information
network embedding. In Proceedings of
the 24th international conference on world
wide web, pages 1067–1077. International
World Wide Web Conferences Steering
Committee, 2015a
12 Leonardo FR Ribeiro, Pedro HP
Saverese, and Daniel R Figueiredo.
struc2vec: Learning node represen-
tations from structural identity. In
SIGKDD, pages 385–394, 2017
LINE
LINE11 is another approach worth mentioning. Just like in HARP
and Node2Vec, LINE realizes that one needs to take into account
both first and second order relationships between nodes, a feature
that is absent from DeepWalk. I depict the general idea of LINE in
Figure 43.5.
6
3
4
1
5
2
DeepWalk
DeepWalk
Figure 43.5: The general shape
of LINE’s framework. From
left to right the graph has two
matrix representations for first
and second order, on which we
perform the random walks.
LINE represents a graph with two matrices: one with the first
order and one with the second order proximities. LINE has its own
definition of what these matrices should be, but simplifying a bit one
could think that the first order proximities can be represented with
the stochastic adjacency matrix A, since it gives you the transition
probability via a random walk. Then, the second order proximities
could be the squared stochastic adjacency matrix, A2, which gives
the probability of moving between the nodes with a random walk of
length two.
Once you have these two matrices, you can use the same loss func-
tion of DeepWalk, twice. In the first pass, you create embeddings
minimizing the loss over the first order proximities, and in the sec-
ond pass you minimize the loss over the second order proximities.
Then, you combine the embeddings.
Struct2Vec
Struct2Vec12 follows the guiding principle of structural similarity.
The idea is to guide the random walker to explore nodes that are
structurally similar. The key here is that there could be structurally
similar nodes that are very far apart in the network – and therefore
unlikely to appear in a naive random walker. How do we fix the
problem?
The idea here is to build a multilayer graph G′ out of your original
G. Figure 43.6 shows how it looks like. This multilayer graph has k
layers, where k is the diameter of G. Each layer contains the same
nodes as G. In each layer, all pairs of nodes in G are connected

<!-- p.628 -->
628
the atlas for the aspiring network scientist
13 Shiyu Chang, Wei Han, Jiliang Tang,
Guo-Jun Qi, Charu C Aggarwal, and
Thomas S Huang. Heterogeneous net-
work embedding via deep architectures.
In SIGKDD, pages 119–128, 2015
– although some edges are allowed to have a weight of zero and
so appear non-existent, I explain later why that is the case. The
embeddings are built using DeepWalk on G′ rather than G.
1
2
3
4
5
6
(a)
5
4
3
2
1
6
6
5
4
3
2
1
6
5
4
3
2
1
Layer 1
Layer 2
Layer 3
(b)
Figure 43.6: (a) The original
graph. (b) The multilayer net-
work Struct2Vec builds. I only
show one set of interlayer cou-
plings, in green, for node 1. The
line thickness is proportional
to the edge’s (and coupling’s)
weight.
You might think: what’s the point of doing random walks on a giant
clique? Well, it all comes down to the weights of those edges, which
guide the random walker to explore structurally similar nodes. A u, v
edge in layer i has a weight proportional to the structural similarity
of u and v at distance i. In practice, you take the set of all nodes
at i distance to u and you compare it with the set of all nodes at i
distance to v. Struct2vec compares them using the degrees of these
nodes, enforcing a structural similarity function that says that two
nodes are i-structurally similar if the nodes at distance i from them
have similar degree sequences. Note that, in Figure 43.6, some nodes
appear disconnected: they are actually connected with an edge
weight of zero, because of their low structural similarity.
G′ is more useful than G because, when the random walk transi-
tions to any layer that is not the first, it can explore nodes that are far
apart more easily. Once the random walker reaches the last layer k, in
one step it can transition between the two farthest apart nodes in G –
because that layer represents the diameter.
The random walker can transition to a different layer via inter
layer couplings – in Figure 43.6 I show only two of them, in green.
These couplings connect node u to itself in the neighboring layers –
so u in layer i connects to itself in layers i + 1 and i −1. The strength
of the coupling is proportional to u’s average similarity to all other
nodes in layer i. If u is similar to all layer i nodes, then it’s more
informative to go up one layer to i + 1.
43.3
Heterogeneous Graph Embeddings
Graph embedding techniques, regardless of their chosen approach,
need to be adapted to be able to handle heterogeneous13 and mul-
tilayer networks, networks where nodes and/or edges can be of
