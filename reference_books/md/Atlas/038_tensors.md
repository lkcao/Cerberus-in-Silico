# I Background Knowledge > Linear Algebra > Tensors

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 78-79. Cite as [Atlas/038_tensors.md p.N].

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
