# I Background Knowledge > Linear Algebra > Matrix Factorization

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 83-88. Cite as [Atlas/041_matrix_factorization.md p.N].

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

<!-- p.84 -->
84
the atlas for the aspiring network scientist
M = Q1ΣQT
2 . Like Λ, also Σ is a diagonal matrix. The difference is
that Σ contains the singular values of M, rather than its eigenvalues.
While there is only one valid Σ to solve this equation – that is why
it is called “singular” – there could be multiple Q1 and Q2 matrices
that you could plug in, as long as they’re both unitary matrices. A
unitary matrix Q is a matrix whose transpose is also its inverse:
QQ−1 = I = QQT, with I being the identity matrix. SVD is especially
useful for estimating node distances on networks (Section 47.2).
Along with eigendecomposition, the two most common and useful
matrix decomposition tools are the Principal Component Analysis
(PCA) and the Non-Negative Matrix Factorization (NMF).
To understand PCA, suppose that your matrix is just a set of
observations and variables. Each row of the matrix is an observation
and each column is a variable. PCA, like NMF, is used to summarize
this matrix of data. If two columns/variables are correlated it means
they contain redundant information. Thus, you’re after a way to
describe your data in such a way that each variable has no redundant
information.
Figure 5.14 shows an example: each row is a day and each col-
umn is some measurement taken in that day – the temperature,
wind speed, the millimeters of rain/snow that fell that day, etc. You
might expect that some of these variables might be correlated. For
instance, it is very difficult to have a single millimeter of snow if
the temperature is above a certain value. Rather than describing a
day by all variables, you want to describe it by its similarity with an
“archetypal” day: is this a snow day or a rain day?
Day
Temp (°C)
Wind (km/h)
Sunlight (%)
Rain (mm)
Snow (mm)
1
27
10
80
2
0
2
26
1.2
95
1
0
3
32
7.6
100
0
0
4
12
2.3
12
20
0
5
14
3.8
8
25
0
6
6
0.2
24
40
1
7
4
0.1
2
8
30
8
2
0.9
4
1
40
9
−1
1.1
4
0
80
Figure 5.14: A table recording
in a matrix the characteristics of
some days.
This is the aim of PCA. Let’s repeat the previous paragraph math-
ematically: you want to transform your correlated vectors in a set of
uncorrelated, or orthogonal, vectors which we call “principal compo-
nents”. Each component is a vector that explains the largest possible
amount of variance (Section 3.4) in your data, under the condition
of being orthogonal with all the other components. You can have as
many components as you have variables, but usually you want much

<!-- p.85 -->
linear algebra
85
fewer – for instance two, so you can plot the data. That is because
the first component explains the most variance in the system, the
second a bit less, and so on, until the last few components which are
practically random. Thus you want to stop collecting components
after you’ve taken the first n, setting n to your delight. In Figure 5.15,
I collect the first two – they’re there for illustrative purposes so don’t
be shocked if you realize they’re not really orthogonal.
Day
PC1
PC2
1
0.2
−0.05
2
−0.05
0.1
3
−0.1
−0.1
4
2.6
−0.01
5
2.9
0
6
3.2
0.35
7
0.3
2.4
8
0.1
2.6
9
−0.05
2.8
Figure 5.15: The first two princi-
pal components of the matrix in
Figure 5.14.
PCA is extremely helpful when performing data clustering. Sup-
pose that we’re looking only at the first two principal components
of our matrix describing our days. We can make a two dimensional
scatter plot of the system, with one point per day. It might look like
Figure 5.16. This seems successful, because we can clearly see three
clusters: days dominated by the first component (in blue), days domi-
nated by the second component (in green), and days which have low
values in both (in red). When we look at the original data, we might
recognize that the first class of days had high rain precipitation, the
second high snow precipitation, and the third group was mostly
sunny days. In this sense, PCA aided us in finding our archetypal
days: the first component describes the archetypal rainy day, while
the second component describes the archetypal snowy day.
PCA has no restrictions in the way it builds the principal compo-
1st Comp
2nd Comp
1
2
3
4
5
6
7
8
9
Figure 5.16: A scatter plot with
the first principal component
of the matrix in Figure 5.14
on the x axis and the second
component on the y axis.

