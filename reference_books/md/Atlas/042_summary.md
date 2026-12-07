# I Background Knowledge > Linear Algebra > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 88-89. Cite as [Atlas/042_summary.md p.N].

<!-- p.88 -->
88
the atlas for the aspiring network scientist
keep our simplified case of a 3D tensor representing an adjacency
matrix, mathematically speaking the Tucker factorization does:
T ∼T × X × Y × Z.
Here, T is the core tensor, whose dimensions are smaller than T’s.
X, Y, and Z are matrices which have one dimension in common with
T and the other in common with T – so that the matrix multiplica-
tion of them with T reconstructs a tensor with T’s dimensions.
m
m
~
n
Figure 5.18: A schema of Tucker
decomposition.
Again, for the visual thinkers, Figure 5.18 might come in handy.
In Tucker decomposition you have the freedom to choose the di-
mensions of the core tensor T . Smaller cores tend to be more inter-
pretable, because they defer most of the heavy lifting to X, Y, and Z.
However, they also tend to make the decomposition less precise in
reconstructing T.
5.7
Summary
1. Vectors are lists of numbers, which specify the coordinates of
a point in space. The number of entries in the list tells you the
number of dimensions of its space. The length of a vector is its
Euclidean distance to the origin.
2. Summing two vectors means to go to the point of the first vector
and then move according to the coordinates of the second vector,
but starting from where you landed rather than from the origin.
So the result is another vector.
3. Matrices are coordinate transformations: multiplying a vector to
a matrix means to find the coordinates of the vector in the new
space transformed by the matrix. Multiplying two matrices gives
another matrix, which performs both transformations one after the
other.
4. Transposing means mirroring the matrix on its main diagonal. It
can be used to flip the direction of edges in a directed network,

<!-- p.89 -->
linear algebra
89
or looking at two different modes of connections in a bipartite
network.
5. A matrix’s eigenvector is a vector that gets stretched by a factor
(the eigenvalue) but does not change direction when multiplied by
that matrix.
6. In Principal Component Analysis, we deconstruct a matrix in its
“principal components”: uncorrelated vectors that express most of
the variation in the (correlated) values of the matrix. If no value
in these vectors can be negative, we call it “Non-Negative Matrix
Factorization”.
7. Tensor decomposition is an operation expressing a multidimen-
sional matrix as the result of the sum/product or other, simpler,
tensors.
5.8
Exercises
1. What is the length of the vector you obtain by summing [0, 4] to
[5, 1]?
2. Suppose:
A =
 
1
0
0
2
!
B =
 
3
0
0
−1
!
Are these two transformations commutative? Does applying A
first and B second lead to the same transformation as applying B
first and A second?
3. Calculate the eigenvalues and the right and left eigenvectors of
the matrix from http://www.networkatlas.eu/exercises/5/3/
data.txt. Make sure to sort the eigenvalues in descending order
(and sort the eigenvectors accordingly). Only take the real part of
eigenvalues and eigenvectors, ignoring the imaginary part.
4. Perform the eigendecompositions of the matrices from exercise 2,
showing that you can reconstruct the originals from their eigenval-
ues and eigenvectors.
