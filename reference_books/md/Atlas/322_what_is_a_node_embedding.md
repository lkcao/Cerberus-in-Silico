# XI Graph Mining > Shallow Graph Learning > What is a Node Embedding?

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 606-611. Cite as [Atlas/322_what_is_a_node_embedding.md p.N].

<!-- p.606 -->
1 William L Hamilton. Graph represen-
tation learning. Morgan & Claypool
Publishers, 2020
2 Michael M Bronstein, Joan Bruna, Taco
Cohen, and Petar Veliˇckovi´c. Geometric
deep learning: Grids, groups, graphs,
geodesics, and gauges. arXiv preprint
arXiv:2104.13478, 2021
3 Palash Goyal and Emilio Ferrara.
Graph embedding techniques, appli-
cations, and performance: A survey.
Knowledge-Based Systems, 151:78–94,
2018
4 https://github.com/palash1992/GEM
5 Michael M Bronstein, Joan Bruna,
Yann LeCun, Arthur Szlam, and Pierre
Vandergheynst. Geometric deep
learning: going beyond euclidean data.
IEEE Signal Processing Magazine, 34(4):
18–42, 2017
6 Prithviraj Sen, Galileo Namata,
Mustafa Bilgic, Lise Getoor, Brian
Gallagher, and Tina Eliassi-Rad. Collec-
tive classification in network data. AI
magazine, 29(3):93–93, 2008
42
Shallow Graph Learning
In the next chapters we’re going to fully explore the recent and
quickly evolving field of Graph Neural Networks (GNNs). I already
mentioned some basics of neural networks in Section 6.4 and ideas
on what they can do on graphs in Section 15.3. Now it’s time to
explain exactly how you can use neural networks on graphs to
perform those – and more – tasks.
There are a few good books if you want to get into this topic more
in depth1,2, which you should check out. Some of the surveys in the
literature3 also come with code4 that you can use to follow along the
explanations.
For the time being, we’re focusing on building “embeddings”. A
small terminology note: building embeddings and using them in
GNNs can go under different terms depending on where the focus
is. For instance, GNNs can be considered a special case of the more
general geometric learning that goes beyond the use of Euclidean
space in data analysis5. We’ll see more on the use of complex non-
Euclidean geometries in Chapter 47. Another term you could see is
“collective classification” field: the attempt of classifying nodes by
looking at how they relate to the rest of the network6.
Finally, one thing you need to know to read these chapters criti-
cally. In the next couple of chapters, I am adopting a purely struc-
tural approach to build node embeddings. This means that they are
built exclusively by looking at their connections. It is only in Chap-
ter 44 that I’m going to give you a fuller picture that takes the node
attributes into account as well. So don’t assume that looking at the
connections is the only way to build a node embedding!
42.1
What is a Node Embedding?
A node embedding is a vector of numbers that describes the node’s
role in the complex network structure. To get a node embedding you
need a function that maps each node of your network to a vector

<!-- p.607 -->
shallow graph learning
607
of numbers. Figure 42.1 shows a stylized example of what a node
embedding is. We transform the original graph (Figure 42.1(a)) into a
set of two-dimensional numerical vectors for each of its nodes (Figure
42.1(b)). These vectors have a spatial relationship reflecting some of
the graph’s properties (Figure 42.1(c)).
3
7
8
5
9
2
4
6
1
(a)
Node
Embedding
1
{0.88, 0.69}
2
{0.88, 0.69}
3
{0.88, 0.69}
4
{1, 1}
5
{0.48, 0.66}
6
{0, 0}
7
{0.42, 0.1}
8
{0.42, 0.1}
9
{0.42, 0.1}
(b)
4
5
6
1,2,3
7,8,9
(c)
Figure 42.1: (a) An example
graph. (b) One of the possible
embeddings of (a), assigning a
two dimensional vector to each
node. (c) The scatter plot repre-
sentation of (a)’s embeddings.
Properties of Good Embeddings
Not all functions turning a node into a vector of numbers are good.
To be useful, a node embedding should satisfy at least a few basic
properties:
1. An embedding should be small, meaning that it should have a
low dimensionality, few entries. If your network has |V| nodes,
then the vector representing each node should have fewer than |V|
entries.
2. An embedding should be dense, you don’t want most of your
entries in most of your node embeddings to be zeroes – otherwise,
why having those dimensions in the first place, if they don’t give
you much extra information?
3. An embedding should be permutation invariant: we shouldn’t
be getting different embedding depending on the order in which
we’re exploring the nodes.
4. An embedding should be a faithful representation of the topology
of your network. Nodes that are “similar” should be represented
by vectors at a low distance – as Figure 42.2 shows.
The aim of the embedding function is to embed your nodes into a
low dimensional space in a way that respects at least those properties.
You can think of your nodes as the points of a scatter plot: points that
are spatially close to each other are similar. If this low dimensional
representation is any good, you can then analyze this scatter plot and
discover interesting properties of your nodes. This is helpful, because

