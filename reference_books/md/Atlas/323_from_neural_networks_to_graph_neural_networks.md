# XI Graph Mining > Shallow Graph Learning > From Neural Networks to Graph Neural Networks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 611-613. Cite as [Atlas/323_from_neural_networks_to_graph_neural_networks.md p.N].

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

<!-- p.612 -->
612
the atlas for the aspiring network scientist
the edges themselves as the neural network, which then become a
central part of the learning process. This will require us to define
new graph neural network algorithms, rather than re-using generic
neural network approaches that were not defined specifically for
graphs.
However, I like to think that the two approaches aren’t so different.
This is just my personal view but, if you squint hard at it, many of
the classical neural network approaches are actually graph neural
networks. In Section 43.1 I’ll give an example from natural language
processing, but here I’ll focus on another classical neural network
approach: image convolution. Figure 42.7 shows a depiction of what
a simple convolution operation looks like at an abstract level.
Figure 42.7: A convolution op-
eration. Color determines the
layer of the neural network: red
= input, blue = hidden, green =
output.
The figure shows what one normally does in image convolution:
we chunk the image in a collection of (overlapping) pixels. Then
the neural network learns – across multiple layers – relationships
between adjacent chunks of pixels. Eventually it will figure out that
these chunks here look like an eye, those over there look like a mouth,
and so on until it classifies the image as a face.
But consider a perspective shift, which I represent in Figure 42.8.
Here, each square is a (collection of) pixels. What the neural network
does is to look at each pixel’s neighbors and use them to update the
pixel’s representation. This is literally the same as having a simple
network – a regular grid of nodes – as the input of your neural
network architecture. So, in this simplified example, there are two
differences between a neural network and a graph neural network. A
non-graph neural network:
1. Only accepts simple graphs as inputs; and
2. It requires the simple graphs to be ordered – we know which nodes
come “before” and “after” the current one, for instance the ones
representing the pixel on the left and on the right.
A complex network doesn’t have such a canonical node ordering.
So, to move from neural networks to graph neural networks, we “sim-
ply” have to figure out how to handle arbitrarily complex unordered
graphs.

<!-- p.613 -->
shallow graph learning
613
Figure 42.8: A way of thinking
about image convolution as a
graph neural network problem.
Each square in the grid repre-
sents a pixel. Each pixel can be
though of as a node connected
to its adjacent pixels.
We now take a look at specialized ways to build graph embed-
dings. I decided to focus on two main families of approaches. Here
we focus on spectral embeddings. Then, in the next chapter, we’ll see
a random walk embeddings, which has proven to be a popular and
powerful way of building embeddings.
42.3
Spectral Embeddings
This is the oldest category of graph embeddings techniques. The
objective of the researchers working in this early definition of the
problem was simple dimensionality reduction. In other words, they
were mainly interested in having small vectors representing the
topology around a node without having to look at the entirety of its
neighborhood – that is to say, its adjacency vector. In practice, they
were trying to have some sort of network-aware Principal Component
Analysis (Section 5.6).
Let’s repeat the general idea of embedding nodes: if nodes u
and v are connected to each other by a strong link Auv, then their
embeddings Zu and Zv should be similar. In spectral embeddings
you want to find a good loss function that approximates well your
objective which can be optimized by solving an eigenvector problem.
In practice, you want to find the right matrix representation of your
graph corresponding to that specific loss function.
These matrix representations are sometimes transformations of A,
but most often of the Laplacian L. Let’s look at a simple example to
warm up. Figure 42.9(a) shows a graph. Here, I choose to transform
A into D−1/2AD−1/2 – see Figure 42.9(b)). The first step to get the
embedding is to calculate the Single Value Decomposition (SVD) of
that transformed matrix – see Section 5.6.
Remember that SVD produces three outputs – the singular values
and two matrices with the singular vectors. For now, I only show you
the singular values in Figure 42.9(c), which give you an idea of the
