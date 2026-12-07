# II Graph Representations > Basic Graphs > Network Types

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 97-102. Cite as [Atlas/049_network_types.md p.N].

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

<!-- p.98 -->
98
the atlas for the aspiring network scientist
(a)
(b)
Figure 6.8: (a) An infinite lattice
without boundaries. (b) A finite
lattice with 25 nodes and 40
edges.
14 Graham Brightwell and Peter Winkler.
Maximum hitting time for random
walks on graphs. Random Structures &
Algorithms, 1(3):263–276, 1990
They also don’t necessarily have to be two dimensional as the exam-
ples I made so far: you can have 1D (Figure 6.9(c)) and 3D (Figure
6.9(d)) lattices – the latter might be a bit hard to see, but it is a cube
of with four nodes per side.
(a)
(b)
(c)
(d)
Figure 6.9: Different lattice
types. (a) Triangular. (b) Hexag-
onal. (c) One dimensional. (d)
Three dimensional cube.
Even if deceptively simple, lattices can be extremely useful and are
used as starting point for many advanced tasks. For instance, they
are at the basis of the small-world graph generator (Section 17.2) and
of our understanding of epidemic spread in society (Chapter 20).
Lattices are not the only simple network out there. There is a wide
collection of other network types. These are usually developed as
the simplest illustrative examples for explaining new problems or
algorithms. A few of my favorites (yes, I’m the kind of person who
has favorite graphs) are the lollipop graph14 (a set of n nodes all
connected to each other plus a path of m nodes shooting out of it,
Figure 6.10(a)), the wheel graph (which has a center connected to
a circle of m nodes, Figure 6.10(b)), and the windmill graph (a set
of n graphs with m nodes and all connections to each other, also all
connected to a central node, Figure 6.10(c)). Once you figure out
what rule determines each topology, you can generate an arbitrary set
of arbitrary size of graphs that all have the same properties.
Complex Networks
If simple networks were the only game in town, this book would
not exist. That is because, as I said, you can easily understand all

<!-- p.99 -->
basic graphs
99
(a)
(b)
(c)
Figure 6.10: Different simple
networks. (a) Lollipop graph.
(b) Wheel graph. (c) Windmill
graph.
their properties from relatively simple math. That is not the case
when the network you’re analyzing is a complex network. Complex
networks model complex systems: systems that cannot be fully
understood if all you have is a perfect description of all their parts.
The interactions between the parts let global properties emerge
that are not the simple sum of local properties. There isn’t a simple
wiring rule and, even knowing all the wiring, some properties can
still take you by surprise.
Personally, I like to divide complex networks into two further
categories: complex network with fundamental metadata and without
fundamental metadata. We saw that you can have edge metadata, the
direction and weight. In Chapter 7 we’ll see you can have even more,
attached to both nodes and edges. The difference I’m trying to make
is that, if the metadata are fundamental, they change the way you
interpret some or all the metadata themselves.
To understand non-fundamental metadata, think about the fact that
social networks, infrastructure networks, biological networks, and so
on, model different systems and have different metadata attached to
their nodes and edges. They can be age/gender, activation types, up-
and down-regulation. However, the algorithms and the analyses you
perform on them are the same, regardless of what the networks rep-
resent. They have nodes and edges and you treat them as such. You
perform the Euler operation: you forget about all that is unnecessary
so you can apply standardized analytic steps.
That is emphatically not true for networks with fundamental meta-
data. In that case, you need to be aware of what the metadata repre-
sent, because they change the way you perform the analysis and you
interpret the results. A few examples:
• Affiliation networks. These are networks that, for instance, connect
individuals to the groups they belong to. Here it is clear that one
node type includes the other – the group includes the individual.
This is fundamentally different when you have node types at an
equal level – for instance if you connect people to the products
they buy.
• Interdependent networks. These usually model some sort of physical

