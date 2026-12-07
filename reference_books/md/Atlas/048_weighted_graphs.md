# II Graph Representations > Basic Graphs > Weighted Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 95-97. Cite as [Atlas/048_weighted_graphs.md p.N].

<!-- p.95 -->
basic graphs
95
(a)
(b)
Figure 6.5: (a) A directed edge.
(b) A directed graph.
9 Alain Barrat, Marc Barthelemy, Ro-
mualdo Pastor-Satorras, and Alessandro
Vespignani. The architecture of complex
weighted networks. Proceedings of the
national academy of sciences, 101(11):
3747–3752, 2004a
10 Mark EJ Newman. Analysis of
weighted networks. Physical review E, 70
(5):056131, 2004a
graph – Figure 6.5(b).
Note that, in a directed graph (or digraph) representation, an edge
always has a direction. If two nodes have a reciprocal relationship,
convention dictates that we draw two directed edges pointing in the
two directions, to make such relationship explicit.
In general, when you have a directed graph G, you can calculate
its reverse graph by flipping all edge directions.
6.3
Weighted Graphs
Another way to make edges more interesting is realizing that two
connections are not necessarily equally important in the network.
One of the two might be much stronger than another. We are all
familiar with the concepts of “best friend” and “Facebook friend”.
One is a much more tightly knit connection than the other.
For this reason, we can add weights to the edges9,10. A weight is
simply an additional quantitative information we add to the connec-
tion. A possible notation could be (u, v, w): nodes u and v connect
to each other with strength w. So our graph definition now changes
to G = (V, E, W), where W is our set of possible weights. W is prac-
tically always included in the set of real numbers, and most of the
times in the set of real positive numbers – i.e. W ⊆R+. Now we have
a weighted graph.
2
1
3
3
5
Figure 6.6: A weighted graph.
The weight of the edge dictates
its label and thickness.
Graphically, we usually represent the weight of a connection
either by labeling the edge with its value, or simply by using visual
elements such as the line thickness. I do both things in Figure 6.6.
Edge weights can be interpreted in two opposite ways, depending
on what the network is representing. They can be considered the

<!-- p.96 -->
96
the atlas for the aspiring network scientist
11 Boris C Bernhardt, Zhang Chen,
Yong He, Alan C Evans, and Neda
Bernasconi. Graph-theoretical analysis
reveals disrupted small-world organi-
zation of cortical thickness correlation
networks in temporal lobe epilepsy.
Cerebral cortex, 21(9):2147–2157, 2011
12 Takayuki Mizuno, Hideki Takayasu,
and Misako Takayasu. Correlation
networks among currencies. Physica A:
Statistical Mechanics and its Applications,
364:336–342, 2006
13 Jonathan Friedman and Eric J Alm.
Inferring correlation networks from
genomic survey data. PLoS computational
biology, 8(9):e1002687, 2012
proximity between the two nodes or their distance. This can and
will influence the results of many algorithms you’ll apply to your
graph, so this semantic distinction matters. For instance, if you’re
looking for the shortest path (see Chapter 13) in a road network, your
edge weight could mean different things. It could be a distance if it
represents the length of the trait of road: longer traits will take more
time to cross. Or it can be a proximity: it could be the throughput of
the trait of road in number of cars per minute that can pass through
it – or the number of lanes. If the weight is a distance, the shortest
path should avoid high edge weights. If the weight is a proximity, it
should do its best to include them.
To sum up, “proximity” means that a high weight makes the
nodes closer together; e.g. they interact a lot, the edge has a high
capacity. “Distance” means that a high weight makes the nodes
further apart; e.g. it’s harder or costly to make the nodes interact.
Edge weights don’t have to be positive. Nobody says nodes should
be friends! Examples of negative edge weights can be resistances in
electric circuits or genes downregulating other genes. This observa-
tion is the beginning of a slippery slope towards signed networks,
which is a topic for another time (namely, for Section 7.2, if you want
to jump there).
The network in Figure 6.6 has nice integer weights. In this case,
the edge weights are akin to counts. For instance, in a phone call
network, it could be the number of times two people have called each
other. Unfortunately, not all weighted networks look as neat as the
example in Figure 6.6. In fact, most of the weighted networks you
might work with will have continuous edge weights. In that case,
many assumptions you can make for count weights won’t apply – for
instance when filtering connections, as we will see in Chapter 27.
By far, the most common case is the one of correlation networks.
In these networks, the nodes aren’t really interacting directly with
one another. Instead, we are connecting nodes because they are
similar to each other, for some definition of similarity. For instance,
we could connect brain areas via cortical thickness correlations11, or
currencies according to their exchange rate12, or correlating the taxa
presence in different biological communities13.
These cases have more or less the same structure. I provide an ex-
ample in Figure 6.7. In this case, nodes are numerical vectors, which
could represent a set of attributes, for instance. We calculate a corre-
lation between the vectors, or some sort of attribute similarity – for
instance mutual information (Section 3.5). We then obtain continuous
weights, which typically span from −1 to 1. And, since every pair of
nodes have a similarity (because any two vectors can be correlated,
minus extremely rare degenerate cases), every node is connected to

<!-- p.97 -->
basic graphs
97
every other node. So, when working with similarity networks, you
will have to filter your connections somehow, a process we call “net-
work backboning” which is far less trivial that it might sound. We
will explore it in Chapter 27.
A
B
C
0.04
0.36
0.77
C
B
A
Figure 6.7: A typical workflow
for correlation networks: (left to
right) from nodes represented
as some sort of vectors, to a
graph with a similarity measure
as edge weigth.
6.4
Network Types
Now that you know more about the various features of different net-
work models, we can start looking at different types of networks. I’m
going to use a taxonomy for this section. I find this way of organizing
networks useful to think about the objects I work with.
Simple Networks
The first important distinction between network types is between
simple and complex networks. A simple network is a network we
can fully describe analytically. Its topological features are exact and
trivial. You can have a simple formula that tells you everything you
need to know about it. In complex networks that is not possible, you
can only use formulas to approximate their salient characteristics.
The difference between a simple network and a complex network
is the same between a sphere and a human being. You can fully
describe the shape of a sphere with a few formulas: its surface is
4πr2, its volume is 4
3πr3. If you know r you know everything you
need to know about the sphere. Try to fully describe the shape of
a human being, internal organs included, starting from a single
number. Go on, I have time.
What do simple networks look like? I think the easiest example
conceivable is a square lattice. This is a regular grid, in which each
node is connected to its four nearest neighbors. Such lattice can either
span indefinitely (Figure 6.8(a)), or it can have a boundary (Figure
6.8(b)). Their fundamental properties are more or less the same.
Knowing this connection rule that I just stated allows you to picture
any lattice ever. That is why this is a simple topology.
Regular lattices can come in many different shapes besides square,
for instance triangular (Figure 6.9(a)) or hexagonal (Figure 6.9(b)).
