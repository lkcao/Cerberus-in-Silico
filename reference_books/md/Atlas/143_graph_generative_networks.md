# V Synthetic Graph Models > Generating Realistic Data > Graph Generative Networks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 270-272. Cite as [Atlas/143_graph_generative_networks.md p.N].

<!-- p.270 -->
270
the atlas for the aspiring network scientist
(a) r = 0.08
(b) r = 0.14
(c) r = 0.2
Figure 18.14: Random geomet-
ric graphs with 200 nodes. X
and Y positioning of nodes are
the same for all figures, but the
r parameter increases from left
to right, generating a higher
number of longer edges.
25 Daniel Funke, Sebastian Lamm,
Ulrich Meyer, Manuel Penschuck,
Peter Sanders, Christian Schulz, Dar-
ren Strash, and Moritz von Looz.
Communication-free massively dis-
tributed graph generation. Journal of
Parallel and Distributed Computing, 131:
200–217, 2019
26 Bernard M Waxman. Routing of
multipoint connections. IEEE journal
on selected areas in communications, 6(9):
1617–1622, 1988
the measure you used to calculate point-point distances. Figure
18.14 shows a few results. In the figure, I used a 2D plane and the
Euclidean distance measure. The networks have the same number
of nodes – in fact their coordinates are the same –, and I simply play
with the r parameter.
There is a simple naive algorithm to generate random geometric
graphs. First, you extract |V| uniform random tuples – depending on
your chosen dimensionality, for a 2D plane they’d be pairs. Then you
calculate the pairwise distance between all of them and connect the
nodes if the distance is lower than r. There are smarter algorithms25,
especially designed to avoid computing all pairwise distances – and
exploiting parallel processing.
Assuming that you use the Euclidean distance, you can derive the
probability of having a given number of isolated vertices or a value
of clustering coefficient by looking at the parameters you used to
generate the network. In general, giant connected components appear
easily in these types of graphs, provided that |V|e−πr2|V| < 1. This
magic value derives from the fact that the expected degree of a node
is πr2|V|, given that it will connect to all nodes in a circle around it
– which has an area of πr2. For instance, in Figure 18.14(a), r = 0.08
and thus |V|e−πr2|V| ∼3.6, which allows for a few isolated nodes;
while in Figure 18.14(c) this value is ∼2 × 10−9, which makes the
presence of a single connected component almost certain.
You can also have probabilistic random geometric graphs26. The
difference is that you do not always connect nodes at distance lower
than r with probability 1, but rather with some probability p < 1.
18.4
Graph Generative Networks
One thing that all models discussed so far have in common is that
they are engineered to have specific properties. These are the prop-
erties we think are salient in real world networks: broad degree
distributions, community structures, etc. But what if we are wrong?
Maybe some of these properties are not the most relevant things
about a network we want to model. Moreover: what if there are other

<!-- p.271 -->
generating realistic data
271
27 Yujia Li, Oriol Vinyals, Chris Dyer,
Razvan Pascanu, and Peter Battaglia.
Learning deep generative models of
graphs. arXiv preprint arXiv:1803.03324,
2018
28 Nicola De Cao and Thomas Kipf.
Molgan: An implicit generative model
for small molecular graphs. arXiv
preprint arXiv:1805.11973, 2018
29 Aleksandar Bojchevski, Oleksandr
Shchur, Daniel Zügner, and Stephan
Günnemann. Netgan: Generating graphs
via random walks. In International
Conference on Machine Learning, pages
609–618, 2018
30 Jiaxuan You, Rex Ying, Xiang Ren,
William Hamilton, and Jure Leskovec.
Graphrnn: Generating realistic graphs
with deep auto-regressive models. In
International Conference on Machine
Learning, pages 5694–5703, 2018
properties that we aren’t seeing? Edges are dependent on each other,
but these dependencies can be complex and it’s difficult to put them
in simple measures we can then optimize. Here I will describe a cou-
ple of approaches in isolation. However, to make more sense of the
neural network lingo, you should look up Section 45.3.
The field of graph generative networks27,28,29 aims at tackling
this problem. Here we want to generate networks that look like
specific real world networks, without us knowing what “looking like”
actually means. In other words, we want the generative process to
“learn” how a real world network looks like, so that it can generate
synthetic versions at will.
The most trivial way you can do this is by feeding the adjacency
matrix of your graph – or a suitably modified version of it – to an
algorithm that can learn the dependencies between edges. You can
think of this approach as an SBM process without inferring the
communities beforehand. SBM wants to preserve the community
structure and, on this basis, learns edge probabilities that only de-
pend on the community affiliation. Here, we want to preserve the
general network properties, thus each edge probability is dependent
on the entirety of the adjacency matrix.
However, this approach has two problems. First, it will only gener-
ate a graph with the same number of nodes as the input, while you
might want to vary the size of your synthetic networks. Second, it
can only learn from a single graph at a time. Sometimes, you might
want to model a class of graphs.
These limitations are solved in a variety of ways. Just to give an
example, GraphRNN30 allows for two moves: a graph-level update
and an edge-level update. In the first step, GraphRNN adds a new
node into the network. Every time a new nodes is added, the edge-
level update is triggered, determining to which nodes the new node
connects. This is achieved by representing the graph as a sequence.
For each node, in order, we list to which of the previous nodes it con-
nects. For instance, the sequence [1, 1, 0, 0, 1, 1, 0, 0, 1, 1] corresponds to
the graph in Figure 18.15.
To see why, it is useful to break down the sequence in sections,
each one referring to a node, as the figure does. The first node has
5
4
2
3
1
[1, 1, 0, 0, 1, 1, 0, 0, 1, 1]
1,
1, 0,
0, 1, 1,
0, 0, 1, 1
Figure 18.15: A graph and its
sequence representation in
GraphRNN. Each element in
the sequence belongs to a node
(character color) and records
whether that node connects to a
specific node preceding it in the
sequence (underline color).

<!-- p.272 -->
272
the atlas for the aspiring network scientist
no element in the sequence, because it has no preceding nodes.
The second node contributes only one element to the sequence: 0
if it doesn’t connect to the first node, 1 otherwise. The third node
contributes two values, one for its edge with the first node and one
for the second node, and so on.
1
1,0
0,1,1
0,0,1,1
5
4
2
3
1
1
1
2
3
2
1
3
2
1
4
Figure 18.16: The GraphRNN
workflow. From left to right, we
progressively add new nodes,
in the form of an extension of
the sequence representing the
connections.
In practice, GraphRNN expands the sequence, by adding the nth
node (graph-level update) as a new subsequence of length n −1 (edge-
level update). Figure 18.16 shows a simple iteration. These updates
are implemented via autoregressive models (see Section 45.3).
18.5
Summary
1. The configuration model is a way to have a synthetic network with
an arbitrary degree distribution. However, if you don’t allow for
parallel edges or self loops, the degree distribution is likely only
going to be approximated.
2. Stochastic block models can recreate a community structure by
taking as input a node partition and the probabilities of connecting
to nodes inside the same community and between communities.
3. The GN and LFR benchmark were created to test community
discovery algorithms. The GN benchmark creates equal size
communities and normal degree distributions, while LFR is able to
return power-law degree distributions and communities of varying
size.
4. Kronecker graphs are generated from a simple seed matrix to
which you recursively apply the Kronecker product, creating high
clustering networks with shifted power law degree distributions
and communities.
5. Alternatively, you can make a random geometric graph, by placing
nodes uniformly on an n-dimensional space and connecting nodes
to all their closest neighbors, at a maximum distance that you can
set as parameter.
