# I Background Knowledge > Linear Algebra > Matrices

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 73-78. Cite as [Atlas/037_matrices.md p.N].

<!-- p.73 -->
linear algebra
73
For the multiplication, for now we’re only going to deal with the
case of multiplying a number to a vector. As you can guess from the
sum example, this means to multiply all the elements of the vector
with that number: 2v = [2v1, 2v2]. Visually, that means we extend
the vector by that factor – as you can see in Figure 5.4. De facto, that
means stretching the arrow’s length while remaining on the same
line – we have to flip the direction if we’re multiplying by a negative
number.
[2, 1]
1.5 * [2, 1]
[1, 4]
[1, 4]
-1 * [1, 4]
Figure 5.4: Two examples of
vector multiplications by a
number (scalar). The light color
version is the original vector,
and the darker version is the
result of the multiplication (the
scaling).
Multiplying by 2 means to end up with an arrow twice as long.
Multiplying by a negative number means to reverse the direction be-
fore doing the stretching. And since stretching means to change the
length of the arrow – i.e. to “scale” it – that’s the reason sometimes
one will refer to numbers as “scalars”.
5.2
Matrices
Basic Properties and Operations
If vectors are lists of numbers, matrices are lists of lists of numbers.
While you can write a vector as [4, 1, 7], for a matrix you need to do
something slightly more complicated:
 
0
4
5
1
!
.
Like vectors, matrices too have dimensions. The matrix above has
two rows and two columns, so we say it is a 2 × 2 matrix. Since the
number of rows and columns is the same, the matrix looks like a
square and so we call it a square matrix. But nothing stops matrices
from having a different number of rows and columns. For instance, a
3 × 2 matrix is a non-square (rectangular) matrix, a totally valid object.
Notation wise, Mij means to look at the value in the cell at the ith
row and the jth column.

<!-- p.74 -->
74
the atlas for the aspiring network scientist
Before getting into what matrices are and what they are for, I want
to list a few important things about matrices. First, square matrices
have a diagonal, which goes from the top left element down to the
bottom right. Second, there’s the concept of symmetry. A square
matrix is symmetric if you can mirror it along the diagonal and you
get the same matrix. Mathematically, this means that is is always the
case that Mij = Mji.
Note how non-square matrices do not have a diagonal and cannot
be symmetric. Transposing a matrix M means that all Mij values
become Mji and viceversa. In this book, for convention, MT will
be the transpose of M. Figure 5.5 shows the case of a squared non
symmetric matrix transpose. In practice, transposing is like placing a
mirror on the diagonal.
(a) M
(b) MT
Figure 5.5: A matrix and its
transpose. Note how the (i, j)
entries of M equal to one trans-
posed to the (j, i) entries of MT,
for instance (1, 3) to (3, 1).
If your matrix is squared and symmetric transposing has no effect:
MT = M. However, for non symmetric matrices, MT̸ = M. Moreover,
for non square matrices, transposing an n × m matrix results into an
m × n one, the dimensions flip.
Vector-Matrix Multiplication
To keep our spatial interpretation of linear algebra, in the case of
matrices we need to jump right to the multiplication of a matrix
with a vector. If you have matrix M and vector v, then Mv = w:
multiplying vector v with matrix M results a new vector w. The new
vector w will have different coordinates from v – with few interesting
and useful exceptions we’ll get to later. In practice, M is moving v so
that it ends up in w. Alternatively, you can say that M is changing
the coordinate system of v: w is still the same as v, but in a different
coordinate system.
So far this isn’t helping much, it’s still pretty abstract. What does
the matrix I showed you before really means? Each column of the
matrix tells you how to change each coordinate in isolation. This
is the same as stretching a vector that is equal to one in that given
dimension, and zero everywhere else. So, since the first column of
the matrix is [0, 5] then we know that the unit vector [1, 0] will end up

