# I Background Knowledge > Linear Algebra > Vector Products

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 79-82. Cite as [Atlas/039_vector_products.md p.N].

<!-- p.79 -->
linear algebra
79
we apply the movement from the second zero dimensional tensor 3 to
end up in the final zero dimensional tensor 5. Figure 5.11 shows you
exactly this.
[2]
[3]
[5]
Figure 5.11: An example of
sum for two zero dimensional
tensors.
Note that the dimension of the tensor has no relation with the
dimension of the space in which the tensor lives! A vector is a one
dimensional tensor, but can live in a 3D space, if it has three entries.
Vice versa, a 2D space can contain a three dimensional tensor, for
instance [[[1, 2], [2, 4]], [[3, 1], [2, 5]]] is an example of such a tensor.
Confusing, I know!
5.4
Vector Products
Dot Product
The fact that both vectors and matrices are tensors suggests a pro-
found thing: there is no qualitative distinction between a vector and
a matrix. This is indeed true, and one cool repercussion is that vec-
tors, just like matrices, are also coordinate shifts. That is because any
d dimensional vector is also a d × 1 rectangular matrix. So it can
play a role in the vector-matrix and matrix-matrix multiplications I
explained in Section 5.2.
This is the dot product. Let’s say you have two d dimensional
vectors: v and m. We can decide that m is actually a d × 1 matrix and
we use it to perform a vector-matrix multiplication with v. Since m is
a rectangular matrix, by now you know that it will transport you to a
space with a different number of dimensions. In this case, you’ll end
up with only one dimension. A one-dimensional vector is a number.
What this means in our spatial perspective is that you’re projecting
v onto the line defined by the direction pointed by m. This is because
you’re bringing v into the 1D space of m, which is a number line. You
will also have to stretch v’s projection proportionally to the length of
m, just like entries in a matrix M will stretch or squish the space if
they are different than 1. Figure 5.12 shows you how this looks like
spatially.
Note how in Figure 5.12 the red vector v lands on the fourth tick-
mark of the number line determined by the direction of vector m.

<!-- p.80 -->
80
the atlas for the aspiring network scientist
v = [3, 1]
m = [1.5, -0.5]
Figure 5.12: An example of dot
product. The blue dashed line
is the number line defined by
the dark blue vector m. The red
dashed line shows the projec-
tion of the dark red v vector
onto the number line.
In fact, the dot product of v = [3, 1] and m = [1.5, −0.5] is exactly
four, because it so happens that m does not stretch anything on this
number line – it is its unit vector. However, if we were to do the
dot product with another vector on that same number line – say
m′ = [3, −1] – we will have to do some stretching. In this case, since
m′ is twice as long as m, we will have to multiply the result of the
projection by two. In fact, the dot product between v and m′ is exactly
8.
Mathematically, you’re not doing anything differently than what
you already learned in vector-matrix multiplication, only that now
you have only one column to worry about. The dot product between
v and m is still w =
n
∑
k=1
mkvk, which as you can see is a single num-
ber.
Notation-wise, what you’re doing with the dot product is mTv. I
want to point out one thing that will be useful down the road. You
can dot product a vector with itself: vTv. This is normally known
as the “quadratic sum” because, if you expand this mathematically,
that’s what it is: vTv =
n
∑
k=1
v2
k. Looks familiar? It’s the same sum
to get the vector’s length. So another way to calculate v’s length
is
√
vTv. This actually generalizes to calculating the distance be-
tween two vectors: you simply need to take their difference and
put it into the same formula. So the distance between u and v is
p
(u −v)T(u −v). The difference between u and v is simply the vec-
tor sum of u to −1v, both things you know the definition of from
Section 5.1.
Outer Product
There’s another type of product that is useful in several part of this
book. It is the cousin of the dot product: the outer product. When we
decided to multiply two d × 1 vectors, we decided we were collapsing
the d dimension to get a 1 dimensional vector, a number. But that’s
not the only option. We could have instead collapsed the 1 dimension
and the result would be... can you guess it? A d × d matrix! In fact,
if we decide to collapse the 1 dimension, it actually doesn’t matter

<!-- p.81 -->
linear algebra
81
whether u and v have the same dimension. Any two vectors can have
an outer product. In this book I’ll write the outer product as u ⊗v.
Formally, this looks like:
u ⊗v = uvT =


u1
u2
u3
u4


h
v1
v2
v3
i
=





u1v1
u1v2
u1v3
u2v1
u2v2
u2v3
u3v1
u3v2
u3v3
u4v1
u4v2
u4v3




.
In practice, the outer product of two vectors u and v is a |u| × |v|
matrix, whose (i, j) entry is the multiplication of ui to vj.
Positive (Semi)Definite Matrices
Positive definiteness is an interesting property for a matrix which
will come in handy in Chapter 47, so it’s worthwhile to introduce it
here. Suppose you have a vector v of length m and a n × m matrix M.
It follows from the properties of matrix multiplication that you can
always multiply them – because a vector of length m is a m × 1 matrix.
Hopefully, you know what the result would be: a vector of length
n – remember: the common dimension “disappears”. For the very
same reason, you can always multiply a vector with the transpose
of itself. vTv is a legit operation, as we just saw when talking about
the dot product, and produces a number. If we put together what we
discovered in the previous two paragraphs: if M is a square matrix,
then vTMv is a scalar.
Now, some matrices M are special. For these special matrices,
it doesn’t matter what you put in v, as long as it is a vector of real
numbers: the result of vTMv is always going to be greater than
zero. We call these special matrices “positive definite”. Relaxing
the concept a bit, if vTMv ≥0 for any real number v, then M is
positive semi-definite – “semi” because we allow the result to be zero
sometimes.
The identity matrix I that I introduced a while ago is positive semi-
definite. This means that any vTIv is going to be zero or positive. In
fact, by properties of the identity matrix, vTIv = vTv: the identity ma-
trix does nothing, remember? So why did I mention this fact? Well,
we can expand our formula of the Euclidean distance between two
vectors as
p
(u −v)TI(u −v) without fear, because we know every-
thing checks out. This gave some people some ideas. All it matters
for a matrix to be a good fit in this formula and replace I is that they
have to be positive semi-definite. That’s because the formula is under
a square root and we don’t want negatives there. The consequence is
that any positive semi-definite matrix replacing I will also define a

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
