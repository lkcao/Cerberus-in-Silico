# II Graph Representations > Matrices > Adjacency Matrix

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 119-124. Cite as [Atlas/061_adjacency_matrix.md p.N].

<!-- p.119 -->
8
Matrices
Graphs, with their fancy nodes and edges, are not the only way to
represent a network. One can do so also by using matrices. In fact,
ask some people and they will tell you that everything is a matrix.
What’s a number if not a zero-dimensional tensor (Section 5.3)? I
mean, come on!
Unfortunately, I am not one of those people, so this chapter will
contain only the bare minimum for you to smile and nod while
talking to them.
The reason of having this chapter is because sometimes operations
are more natural to understand with the graph models, and some-
times they are just matrix operations. Which perspective is more
useful – graph vs matrix – often depends on the perspective used by
the researcher(s) discovering a given property of developing a given
tool. So in the book I’ll often switch back and forth between these
two representations, and this chapter is your map not to get lost once
I start rambling about the “supra adjacency matrix”, whatever the
hell that means.
In each of the sections of this chapter we will see a different way
of making a matrix that has a meaningful correspondence to more
and more advanced network structures. These will enable interesting
operations via the linear algebra techniques I introduced in Chapter
5.
8.1
Adjacency Matrix
Basics
The adjacency matrix is a deceptively simple object. Suppose that you
have a group of friends and you want to keep a tally of who’s friend
with whom. You can make a table with one friend per row and one
friend per column. If two people say they know each other, you can
just put a cross in the corresponding cell, as my example shows in

<!-- p.120 -->
120
the atlas for the aspiring network scientist
Do you
know each
other?
Yes!
Yes!
1
5
1 2 3 4 5
1
2
3
4
5 x
x
(a)
7
8
9
1
2
3
4
5
6
(b)
(c)
Figure 8.1: (a) A vignette of
how one would construct an ad-
jacency matrix. (b) An example
graph. (c) The adjacency matrix
of (b). Rows and columns are in
the same order as the node ids
(so the first row/column refers
to node 1, the second to node 2,
etc).
Figure 8.1(a). Well, that’s it. That’s an adjacency matrix.
The adjacency matrix is the basic representation of a graph as
a matrix. Each row/column corresponds to a node. Each cell rep-
resents an edge, set to one if the edge exists, and zero otherwise.
If the graph is undirected, each edge sets two cells to one. If the
edge connects nodes u and v both the Auv and the Avu entries are
equal to one. Figure 8.1(b) shows a graph and Figure 8.1(c) shows
its adjacency matrix – in the graph view I labeled the nodes with the
order as they appear in the adjacency matrix: the first row/column
represents node 1, the second row/column is for node 2, and so on.
In Figures 8.1(b) and 8.1(c) we have the simplest graph possible:
the unweighted undirected graph. In this case, the adjacency matrix
carries a few properties. For instance, the graph has no self-loops
– edges connecting a node to itself. For this reason, the diagonal
of the adjacency matrix contains zeros. We like to keep it that way,
because we’ll use the diagonal for all sorts of interesting stuff later
on – for instance later on when dealing with the graph Laplacian.
The adjacency matrix is also square, meaning that it has the same
number of rows and columns. Moreover, it is symmetric, meaning
that ∀u, v Auv = Avu. The diagonal divides the matrix into two
identical triangular halves.
You can calculate the complement of any graph by simply calcu-
lating 1 −A, with 1 being a matrix full of ones – although you might
want to fill its diagonal with zeros to avoid self loops, which are
usually ignored in complement graphs.
A few interesting properties of binary adjacency matrices. The
sum of the rows – and of the columns in a symmetric matrix – is
equal to the node’s number of connections, which we call the degree
(and will be the topic of Chapter 9). If the graph is directed the
rows/columns give you the the number of arrow tails and heads
connected to the node. The sum of the entries of the matrix is 2 times
the number of edges (undirected) or the number of edges (directed).

<!-- p.121 -->
matrices
121
Directed, Weighted, Bipartite Adjacency
We can adapt the adjacency matrix to deal with all the complications
we introduced in the graph model in Chapters 6 and 7. For instance,
we can represent a directed graph by breaking the symmetry prop-
erty we just enunciated. If Auv is allowed to be zero when Avu is one,
then it means that we just introduced directionality in the matrix, as
Figure 8.2 shows. Transposing A in a directed graph means to reverse
all edge directions. Note that different authors/papers might follow
different conventions. Some will represent the u →v edge as Auv
and some as Avu. So make sure you identify the convention before
you start working your way through the paper!
(a)
8
7
6
2
4
1
3
9
5
(b)
Figure 8.2: (a) A non-symmetric
adjacency matrix. (b) The corre-
sponding directed graph.
If we want edge weights to exploit the power of linear algebra also
on weighted graphs (Section 6.3), we can allow values different than
one for the cells representing edges. Now we can have an arbitrary
real value in the cells, representing the connection’s strength – see
Figure 8.3.
(a)
2
5
4
5
5
4
2
3
5
3
3
5
2
2 6
9
6
3
2
5
4
7
1
8
(b)
Figure 8.3: (a) A non-binary
adjacency matrix. (b) The corre-
sponding weighted graph.
What else? We can make the adjacency matrix not square if we
need to represent a bipartite network. The different numbers of rows
and columns allow us to use one dimension to represent the nodes
in V1 and the other to represent the nodes in V2. Figure 8.4 depicts
an example. The downside is that we lose the power of the diagonal
we had in the adjacency matrix – which doesn’t seem like a big deal
now, because at the moment I’m being all hush hush about what this
power really is.