<!-- p.75 -->
linear algebra
75
[0, 1]
[4, 1]
[0, 5]
[1, 0]
Figure 5.6: A visualization of a
matrix. The light color vectors
are the original unit vectors,
and their darker version is
the result of the coordinate
transformation applied by the
matrix.
in [0, 5]. The second column tells you that the second unit vector [0, 1]
will end up in [4, 1]. Figure 5.6 shows you this transformation.
Once you know this, you know how to move any two vectors,
because any vector is a combination of these two unit vectors. To
know where any arbitrary vector v = [v1, v2] ends – to calculate w
–, you need to look at the matrix first by rows: the first row tells you
the contribution of the matrix to the first entry of w. Then you look
at columns: the first column tells you the effect of v1, the second
of v2, and so on. To sum up in general terms, Mv = w means that
w1 = M1,1v1 + M1,2v2 and w2 = M2,1v1 + M2,2v2. You can see an
example in Figure 5.7.
4
2
3
12
13
1
0
5
A matrix's column
operates on a given
entry of the input
A matrix's row
produces a given
entry of the output
v
w
M
Mv = w:
Figure 5.7: A example of vector-
matrix multiplication. Each
entry of the result vector de-
pends on the corresponding
row of the matrix. Each entry
of the input vector is handled
by the corresponding column of
the matrix.
It’s important to remember that M cannot change the coordinate
system in any arbitrary way. We’re still in linear algebra, so M can
only change coordinates linearly. That is, if you have a line in a
coordinate system, after applying M that is still going to be a line –
maybe longer or shorter, maybe pointing in another direction, but it
won’t curve. We also want to maintain the origin – in the case of 2D
space [0, 0] – in its place.
You might be wondering what happens when we use a non-square
matrix to perform the transformation. What does it mean to multiply
[1, 0] to a 3 × 2 matrix? Well, you just learned that the first column of

<!-- p.76 -->
76
the atlas for the aspiring network scientist
the matrix gives you the coordinates of where [1, 0] lands. If a matrix
is 3 × 2, it means that [1, 0] will land on a 3D space, because it will
have three coordinates. So non-square matrices allow you to move
between spaces with a different number of dimensions.
In our Mv = w, besides w1 and w2, we also have w3 = M3,1v1 +
M3,2v2. More generally: wi =
n
∑
k=1
Mikvk. This formula sneakily tells
you one important thing: you cannot multiply any vector-matrix
combination. The matrix must have the same number of columns as
the number of entries in the vector. Otherwise you either have some
entries of v you can’t transform, or portions of M doing nothing.
In general, multiplying a d dimensional vector with a n × d matrix
will result in an n dimensional vector. Figure 5.8 shows you this
operation, and highlights how this coordinate change moves to a
completely new 2D space from the original 3D one.
[0, 1, 0]
[1, 0, 0]
[0, 0, 1]
[0, 1]
[2, 2]
[-1, 0]
Figure 5.8: A visualization of a
non-square matrix. Each unit
vector in the 3D space gets
mapped to a new coordinate
system in a 2D space.
Possibly the most useful matrix for this book is the identity matrix,
which we call I. This is defined as a matrix that has ones on its main
diagonal – the one going from top left to bottom right, and zero
everywhere else:






1
0
. . .
0
0
1
. . .
0
...
...
...
...
0
0
. . .
1






.
Can you guess what it does? Each column in this matrix is exactly
the unit vector for that specific dimension. Since it tells you what the
unit vector becomes after the transformation, what this means is that
the unit vector will not change. If it does not change, nothing will!
The identity matrix will preserve the coordinate system exactly as it
is. Mathematically, for any v: Iv = v.
Matrix Multiplication
It is often the case that you might want to multiply two matrices
together, rather than a matrix and a vector. It’s worth explaining
what that operation means intuitively, because that will make it easy
to understand why we achieve it the way we do.

