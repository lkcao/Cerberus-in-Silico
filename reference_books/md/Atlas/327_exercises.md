# XI Graph Mining > Shallow Graph Learning > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 620-622. Cite as [Atlas/327_exercises.md p.N].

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

<!-- p.621 -->
shallow graph learning
621
4. Make 2D edge embeddings by pooling each of the three node
embeddings from the previous exercises. Use the product as the
pooling function. Plot them on a scatter plot, coloring existing vs
non existing edges with two different colors.
5. Make a graph embedding of the network by hierarchically aggre-
gating the node embeddings in two layers: first from the nodes
into two virtual nodes corresponding to the two clusters of the
network (which you have to find somehow) and then aggregating
the two virtual nodes into a single final virtual node. Show the
difference between these embeddings and flat embedding.

<!-- p.622 -->
1 Tomas Mikolov, Kai Chen, Greg Cor-
rado, and Jeffrey Dean. Efficient estima-
tion of word representations in vector
space. arXiv preprint arXiv:1301.3781,
2013a
2 Tomas Mikolov, Ilya Sutskever, Kai
Chen, Greg S Corrado, and Jeff Dean.
Distributed representations of words
and phrases and their compositionality.
Advances in neural information processing
systems, 26:3111–3119, 2013b
43
Random Walk Embeddings
In this chapter we continue looking at how to build node and graph
embeddings. This time, we focus on doing so via random walks. I
split this chapter out from the previous one, because there are a ton
of random walk embedding methods. The reason is that making
embedding via random walks hits three seducing spots. First, it
is easy to do, there isn’t much easier than doing a random walk.
Second, it is flexible: there are many ways to bias your random
walks, which can lead to meaningfully different embeddings. Finally,
random walk embeddings work really well, they are very expressive.
Let’s take a look at them.
43.1
Basic Idea
The general approach of the embedding methods in the random walk
category is to generate embeddings of a node by performing several –
you guessed it – random walks. The embedding of node v is created
by starting a bunch of random walks from v and noting down which
nodes appear in these random walks.
We know this is useful, because it works in natural language
processing (NLP). In the famous Word2Vec approach1,2 we want to
make embeddings of words. To embed the word v we note down
the other words used in sentences where we use v. Two words, u
and v have similar embeddings if they are used around the same
words – that means they must share some semantic or syntactic
similarity. The reason why I’m describing Word2Vec is that this NLP
technique can be translated directly into network terms. In fact, if
you were a network supremacist (I know I am), you might even say
that Word2Vec is a network algorithm, and the NLP people are quiet
about it – just like in Section 42.2 we saw that image convolution is a
network algorithm specifically designed for simple grids. Let’s look
at Figure 43.1.
In Word2Vec you are basically saying that each word is a node