<!-- p.608 -->
608
the atlas for the aspiring network scientist
3
7
8
5
9
2
4
6
1
7
9
Graph
Embedding Space
Figure 42.2: A graph and its em-
bedding space, where the em-
bedding function represented
by the blue arrows places struc-
turally equivalent nodes nearby
in a 2D embedding space.
usually the scatter plot is (i) easier to analyze than a graph, and (ii) a
more common data structure than a graph on which you can apply a
more diverse set of algorithms that were not developed with graphs
in mind.
The real meat that makes embeddings interesting is the last con-
straint – which connects similarity of embeddings with the similarity
of the nodes. But before we dive into that, there might be a question
lingering in your mind: why are we bothering with graph embed-
dings? We can already represent easily a node with a vector. In fact,
this is something you taught me since Chapter 8! A node is nothing
more than a row in the adjacency matrix of the graph. Thus it is a
vector. Why can’t we use that as our “embedding”?
The reason is that A fails each of the first three constraints:
1. It is not low-dimensional. If you slice the adjacency matrix, your
nodes will be represented by a vector of length |V|, which doesn’t
save you any dimensions.
2. It is binary and sparse, therefore not information-dense. Most
algorithms that you want to apply on your embeddings don’t
work well with this sort of input data.
3. It is not permutation invariant. You will get a different embed-
ding depending on how you sort the rows and columns of your
matrix. So you could get two isomorphic graphs with different
embeddings!
I show you an example of the last problem in Figure 42.3. You can
tell that the two graphs defined by the two matrices I show there are
isomorphic, because one matrix is the rotation of the other – quite
literally, I was too lazy to make another figure from scratch, so I just
rotated it in latex.
In fact, you want something even stronger than permutation invari-
ance. You want permutation equivariance: not only the embeddings
of a node should not be changed by the order in which you visit

<!-- p.609 -->
shallow graph learning
609
(a)
(b)
Figure 42.3: (a) An adjacency
matrix. (b) The adjacency ma-
trix of a graph isomorphic to
the one represented by the
adjacency matrix in (a).
the graph, but nodes in the exact same position in the graph should
always get the same embeddings.
Embeddings and Node Similarity
Let’s now focus on the most interesting of the constraints I men-
tioned: similar nodes should get similar embeddings. This means
that we need to decide how to calculate the similarity of nodes and of
embeddings.
The similarity of embeddings is the easiest, because they are just
numerical vectors, so let’s start from there. We can store all our
embeddings in a matrix, let’s call it Z. Z is a |V| × d matrix, where
each node v ∈V gets a d dimensional vector. One can estimate the
similarity between two node embeddings Zu and Zv by their dot
product ZT
u Zv. Great.
What about node similarity? The whole point of making embed-
dings was that we cannot easily quantify a network structure, so
aren’t we lost in recursion? Well, actually there are many ways to es-
timate node similarity: we saw a few when we talked about different
roles and structural equivalences in Chapter 15. The fact that there
are no unique ways to define node similarity shouldn’t scare you, but
empower you: you can define different embeddings depending on
your notion of node similarity, which depends on what you want to
do with your embeddings. In other words, you can build and opti-
mize embeddings for many specific tasks – Figure 42.4 shows you a
perfectly valid alternative embedding for the network from Figure
42.1.
The example I show in Figure 42.1 is one you’d use if you wanted
your embeddings to help you with community discovery or some
spreading event on the network. However, it would be poor when it
comes to estimate, for instance, structural equivalence (Section 15.2),
which Figure 42.4 instead captures.
Note that you have an additional degree of freedom: not only
you can decide which function you use to create the embedding,
you can also decide the shape of the space in which you’re creating