<!-- p.77 -->
linear algebra
77
If a matrix is a change in the coordinate system, the multiplication
of two matrices A and B is the effect of making first the A transfor-
mation and then transform the result with B. The concatenation – or
composition – of these two transformations is by itself another trans-
formation, so it must be a matrix too, C. So, matrix multiplication is
an operation that produces a matrix C from two matrices A and B.
Figure 5.9 shows an example. The first coordinate change moves [1, 0]
to 1[1, 2] + 0[2, −1] = [1, 2], then the second change moves [1, 2] to
1[2, 0] + 2[1, 1] = [4, 2], so [4, 2] must be the first column of the result.
[0, 1]
[2, -1]
[3, -1]
[1, 2]
[4, 2]
[1, 0]
Figure 5.9: A visualization of a
matrix multiplication. The light-
est color vectors are the original
unit vectors. The midway dark
version is the application of
the first coordinate change,
the darkest vectors apply the
second coordinate change on
top of that.
With formal notation, what we’re saying here is that first we
transform v with A as Av. Then we transform that result with B:
BAv. That must equal Cv. So it is saying: BAv = Cv. And, at that
point, you can simplify as BA = C, since this will work for any v.
Note how we read this right to left: BA means applying A and then
applying B to the result. In most cases, BA̸ = AB.
The advantage of thinking of this in terms of concatenation of
transformations is that it immediately reduces it to the case of multi-
plying a vector to a matrix, since it’s the same thing. The first column
of A tells you where [1, 0] lands, then the first column of B tells you
where that results lands in turn. If you expand this mathematically,
you get that each Cij entry of C is equal to the sum of the products
of all entries in the ith row of A and the jth column of B. Formally:
Cij =
m
∑
k=1
AikBkj.
Just like in the case of vector-matrix multiplication, you also can-
not multiply any two matrices together. A and B must have one
dimension of equal size. So a n × m matrix can be multiplied by a
m × x matrix to generate a n × x matrix. In this case, the common di-
mension “disappears”. Figure 5.10 shows a graphical representation
of the algorithm to multiply two non-square matrices – which also

<!-- p.78 -->
78
the atlas for the aspiring network scientist
9
12
15
19
26
33
29
40
51
39
54
69
1
2
3
4
5
6
1
2
3
4
5
6
7
8
Figure 5.10: An example of
matrix multiplication. Each cell
is the result of the combination
of the rows/columns of the
corresponding color, whose
element-wise products are
summed. So the red cell equals
to 9 because it is the sum of
1 × 1 (the product of the first el-
ements) plus 2 × 4 (the product
of the second elements).
generalizes to multiplying square matrices.
5.3
Tensors
Finally, we get to the concept of tensor. The tensor is the general-
ization of vectors and matrices. Here we clash a bit in terminology,
because we already defined what a dimension is in linear algebra:
the number of entries in a vector. Abusing terminology a bit, we
can use the term “dimension” to mean another thing. You can think
of vectors – with any number of entries – as one-dimensional lists
of numbers, because they look like a line: [1, 3, 6, 3, 8, 2, . . . ]. On the
other hand, matrices look like two-dimensional rectangles:






1
3
4
. . .
3
8
5
4
. . .
9
...
...
...
...
...
1
2
7
. . .
8






.
The tensor generalizes this intuition. A vector is a one dimensional
tensor, it only needs one index to identify its entries vi. A matrix is a
two dimensional tensor, needing two indices for its entries Mij. Then
you can have three dimensional tensors, with three indices like Tijk,
four dimensional with four indices (Tijkz) and so on. In fact, you can
also generalize in a different direction. To indicate a number, you
need no index. So a number is a zero dimensional tensor.
This latter generalization also shows you how much it makes sense
to make vector sums the way I explained in Section 5.1. The normal
sum you’re used to is defined the same way, for zero dimensional
tensors. When we say 2 + 3 = 5, what we mean is that we first move
to the end of the first zero dimensional tensor to go from 0 to 2, then
