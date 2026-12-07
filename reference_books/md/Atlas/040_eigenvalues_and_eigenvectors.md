# I Background Knowledge > Linear Algebra > Eigenvalues and Eigenvectors

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 82-83. Cite as [Atlas/040_eigenvalues_and_eigenvectors.md p.N].

<!-- p.82 -->
82
the atlas for the aspiring network scientist
special distance in a non-Euclidean space! (Admittedly, this excites
me much more than it should)
This is the exact thing that you do, for instance, when calculating
a Mahalanobis distance – which is a smart Euclidean that takes
into account the correlation between the vectors, see Section 47.1.
The Mahalanobis distance is ((p −q)Tcov(p, q)−1(p −q))1/2, where
cov(p, q)−1 is the inverse of the covariance matrix between p and q.
The covariance matrix is a matrix whose element in the i, j position
is the covariance (Section 3.4) between the i-th and j-th elements of p
and q. Surprise surprise, cov(p, q)−1 is positive semidefinite.
This will be immensely useful in Chapter 47 when I will show
how there are secret identity matrices hidden in many formulas that
can be replaced with matrices representing your network, to expand
many classical statistical measures into network statistical measures.
It’ll be uber cool, I pinky promise!
5.5
Eigenvalues and Eigenvectors
Two absolutely key concepts for network science are eigenvalues and
eigenvectors. They are used almost everywhere in network science,
so we need to define them here. Consider Figure 5.13. Given a vector
v, we learned we can apply an arbitrary matrix transformation M to
it – as long as it has the correct dimensions. We then obtain a new
vector w = Mv. Any transformation M has special vectors: M scales
these special vectors without altering their directions. In practice, the
transformation M simply multiplies the elements of such vectors by
the same scalar λ: w = Mv = λv. We have a name for this: v is M’s
eigenvector and λ is its associated eigenvalue. Mathematically, we
represent this relation as Mv = λv.
(x’, y’)
(λx, λy)
(x, y)
w'=A'v
v
w=Av=λv
Figure 5.13: A graphical depic-
tion of an eigenvector.
The formula we just introduced is the one for right eigenvectors,
because the vector multiplies the matrix from the right. If M is square,
there are also left eigenvectors, which multiply the matrix from the left:
vM = vλ. Right and left eigenvectors are different, have different

<!-- p.83 -->
linear algebra
83
values, but their corresponding eigenvalues are the same. From now
on, when I mention eigenvectors, I refer to the right eigenvectors.
Right eigenvectors are the default, and when I refer to left eigenvectors
I will explicitly acknowledge it.
A square matrix with n rows and columns also has n eigenvalues.
By convention, we sort eigenvalues by their value, sometimes in
increasing order, sometimes in decreasing order, depending on the
application.
A key term you need to keep in mind is “multiplicity”. The mul-
tiplicity of an eigenvalue is the number of eigenvectors to which it is
associated. If you have an n × n matrix, but only d < n distinct eigen-
values, some eigenvalues are associated to more than one eigenvector.
Thus their multiplicity is higher than one.
5.6
Matrix Factorization
In some cases, you might want to express a matrix as the result of
the multiplication of other matrices. This can be useful because the
matrices you use to reconstruct your observed matrix might be made
of pieces you can more easily interpret. We call this decomposition
of a matrix “factorization”, because we divide the matrix into its
“factors”, its building blocks. There are countless ways to factorize
a matrix. Here we examine only the ones that you’re most likely to
encounter in network analysis. I divide them in two classes: the ones
operating on regular bi-dimensional matrices, and the ones which
work on scary and confusing multidimensional matrices (i.e. tensors).
Matrix Decomposition
One of the easiest ways to perform matrix factorization is what
we call “eigendecomposition”. A square matrix M can always be
decomposed as M = ΦΛΦ−1. Rather than being the left and right
eyes of a really pissed frowny face, Φ is the matrix we obtain piling
all eigenvectors next to each other, and Λ is a diagonal matrix with
the eigenvalues on its main diagonal and zeros everywhere else:
Λ =




λ0
. . .
0
0
...
0
0
. . .
λn.




We are mostly interested in eigendecomposition as the special
case of the more general Singular Value Decomposition (SVD) –
which can be applied to any matrix, even non-square ones. In SVD,
we simply replace Φ and Λ with generic matrices. In other words,
we say that we can reconstruct M with the following operation:
