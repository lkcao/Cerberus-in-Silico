# II Graph Representations > Matrices > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 130-131. Cite as [Atlas/065_summary.md p.N].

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

<!-- p.131 -->
matrices
131
2. Special graph types will have special adjacency matrices. A di-
rected graph has an asymmetric adjacency, a bipartite graph has
a non-square one, and multilayer graphs have tensors and supra
adjacencies.
3. The stochastic adjacency matrix is a row-normalized (or column-
normalized depending on the convention) adjacency matrix,
whose rows (or columns) sum to one. It describes transition proba-
bilities from one node to another.
4. The incidence matrix is a |V| × |E| matrix telling you if a given
node is connected to a given edge.
5. The degree matrix D is a matrix having the degree of the node in
the main diagonal and zero everywhere else. If you subtract the
adjacency matrix from the degree matrix you obtain the graph
Laplacian, which is widely used in many network applications.
6. For directed networks, there are two Laplacians depending on
whether you use the in- or out-degree for the diagonal. For signed
networks, you can have two alternative Laplacians: signed and
unsigned.
8.6
Exercises
1. Calculate the adjacency matrix, the stochastic adjacency ma-
trix, and the graph Laplacian for the network in http://www.
networkatlas.eu/exercises/8/1/data.txt.
2. Given the bipartite network in http://www.networkatlas.eu/
exercises/8/2/data.txt, calculate the stochastic adjacency matrix
of its projection. Project along the axis of size 248. (Note: don’t
ignore the weights)
3. Calculate the eigenvalues and the right and left eigenvectors of the
stochastic adjacency of the network at http://www.networkatlas.
eu/exercises/8/2/data.txt, using the same procedure applied
in the previous exercise. Make sure to sort the eigenvalues in
descending order (and sort the eigenvectors accordingly). Only
take the real part of eigenvalues and eigenvectors, ignoring the
imaginary part.
4. Generate the indegree and outdegree Laplacians of the directed
graph at http://www.networkatlas.eu/exercises/8/4/data.
txt. Calculate their eigenvalues as well as the eigenvalue of the
undirected version of the graph.
