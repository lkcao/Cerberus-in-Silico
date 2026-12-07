# II Graph Representations > Matrices > Incidence

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 127-128. Cite as [Atlas/063_incidence.md p.N].

<!-- p.127 -->
matrices
127
late and extremely easy to incorporate in your code. Moreover, if you
use sparse matrix representations you can also be memory efficient,
meaning you can go big with your matrices!
Coming back to eigenvalues and eigenvectors (Section 5.5), the
largest eigenvalue of a stochastic adjacency matrix is always equal
to one – we also call it the “leading” eigenvalue, or λ1. This takes a
special value: any stochastic adjacency matrix you can come up with
will always have λ1 = 1. No eigenvalue will ever be greater.
As we saw in Figure 5.13, each eigenvalue has a corresponding
eigenvector. We call the eigenvector associated to the largest eigen-
value the “largest” or “leading” eigenvector, for convenience. The
point of looking at eigenvectors is that there is a relationship between
the v-th entry in the i-th eigenvector of an adjacency matrix and node
v’s relationship with the entire graph.
For instance, the multiplicity of the largest eigenvalue of the
stochastic adjacency matrix is important. It can happen that second
largest eigenvalue λ2 of A could be equal to the first. And, actually,
also the third, fourth, fifth, ... could be equal to the first. This is
related to the first application of linear algebra to network analysis,
which we will fully appreciate when it will be time to discuss about
connected components (Section 10.4).
8.3
Incidence
In general, an incidence matrix is a matrix telling you what are the
relations between two classes of objects. For instance, you can have
an incidence matrix telling you for which company a person works.
Since the two classes might have a different number of members,
incidence matrices are not necessarily square. In fact, you could
say that the adjacency matrix of a bipartite network is an incidence
matrix.
However, when performing network analysis, there is one type
of incidence matrix that is widely used, and thus “owns” this term.
The vast majority of times, if you read a paper talking about the
“incidence matrix”, you’ll see the same object: a matrix that has nodes
on the rows, edges on the columns, and it has an entry equal to one
if the node and the edge are connected to each other. Figure 8.10(b)
shows the incidence matrix of the graph at Figure 8.10(a).
Incidence matrices have interesting properties, some more trivial
than others. For instance, you know that, in the incidence matrix of
a simple graph, each column sums to two because each edge only
connects two nodes. Only in the incidence matrix of a hypergraph a
column can sum to a number larger than 2. You can use the incidence
matrix to construct other special matrix representations. For instance,

<!-- p.128 -->
128
the atlas for the aspiring network scientist
2
1
3
4
5
6
7
1
2
3
5
4
(a)
(b)
Figure 8.10: (a) A graph with
nodes and edges labeled with
their ids. (b) The incidence
matrix of (a), with nodes on the
rows and edges on the columns.
you can construct the adjacency matrix of the line graph of G by
calculating BTB −2I, assuming that B is the incidence matrix, and I is
a |E| × |E| identity matrix.
An incidence matrix can also be oriented. In an oriented incidence
matrix, the columns sum to zero. For every edge, one of the two non
zero entries – the nodes to which it is attached – is equal to 1 and the
other is equal to −1. It doesn’t really matter which of the two you
pick, as long as you make sure all columns sum to zero. If B is an
oriented incidence matrix, you can use it to construct the Laplacian as
BBT. The Laplacian is a super cool matrix and I’ll focus on it now.
8.4
Laplacian
Basic Laplacian
The stochastic adjacency matrix is nice, but the real superstar when
it comes to matrix representations of networks is the Laplacian. To
know what that is, we need to introduce the concept of Degree ma-
trix D – which is a very simple animal. It is what we call a “diagonal”
matrix. A diagonal matrix is a matrix whose nonzero values are ex-
clusively on the main diagonal. The other off-diagonal entries in the
matrix are equal to zero. In D the diagonal entries are the degrees of
the corresponding nodes. Figure 8.11 shows an example of a degree
matrix.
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
Figure 8.11: The degree matrix
(a) of the sample graph (b).
The Laplacian version of the adjacency matrix – which we call L –
is the result of a simple operation: L = D −A. In practice, we take
the degree matrix D and we subtract A from it. L is a matrix that has
the node degree in the diagonal, −1 for each entry corresponding to