<!-- p.100 -->
100
the atlas for the aspiring network scientist
15 Finn V Jensen et al. An introduction
to Bayesian networks, volume 210. UCL
press London, 1996
16 Nir Friedman, Dan Geiger, and
Moises Goldszmidt. Bayesian network
classifiers. Machine learning, 29(2-3):
131–163, 1997
17 Nir Friedman, Lise Getoor, Daphne
Koller, and Avi Pfeffer. Learning
probabilistic relational models. In IJCAI,
volume 99, pages 1300–1309, 1999
system, for instance computers connected to the power plants
they control. Edges express the dependencies of one node on the
other they connect to. In this case, the removal of one node in
one layer has immediate and non-trivial repercussions on all the
layers depending into it, often with catastrophic consequences (see
Section 22.4) – which may not be true for other networks.
• Correlation networks. We saw a glimpse of these networks when we
looked at weighted graphs. Here we have constraints on the edge
weights, which can also be negative. The interpretation of such
edge weights is different from what you would have in regular
weighted networks. For instance, edges with very low weights are
important here, because a strong negative correlation is interesting,
even if its value (−1) is lower than no correlation at all (0).
A special mention for this class of networks should go to Bayesian
networks15,16,17. In a Bayesian network, each node is a variable and
directed edges represent dependencies between variables. If knowing
something about the status of variable u gives you information about
the status of variable v, then you will connect u to v with a directed
(u, v) edge.
In the classical example, you might have three variables: the
probability of raining, the probability of having the sprinklers on,
and the probability that the grass is wet. Clearly, rain and sprinklers
both might cause the grass to be wet, so the two variables point to
them. Rain also might influence the sprinklers, because the automatic
system to save water will not turn them on when it’s raining, since it
would be pointless. Obviously, the fact that the sprinklers are on will
have no effect on whether it will rain or not.
We can model this system with the simple Bayesian network
in Figure 6.11(a) and the corresponding conditional probability
tables in Table 6.11(b). Bayesian networks are usually the output
of a machine learning algorithm. The algorithm will learn the best
network that fits the observations. Then, you can use the network to
predict the most likely probability of the state of a variable given a
new observation of a subset of variables.
Simple examples like this might seem boring, but when you start
having hundreds of variables you can find interesting patterns by
applying some of the techniques you will learn later on. For instance,
you might discover sets of variables that are independent of each
other, even if, at first glance, it might be difficult to tell.
A not so distant relative of Bayesian networks are neural networks,
the bread and butter of machine learning these days. Notwithstand-
ing their amazing – and, sometimes, mysterious – power, neural
networks are actually much more similar to simple networks than to

<!-- p.101 -->
basic graphs
101
Sprinklers
Wet
Raining
(a)
Rain
T
F
0.20
0.80
Sprinkler
Rain
T
F
T
0.01
0.99
F
0.20
0.80
Wet
Rain
Sprinkler
T
F
T
T
0.99
0.01
T
F
0.98
0.02
F
T
0.97
0.03
F
F
0.01
0.99
(b)
Figure 6.11: (a) A Bayesian
network. (b) The conditional
probability tables for the node
states. The tables are referring
to, from top to bottom: Rain,
Sprinkler, Wet.
complex ones. Differently from Bayesian networks, the wiring rules
of neural networks – of which I show some examples in Figure 6.12 –
are usually rather easy to understand.
(a) Feedforward.
(b) Recurrent.
(c) Modular.
Figure 6.12: Different neural
networks. The node color de-
termines the layer type: input
(red), hidden (blue), output
(green).
The way they work is that the weight on each node of the out-
put layer is the answer the model is giving. This weight is directly
dependent on a combination of the weights of the nodes in the last
hidden layer. The contribution of each hidden node is proportional to
the weight of the edge connecting it to the output node. Recursively,
the status of each node in the hidden layer is a combination of all
its incoming connections – combining the edge weight to the node
weight at the origin. The first hidden layer will be directly dependent
on the weights of the nodes in the input layer, which are, in turn,
determined by the data.
What the model does is simply finding the combination of edge
weights causing the output layer’s node weights to maximize the
desired quality function.

<!-- p.102 -->
102
the atlas for the aspiring network scientist
6.5
Summary
1. The mathematical representation of a network is the graph: a
collection of nodes – the actors of the network –, and edges – the
connections among those actors. In a simple graph, no additional
feature can be added, and there is only one edge between a pair of
nodes.
2. If connections are not symmetric, meaning that if you consider
me your friend I don’t necessarily consider you mine, then we
have directed graphs. In directed graphs, edges have a direction so
relations flow one way, unless there is a reciprocal edge pointing
back.
3. In weighted graphs, connections can be more or less strong, indi-
cated by the weight of the edge, a numerical quantity. It doesn’t
have to be a discrete number, nor necessarily positive: for instance
in correlation networks you can have negative continuous weights.
4. Weights can have two meanings: proximity – the edge is the
strength of a friendship –, or distance – the edge is a cost to pay
to cross from one node to another. Different semantics imply that
some algorithms’ results should be interpreted differently.
5. Simple networks are networks whose topology can be fully de-
scribed with simple rules. For instance, in regular lattices you
place nodes uniformly in a space and you connect them with their
nearest neighbors.
6.6
Exercises
1. Calculate |V| and |E| for the graph in Figure 6.1(c).
2. Mr. A considers Ms. B a friend, but she doesn’t like him back. She
has a reciprocal friendship with both C and D, but only C con-
siders D a friend. D has also sent friend requests to E, F, G, and
H but, so far, only G replied. G also has a reciprocal relationship
with A. Draw the corresponding directed graph.
3. Draw the previous graph as undirected and weighted, with the
weight being 2 if the connection is reciprocal, 1 otherwise.
4. Draw a correlation network for the vectors in http://www.networkatlas.
eu/exercises/6/4/data.txt, by only drawing edges with positive
weights, ignoring self loops.
