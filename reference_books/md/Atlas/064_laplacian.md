# II Graph Representations > Matrices > Laplacian

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 128-130. Cite as [Atlas/064_laplacian.md p.N].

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

<!-- p.129 -->
matrices
129
2 Gustav Kirchhoff. Ueber die auflösung
der gleichungen, auf welche man
bei der untersuchung der linearen
vertheilung galvanischer ströme geführt
wird. Annalen der Physik, 148(12):497–508,
1847
an edge in the network, and zero everywhere else. Figure 8.12 depicts
the operation. Why is this matrix interesting? It was originally devel-
oped to represent something very physical: it captures the relation
between voltages and currents between resistors2 – represented by
the edges of the graph.
However, you don’t need to care about electric circuits to find
a use for the Laplacian. L has a number properties that are useful
in general, regardless of what your graph represents. Some of the
most obvious ones are that, since it has the degree of the node on the
diagonal and −1 for each of the node’s connection, the sums of all
rows and columns are equal to zero.
(a) D
(b) A
(c) L
Figure 8.12: The operation pro-
ducing the Laplacian matrix L
(c), subtracting the adjacency
matrix A (b) from the degree
matrix D (a).
The Laplacian of a connected undirected graph is part of the
positive semi-definite club (Section 5.4), which will come in handy in
Section 47.2.
Just like for A, we are also interested in the eigenvectors of L.
We need to make some adjustments, though. Instead of looking at
the largest eigenvalues, we focus on the smallest ones – meaning
that now we use λ1 to refer to the smallest eigenvalue. This takes a
special value like for A but, for L, λ1 = 0. Besides doing some of the
same things you can do with the eigenvector of the adjacency matrix,
the Laplacian has a few more tricks up its sleeve. For instance, one
can use it to solve the normalized cut problem, which is useful for
community discovery and we will discuss it in detail in Section 11.5.
Another connection between stochastic and Laplacian matrices
is on multiplicity. The multiplicity of the smallest eigenvalue of
the Laplacian plays the exact same role as the one of the largest
eigenvalue of the stochastic matrix – a role that you will appreciate in
Section 10.4 when we will study connected components.
We will see what makes the Laplacian so important in Chapter
11, when I’ll show you how many things you can do with its quasi-
mystical properties.
Special Laplacians
The way the Laplacian is built makes it non trivial how to generalize
it for different types of networks. Here I focus on two cases: directed
and signed graphs.

<!-- p.130 -->
130
the atlas for the aspiring network scientist
3 Yu Tian and Renaud Lambiotte.
Spreading and structural balance on
signed networks. SIAM Journal on
Applied Dynamical Systems, 23(1):50–80,
2024
4 Guodong Shi, Claudio Altafini, and
John S Baras. Dynamics over signed
networks. SIAM Review, 61(2):229–257,
2019
For directed networks the problem comes from the fact that we
have to put the degrees of the nodes in the diagonal. However, in
a directed networks, Chapter 9 will teach you that nodes have two
degrees: the number of arrow heads pointing to the node (indegree)
and the number of arrow tails coming out of the node (outdegree).
Which one do we pick? In principle, we could pick either, creating
two Laplacians: the outdegree Laplacian (Figure 8.13(a)) or the
indegree Laplacian (Figure 8.13(b)).
(a) Indegree Laplacian
(b) Outdegree Laplacian
Figure 8.13: The two Lapacians
for the directed graph in Figure
8.2.
However, this deceptively simple operation will make you lose
some nice properties the Laplacian has. For instance, the Laplacian
normally has real-valued eigenvalues. Unfortunately, as soon as
you add a single directed link to the graph, the eigenvalues become
complex, i.e. they contain a i = √−1 portion. Oops.
Signed networks are a special case of multilayer networks I intro-
duced in Section 7.2. Also in this case you need to take some care,
because you can’t simply sum the adjacency matrix to make the de-
gree matrix D. You need to sum the absolute value of A to make D.
If you do so, you get the signed Laplacian3 – which I show in Figure
8.14(b). You can also make an unsigned Laplacian – Figure 8.14(c)
– by ignoring this issue and summing positive and negative values
alike4. However, that means you might end up with a zero entry on
the diagonal.
The eigenvectors of the signed Laplacian are as cool as the ones of
the regular one, and you’ll briefly encounter them in Chapter 24.
8.5
Summary
1. You can represent a graph with an adjacency matrix. The matrix
has a row/column per node, and cells are equal to one if the two
nodes are connected, zero otherwise.
5
4
1
2
6
3
(a)
(b)
(c)
Figure 8.14: (a) A signed graph,
with positive edges in green
and negative edges in red, and
its two Laplacians. (b) The
signed Laplacian of (a). (c) The
unsigned Laplacian of (a)