<!-- p.122 -->
122
the atlas for the aspiring network scientist
(a)
3
4
6
1
5
2
9
7
8
10
2
4
1
5
3
6
(b)
Figure 8.4: (a) A non-square
adjacency matrix. (b) The corre-
sponding bipartite graph.
Of course, it’s possible to have a square adjacency matrix for a
bipartite network if |V1| = |V2|. You can also “squarify” a bipartite
adjacency matrix by dividing it in four blocks. The blocks on the
main diagonal contain zeros, while the blocks in the other diagonal
contain the original adjacency matrix. Such a construct is a (|V1| +
|V2|) × (|V1| + |V2|) matrix, and they can be useful. Figure 8.5 shows
an example. Note that transposing the adjacency matrix of a bipartite
network with V1 and V2 node types will change its shape, from being
a |V1| × |V2| matrix to a |V2| × |V1| matrix.
0
A
AT 0
|V1|
|V1|
|V2|
|V2|
Figure 8.5: A way to build a
(|V1| + |V2|) × (|V1| + |V2|)
square matrix starting from
A, a non-square bipartite adja-
cency matrix.
Multilayer Adjacency
Finally we can – and do – represent even multilayer networks with
matrices. We have two options to do so. We can either use tensors or
the supra adjacency matrix.
I introduced tensors in Section 5.3 as generalized vectors. As a
refresher, a vector can be seen as a monodimensional array: a list
of values. A matrix could be said to be a two-dimensional array. A
tensor is a multidimensional array: we can have as many dimensions
as we want.
A one-to-one coupled multilayer network can be represented
with a three-dimensional vector. The first two dimensions – rows
and columns – are the nodes, and the third dimension is the layers.
Mathematically, the Auvl entry in the tensor tells you the relationship
between nodes u and v in layer l. Figure 8.6 provides an intuitive
example. Note that we are assuming that the nodes are sorted in the
same way across the third dimension, thus the inter-layer couplings

<!-- p.123 -->
matrices
123
(a)
(b)
Figure 8.6: (a) A three dimen-
sional tensor. (b) The corre-
sponding multilayer graph.
1 Mason A Porter. What is... a multilayer
network. Notices of the AMS, 65(11):
1419–1423, 2018
(see Section 7.2) are implicit.
Tensors start getting into trouble when you want to deal with
many-to-many couplings. In this case, my suggestion would be to
find a different job to use the supra adjacency matrix1. To build this
matrix you apply a strategy that is relatively similar to the squarifica-
tion of a bipartite adjacency matrix. In practice, you start by taking
the simple adjacency matrices for each layer independently. You put
them those as blocks in the diagonal of the supra adjacency matrix.
Then you can use the rest of the matrix to represent the inter-layer
couplings. This can work because each entry u in the supra adjacency
matrix stands for a node in a given layer. A Auv entry outside the
diagonal blocks tells you if the node-in-layer represented by the uth
row in the matrix is coupled with the node-in-layer represented by
the vth column. Figure 8.7 shows you a many-to-many multilayer
network and its corresponding supra adjacency matrix.
(a)
(b)
Figure 8.7: (a) A multilayer
network with many-to-many
interlayer couplings. Each slice
represents a different layer
of the network. Dashed grey
lines represent the inter-layer
coupling connections. (b) The
supra adjacency matrix of (a).
As you can see, there is no problem if layers don’t have the same
number of nodes, as blocks are allowed to have different sizes and
their off-diagonal parts are still able to represent the inter-layer
couplings.

<!-- p.124 -->
124
the atlas for the aspiring network scientist
8.2
Stochastic
Adjacency matrices are nice, but I think most of the times you’ll see
them transformed in various ways to squeeze out all the possible
analytic juice. The simplest makeover we can give to the adjacency
matrix is to convert it into a stochastic matrix. This means that we
normalize it, dividing each entry by the sum of its corresponding row
– this means that each of its rows sums to one. If nodes u and v are
connected, and u has 5 connections, the Auv entry will be 1/5 = 0.2.
Figure 8.8 shows an example of this stochastic transformation.
7
8
9
1
2
3
4
5
6
(a)
(b)
(c)
Figure 8.8: (a) The original
graph. (b) The adjacency matrix
of (a). (c) The corresponding
stochastic version.
What’s the usefulness of the stochastic adjacency matrix? The first
direct use we can make of it is to calculate transition probabilities.
This is literally what it contains: each entry is the probability that
a random walker (see Chapter 11) on a given node (row) will cross
that edge. Since non-edges have value zero, it is impossible to follow
them. In Figure 8.8(a) we see that node 9 has degree equal to five.
This corresponds to having five entries set to one in Figure 8.8(b). If
we close our eyes and pick one of these at random, each one has a
probability of 0.2 to be picked. That is the value in Figure 8.8(c).
Suppose we picked node 6 and that we repeat the exercise. Picking
one of node 6’s neighbors at random has a probability of 0.17, and we
end up – for instance – on node 3. We might want to know what was
the likelihood of ending in node 3 starting from node 9 and doing
exactly two random jumps. The probability is not simply the product
of the two jumps – as we would do naively for independent events
(see Section 2.3) – because there is an alternative route. We could
have visited node 8 first and then moved to 3. We have to keep track
of all possible alternative paths, and this becomes really unwieldy
when we start considering longer random walks.
Luckily, we don’t have to do it. The stochastic matrix has the
power of telling us what we want. It’s literally its power. Say A is
our stochastic matrix. We just saw how A is just the probability of
transitioning from one node to another. In other words, it gives us
the probability of all transitions for random walks of length 1 – the
length of a walk is the number of edges we crossed or the number
of steps we took (we’ll talk in depth about this in Chapter 10). Let’s
