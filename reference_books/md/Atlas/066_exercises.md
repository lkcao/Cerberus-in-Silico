# II Graph Representations > Matrices > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 131-133. Cite as [Atlas/066_exercises.md p.N].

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

<!-- p.132 -->
132
the atlas for the aspiring network scientist
5. Generate the signed and unsigned Laplacians of the signed graph
at http://www.networkatlas.eu/exercises/8/5/data.txt – the
third column contains the sign. Calculate their eigenvalues as well
as the eigenvalue of the version of the graph ignoring edge signs.

<!-- p.133 -->
Part III
Simple Properties
