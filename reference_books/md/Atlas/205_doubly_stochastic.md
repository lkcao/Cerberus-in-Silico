# VIII The Hairball > Network Backboning > Doubly Stochastic

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 385-386. Cite as [Atlas/205_doubly_stochastic.md p.N].

<!-- p.385 -->
network backboning
385
(a)
(b)
Figure 27.4: Establishing a hard
threshold in a network with
correlated edge weights. (a) I
represent the edge weight with
the width of the line. (b) I elimi-
nate all the edges with a weight
lower than a given threshold,
equal for all edges.
8 Paul B Slater. A two-stage algorithm for
extracting the multiscale backbone of
complex weighted networks. Proceedings
of the National Academy of Sciences, 106
(26):E66–E66, 2009
9 Richard Sinkhorn. A relationship
between arbitrary positive matrices and
doubly stochastic matrices. The annals
of mathematical statistics, 35(2):876–879,
1964
10 Richard Sinkhorn and Paul Knopp.
Concerning nonnegative matrices and
doubly stochastic matrices. Pacific
Journal of Mathematics, 21(2):343–348,
1967
distributions and, if you commit it, you will be tormented by scale
free demons in network hell for all eternity.
27.2
Doubly Stochastic
The next approach we look at is the doubly stochastic strategy.
Remember what a stochastic matrix is: it is the adjacency matrix
normalized such that the sum of the columns is 1 (Section 8.2). A
doubly stochastic matrix is a matrix in which the sums of both rows
and columns are equal to one. You can transform an adjacency matrix
into its corresponding doubly stochastic by alternatively normalizing
rows and columns until they both sum to 1.
(a)
(b)
Figure 27.5: An example of
Doubly Stochastic network
backboning. (a) The adjacency
matrix has areas of the network
with different edge weight
scales. (b) Its doubly stochas-
tic counterpart has no such
correlations.
After you perform such normalization, the scale of all edges is
the same, and you break local correlations – as I show in Figure 27.5.
You can now threshold the edges without fearing for the issues we
mentioned before8. The original paper proposing this technique
has specific guidelines on how to perform this thresholding. You
should pick the threshold that allows your graph to be a single
connected component. However, in many cases you might have
different analytic needs. Thus you can specify your own threshold.
The downside of this approach is that not all matrices can be
transformed into a doubly stochastic. Only strictly positive matrices
can9,10, meaning that the matrix cannot contain zero elements. Since
real world networks are sparse, they actually contain lots of zeros.
So this solution cannot be always applied, although, in practice,
my experience is that failure to convergence is the exception rather
than the rule. The easy solution of adding a small ϵ to the matrix
to get rid of zero entries does not always make sense. As ϵ →0,

<!-- p.386 -->
386
the atlas for the aspiring network scientist
meaning that A + ϵ →A, the normalization of A + ϵ does not
converge.
Note also that a doubly stochastic matrix must be square. This
is easy to see: if all rows sum to one, then the sum of all entries in
the matrix must be the number of rows. On the other hand, if all
columns sum to one, the sum of all the entries of the matrix must be
the number of columns. Thus, the number of rows and the number
of columns are the same number. This cheeky proof means that you
cannot apply the doubly stochastic backboning to bipartite networks,
unless |V1| = |V2|.
Doubly stochastic matrices have other fun properties. If you
remember Section 11.1, the leading left eigenvector of a stochastic
adjacency matrix is the stationary distribution, while the leading
right eigenvector is a constant – assuming the graph is connected. In
a doubly stochastic matrix, both the left and the right eigenvectors
are equal to a constant or, in other words, the stationary distribution
of a doubly stochastic matrix is constant. This isn’t really a necessary
thing to know while doing network backboning, but I though it was
cool, so do with this information what you will.
27.3
High-Salience Skeleton
The intuition behind the high salience skeleton (HSS) is that a
network is a structure facilitating the exchange of information or
goods. Thus, some connections are more important than others
because they keep the network together in a single component. The
main imperative is to allow all nodes to reach all other nodes in the
most efficient and high-throughput way possible. Thus you need
to interrogate each node and ask them what are the most efficient
paths from their perspective. This cannot be done repurposing
measures such as edge betweenness – whose objective is also telling
us how structurally important an edge is (Section 14.2) – because
these measures adopt a “global” point of view: they are the salient
connections for the network as a whole, but they might leave some
nodes poorly served.
To build an HSS we loop over the nodes and we build their short-
est path tree: a tree originating from a node, touching all other nodes
in the minimum number of hops possible and maximum amount of
edge weight possible. In practice we start exploring the graph with
a BFS and note down the total edge weight of each path. When we
reach a node that we already visited we consider the edge weights of
the two paths and the one with the highest one wins.
Note that we have the constraint of the structure originating from
a node to be a tree. Thus it cannot contain a triangle. Consider Figure
