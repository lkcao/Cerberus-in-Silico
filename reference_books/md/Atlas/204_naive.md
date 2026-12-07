# VIII The Hairball > Network Backboning > Naive

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 382-385. Cite as [Atlas/204_naive.md p.N].

<!-- p.382 -->
382
the atlas for the aspiring network scientist
5 Michele Tumminello, Salvatore
Micciche, Fabrizio Lillo, Jyrki Piilo,
and Rosario N Mantegna. Statistically
validated networks in bipartite complex
systems. PloS one, 6(3):e17994, 2011
6 Riccardo Marcaccioli and Giacomo
Livan. A pólya urn approach to
information filtering in complex
networks. Nature Communications, 10(1):
745, 2019
7 Filippo Radicchi, José J Ramasco, and
Santo Fortunato. Information filtering
in complex weighted networks. Physical
Review E, 83(4):046101, 2011
backboning wants to do: in network backboning you do not merge
nodes and you want to keep as many as possible in your network.
The reason is that you want to let the strong connections emerge,
but you want to preserve all the entities in your data. If you remove
nodes from your network, you cannot describe them directly any
more in your analysis. In a nutshell, network backboning wants to
allow you to perform node- and global-level analyses, while graph
summarization only focuses on empowering meso-level analysis
(Part IX) where you lose sight of the single individual nodes. For this
reason, graph summarization has its own chapter (Chapter 46) in a
totally different part of this book.
There are several network backboning methods which aim to
tackle this problem. I’ll look at a few techniques divided in two
macro categories: structural approaches (naive thresholding, Doubly
Stochastic, High Salience Skeleton, convex network reduction), and
statistical ones (Disparity Filter, Noise Corrected). These are, to the
best of my knowledge, the most used and are the ones that I’m the
most familiar with. There are other backboning methods, many of
which are based on the same “urn extraction” procedure we’ll see in
depth when we talk about the noise-corrected backbone: for bipartite
networks5, using Polya urns6, and more. Another common approach
is to create a null version of the observed network and testing the
edge weights against such expectation7, in line with the disparity
filter we’ll see.
Note that finding the maximum spanning tree, planar maximally
filtered graphs, and the triangulated maximally filtered graphs could
also be considered a way to perform structural network backboning,
and they were covered in Section 13.4.
The vast majority of methods in this area of research work on
weighted networks. You could, in principle, apply some of them to
unweighted networks as well, but you might fall off the use cases
that were taken in consideration when developing such algorithms.
27.1
Naive
The reason not many network researchers mention the backboning
problem is because they usually apply a limited set of naive strate-
gies and do not recognize it as a problem in itself. In fact, there is
an easy naive solution that most researchers apply without a second
thought. If we have a weighted network and we want to keep the
“strongest connections”, we sort them in decreasing order of intensity.
We decide a threshold, a minimum strength we accept in the network.
Everything not meeting the threshold is discarded.
Figure 27.1 provides a vignette of this procedure. There are two

<!-- p.383 -->
network backboning
383
Threshold
Discarded
Figure 27.1: A vignette of the
naive thresholding procedure.
Each red bar is an edge in
the network. The bar’s width
is proportional to the edge’s
weight. Here, I sort all edges
in decreasing weight order. I
then establish a threshold and
discard everything to its right.
problems with the naive strategy.
Broad Weight Distributions
The first problem is that, in real world networks, edge weights dis-
tribute broadly in a fat-tail highly skewed fashion, much like the
degree (Section 9.3). Let’s take a quick look again at the edge weight
distribution we got using the simple projection in the previous chap-
ter for our Twitter network. I show the distribution again in Figure
27.2.
100
101
102
103
104
105
106
107
100
101
102
103
# Edges
Edge Weight
Figure 27.2: The distribution of
edge weights in the projected
Twitter network using the sim-
ple projection strategy. The plot
reports the number of edges
(y axis) with a given weight (x
axis).
In this network, 82% of the edges have weight equal to one. The
smallest possible hard threshold would remove 82% of the network,
without allowing for any nuance. Moreover, since we have a fat
tailed edge weight distribution, it is hard to motivate the choice
of a threshold. Such a highly skewed distribution lacks of a well-
defined average value and has undefined variance (Section 3.4).
You cannot motivate your threshold choice by saying that it is “x
standard deviations from the average” or anything resembling this
formulation.

<!-- p.384 -->
384
the atlas for the aspiring network scientist
Local Edge Weight Correlations
The second problem is that edge weights are usually correlated.
Nodes that connect strongly tend to connect strongly with everybody.
In our sample Twitter network, let’s consider a user u who only
had shared a single URL. If u connects to any v, there can be only
one possible edge weight in the simple projection: one. All edges
around u will have weight equal to one. On the other hand, if u had
shared thousands of URLs, it will likely connect to another user with
similar sharing patterns, because statistically speaking they have high
odds of sharing at least few of the same URLs, even if it happens by
chance. Thus many edges around u will have high weights.
 0
 1
 2
 3
 4
 5
 6
 7
 8
 9
100
101
102
Avg Neighbor Weight
Edge Weight
Figure 27.3: The average weight
of edges sharing a node with
a focus edge (y axis) against
the weight of the focus edge (x
axis). Thin lines show the stan-
dard deviation. One percent
sample of the Twitter network.
This is what I mean when I say that the weight of an edge is
correlated with the weights of the edges of the nodes it connects.
Figure 27.3 shows how this correlation looks like in the Twitter
network. The higher an edge weight, the higher on average the
weights of edges sharing a node with it. Here, the correlation is
∼0.69. The figure has the edge weights in log scale, since they are
broadly distributed. The correlation of the average neighbor weight
against the logarithm of the edge weight is ∼0.84.
This means that there are areas of the network with high edge
weights and areas with low weights. If we impose the same threshold
everywhere, some nodes will retain all their connections and others
will lose all of theirs, without making the structure any clearer. Fig-
ure 27.4 provides a vignette of this issue. In the figure, we completely
destroy the topological information in the rightmost clique, while at
the same time being unable to sparsify the leftmost clique.
An alternative “naive” strategy you could apply is to simply pick
the top n strongest connections for each node. This would not be
affected by the issues I mentioned. However, by applying it you’re
effectively determining the minimum degree of the network to be
n. This is a heinous crime against the God of power law degree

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