<!-- p.86 -->
86
the atlas for the aspiring network scientist
6 Tamara G Kolda and Brett W Bader.
Tensor decompositions and applications.
SIAM review, 51(3):455–500, 2009
7 Lieven De Lathauwer, Bart De Moor,
and Joos Vandewalle. A multilinear sin-
gular value decomposition. SIAM journal
on Matrix Analysis and Applications, 21
(4):1253–1278, 2000
8 Elina Robeva and Anna Seigal. Sin-
gular vectors of orthogonally decom-
posable tensors. Linear and Multilinear
Algebra, 65(12):2457–2471, 2017
nents, besides the fact that all these components must be orthogonal
with each other. This means that you might end up with compo-
nents with negative values, as we do in Figure 5.15. This might not
be ideal. What does it mean for a day to be a “negative rainy day”?
PCA is interpretable, but sometimes the intepretation can be a bit...
confusing.
Non-Negative Matrix Factorization solves this problem. With-
out going into technical details, NMF is PCA with the additional
constraint that no component can have a negative entry – hence
the “Non-Negative” part in the name. At a practical level, if there
were no negative entries in Figure 5.15, then the two components
in that figure could be results of NMF. This additional constraint
comes at the expense of some precision: PCA can fit the data better
because it does not restrict its output space. However, usually, NMF
components are more easy to interpret.
Given their links to data clustering, both PCA and NMF are exten-
sively used when looking for communities in your networks (Part
X).
Tensor Decomposition
Let’s assume you have a three dimensional tensor. You can think of a
tensor as a cuboid and a slice of it is a matrix. If you find it difficult
to picture this in your head, don’t worry: you’re not alone. That is
why many researchers put effort into finding ways to decompose
tensors in lower-dimensional representations that can sum up their
main properties. This process is generally known as “tensor decom-
position”.
Tensor decomposition is a general term encompassing many
techniques to express a tensor as a sequence of elementary operations
(addition, multiplication, etc) on other, simpler tensors. For instance,
you can represent a 3D tensor as a combination of three vectors, one
per dimension. Or as a matrix and a vector. You want to do this to
solve complex network analyses on multilayer networks – whatever
the hell this means, Section 8.1 will enlighten you – by taking the full
dimensionality into account at the same time, rather than performing
the analysis on each layer separately and then merge the results
somehow. Examples of applications of tensor decomposition range
from node ranking (Chapter 14), to link prediction (Part VII), to
community discovery (Part X).
I am going to mention very briefly only two of these techniques:
tensor rank decomposition and Tucker decomposition. You should
look elsewhere for a more complete treatment of the subject6. There
also exists a tensor SVD7,8, but it is relatively similar to a special case

<!-- p.87 -->
linear algebra
87
9 Frank L Hitchcock. The expression
of a tensor or a polyadic as a sum of
products. Journal of Mathematics and
Physics, 6(1-4):164–189, 1927
10 Richard A Harshman et al. Founda-
tions of the parafac procedure: Models
and conditions for an" explanatory"
multimodal factor analysis. 1970
11 J Douglas Carroll and Jih-Jie Chang.
Analysis of individual differences in
multidimensional scaling via an n-
way generalization of “eckart-young”
decomposition. Psychometrika, 35(3):
283–319, 1970
12 Joseph B Kruskal. Three-way arrays:
rank and uniqueness of trilinear
decompositions, with application to
arithmetic complexity and statistics.
Linear algebra and its applications, 18(2):
95–138, 1977
13 Ledyard R Tucker. Some mathematical
notes on three-mode factor analysis.
Psychometrika, 31(3):279–311, 1966
of Tucker decomposition, so I will not cover it.
Tensor rank decomposition is the oldest of the two9 and has
historically been referred to as PARAFAC10 or CANDECOMP11.
Let’s say you have your nice 3D tensor T. This is a three dimensional
matrix of dimensions n × n × m – for simplicity here we assume that
the slices of the tensor are square matrices, thus two dimensions are
the same, however the method also works if all three dimensions are
different. Tensor rank decomposition tells you that there is a way to
decompose T as the following combination:
T ∼∑
k
λkak ⊗bk ⊗ck.
Here, T = a ⊗b ⊗c →Tijk = aibjck which means that ⊗represents
the outer product. a and b are vectors of length n and c is a vector of
length m. Finally, λk is just a scaling factor that tells us how much to
count the kth element of the sum. The convention is to call λkak ⊗bk ⊗
ck a component, while the vectors are the factors.
~ 
+ 
+ … +
a1
b1
c1
a2
b2
c2
ak
bk
ck
m
m
n
Figure 5.17: A schema of tensor
rank decomposition.
If you find difficult to understand what’s going on by just looking
at the formula, take inspiration from Figure 5.17. What this operation
does is to find the right set of one-dimensional vectors a, b and c such
that, once they are scaled by factors λ, they can best represent the
full tensor T. At that point, you are working in a lower dimensional
space and all the rest of linear algebra starts making sense again.
How many components does this sum have? Or, in other words,
how big should k be to approximate T? That depends on the rank
of the tensor. Unfortunately, calculating the rank of a tensor isn’t as
easy as calculating the rank of a matrix. The rank of a matrix is the
number of columns (or rows) that are linearly independent from each
other. The definition is the same for a tensor but, in this case, there
is no straightforward algorithm to determine it12. What happens is
that, to find the rank of a tensor, you would literally apply the rank
decomposition with different k values and find the one that works
the best.
Tucker decomposition13 takes a different approach. It decomposes
our tensor T into a smaller core tensor and a set of matrices. If we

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