<!-- p.610 -->
610
the atlas for the aspiring network scientist
Node
Embedding
1
{0.01, 0.01}
2
{0.01, 0.01}
3
{0.01, 0.01}
4
{0.01, 1}
5
{0.33, 0.5}
6
{0.05, 0.9}
7
{0.05, 0.05}
8
{0.05, 0.05}
9
{0.05, 0.05}
(a)
4
6
5
1,2,3
7,8,9
(b)
Figure 42.4: (a) A different
valid embedding of the graph
in Figure 42.1(a), assigning a
two dimensional vector to each
node. (b) The scatter plot repre-
sentation of (a)’s embeddings.
7 Dmitri Krioukov, Fragkiskos Pa-
padopoulos, Maksim Kitsak, Amin
Vahdat, and Marián Boguná. Hyperbolic
geometry of complex networks. Physical
Review E, 82(3):036106, 2010
8 Ginestra Bianconi and Christoph
Rahmede. Emergent hyperbolic network
geometry. Scientific reports, 7:41974, 2017
9 Maksim Kitsak, Ivan Voitalov, and
Dmitri Krioukov. Link prediction with
hyperbolic geometry. Physical Review
Research, 2(4):043113, 2020
the embedding. For simplicity, in Figures 42.4(a) and 42.4(b) I use
an Euclidean space: each dimension has equal importance and the
distance between two points is determined by the length of the
straight line between the points. This is not the only choice. For
instance, some researchers use a hyperbolic space7,8,9, where the
distance between two points is not determined by a straight line, but
by the branch of a hyperbole.
Classical Embeddings
At this point in the chapter, you might feel a bit daunted by the
concept of embeddings. It ostensibly looks simple: to embed is to
transform a node in a vector of numbers. But you might think that, in
order to encode the complexity of what a node does in a potentially
large structure you might have to apply ridiculously sophisticated
and advanced algorithms. In this subsection, I want to convince you
that this isn’t true. In fact, you have seen me using node embeddings
– without me telling you that I was – ever since Section 2.7! Let me
show you the first case of node embeddings you saw in the book,
stripped away of some unnecessary complexity: Figure 42.5 is a
simplified reproduction of Figure 2.7 – literally the first network you
saw in the book.
Figure 42.5: A simple graph
whose nodes are located on a
2D space interpreting their 2D
embeddings as spatial coordi-
nates.
I can hear you thinking: Michele, what the hell are you talking about?
But bear with me for a second. In Figure 42.5 I need to decide where
to put the nodes on a 2D plane. That means I need to figure out a
pair of x and y coordinates so that the network looks understandable.
The way I decide the values of x and y for each node depends on
their connections in the network. This is equivalent to say that I use
the structure of the network to assign to each node a 2D numerical

<!-- p.611 -->
shallow graph learning
611
vector. In turn, this also means exactly that I embed the network
structure in a 2D space.
It would be ugly if there were edge crossings or the nodes over-
lapped, so the network structure constrains how I build these vectors.
Every time you try to display your network in the clearest form pos-
sible, you are creating 2D (sometimes 3D) node embeddings. In fact,
there are a bunch of specialized algorithms that layout your networks
– we’ll see them in Chapter 51. They are a relatively simple way to
create node embeddings – but, crucially, it is a totally valid way to do
it.
42.2
From Neural Networks to Graph Neural Networks
The main reason people nowadays can’t get enough of making new
ways of building node embeddings is because node embeddings are
a perfect way to boil down the complexity of a graph in a way that
classical neural network architectures can understand it. To see what
I mean, we shall take another look at Figure 6.12, which I reproduce
here as Figure 42.6.
(a) Feedforward.
(b) Recurrent.
(c) Modular.
Figure 42.6: Different neural
networks. The node color de-
termines the layer type: input
(red), hidden (blue), output
(green).
From the figure, you can see the general architecture of a neural
network. The input goes into the input layer, it is processed by one
or more hidden layers, until the neural network produces an output
in the output layer. Now, as I mentioned in Chapter 41, the problem
here is that the input layer is a vector of numbers, but networks
aren’t vectors of numbers. If they were, analyzing them would be
easy and this book wouldn’t exist. So we need to find a way to
transform them into something a neural network understands. Which
is embeddings, as I mentioned.
We generally call this approach “shallow learning” because we
use the network only to build the embeddings. However, once we
have the embeddings, we forget about the network and we don’t
use it any more – there are no more edges in the vectors of numbers
we feed into the algorithm. As I already outlined, when we get to
Chapter 44, we’ll deal with “deep learning”. In this case, we use
