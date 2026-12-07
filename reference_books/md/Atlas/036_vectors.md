# I Background Knowledge > Linear Algebra > Vectors

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 70-73. Cite as [Atlas/036_vectors.md p.N].

<!-- p.70 -->
1 Gilbert Strang. Introduction to linear
algebra. Wellesley-Cambridge Press
Wellesley, MA, 1993
2 Carl D Meyer. Matrix analysis and
applied linear algebra, volume 71. Siam,
2000
3 https://ocw.mit.edu/
courses/mathematics/
18-06-linear-algebra-spring-2010/
4 https://www.youtube.
com/playlist?list=
PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab
5
Linear Algebra
The final piece of groundwork we need to complete the foundations
of network science is linear algebra. You will learn in Chapter 8 that
there are many different ways to represent a network as a matrix.
Linear algebra is necessary to understand what sort of operations
you can perform on those matrices, and what they mean.
Normally, in chapter preambles I provide you some generic aca-
demic references that cover the topic as a whole, pointing out that
they are a much better and more complete resources than what I
write. While that’s certainly the case here as well1,2,3, I’d say that my
strongest recommendation by far does not come from academia, but
from Youtube. The linear algebra series from 3blue1brown4 is, quite
possibly, the best and most intuitive introduction to linear algebra
that I had the pleasure to consume.
5.1
Vectors
The reason why linear algebra is called linear algebra is because
it is a collection of algebraic techniques to solve systems of linear
equations. However, we’re not going to use this perspective, because
using a spatial perspective is more intuitive and closer to what we’re
actually going to do with linear algebra – which is to deal with
networks.
The starting point of linear algebra is the vector. A vector is a list
of numbers. So for instance [3, 1] is a vector. The number of entries in
the vector is the dimension of the space it lives in. The example I just
gave is a vector embedded in a two dimensional space, often we say
it is a 2D vector, although this habit will get us in a bit of terminology
trouble down the road. A three dimensional vector could be [4, 1, 7].
In the spatial interpretation of linear algebra, you can interpret these
numbers as coordinates in space. By convention, the origin of the
space, its central point, is a vector full of zeroes – so [0, 0] is the origin
of a two dimensional space. While the vector is a point in space,

<!-- p.71 -->
linear algebra
71
5 https://en.wikipedia.org/wiki/
Pythagorean_theorem, Wikipedia will
have to do, since Pythagoras never put
a bibtex out...
sometimes it is convenient to think of it as an arrow – so that’s why I
use both representations in Figure 5.1. The tail of the arrow is always
at the origin and the point of the arrow is always at the coordinates
specified by the vector.
[0, 0]
[2, 2.5]
[-3, 3]
[-3, -2]
[1.5, -2.5]
(a)
[0, 0, 0]
[1, 3, 0]
(b)
Figure 5.1: (a) Several vectors
on a 2D space. (b) Two vectors
on a 3D space.
From the figure you can see that it is a bit cumbersome to repre-
sent 3D vectors on a piece of 2D paper, so that’s why I will stick to
2D examples when making figures. But there is no need to stop at 2D.
In fact there is no need to stop at 3D either: all operations in linear
algebra work the same in an arbitrary number of dimensions. They
just become a little harder to picture in your head.
Notation-wise, normally a vector is written as −→v , but I’m skipping
the arrow and writing them as simple lowercase letters: v. This is a
bit ambiguous, but in general it will be clear from the context when
I’m talking about vectors or not.
One useful property of a vector is its length. The length of the
vector is literally the length of the arrow we draw: it is the Euclidean
(straight line) distance between the point identified by the vector and
the origin. To calculate the Euclidean distance we can realize that a
vector is nothing more than the hypotenuse of a special right triangle.
Starting from the origin, we can first travel along the x axis until we
get to the first coordinate of the vector, then we walk up parallel to
the y axis to make up the second coordinate of the vector. So the
[3, 4] vector in Figure 5.2 is three steps along the x axis and four steps
parallel to the y axis.
Pythagoras teaches us that the length of the hypotenuse is the
square root of the sum of the squares of the catheti lengths5. Putting
it into mathematical form, our [3, 4] vector is
√
32 + 42 = 5 long.
More generally, any d dimensional vector v is
s
d
∑
k=1
v2
k long.
What operations can you do with vectors? Fundamentally, we
need two: sum and multiplication.
The sum of two vectors is pretty straightforward. Say you have
[1, 3] and [2, 2]. What do you think the result of their sum should be?

<!-- p.72 -->
72
the atlas for the aspiring network scientist
3
4
[3, 4]
Figure 5.2: Decomposing the
vector into its dimension coor-
dinates to apply Pythagoras’s
theorem to find its length.
It will be the element-wise sum of their entries. So [1, 3] + [2, 1] = [3, 4].
Using a more abstract notation, “element-wise” means that, if you
have two dimensional vectors u and v, then their sum is [u1 + v1, u2 +
v2]. You sum the first element of u with the first element of v, then
second with second, and so on (if you have more dimensions).
The result of the sum of two vectors is another vector with the
same dimensions. Visually, this means that we’re taking the second
vector and move its tail to the point of the first vector. The point
where we end up is the new vector, the result of the sum. This is why
it is sometimes easier to think of vectors as arrows rather than points,
because this operation would be a bit less intuitive if we only have
points. But arrows make it easy to see what we’re doing, which is
what Figure 5.3 shows.
[1, 3]
[2, 1]
[3, 4]
Figure 5.3: An example of
vector sum.
This definition of the sum operation is consistent with how we
defined vectors in the first place. Any vector could be considered the
sum of itself to the origin point. If we have [1, 2], that is equivalent to
[0, 0] + [1, 2] – i.e. you place the tail of [1, 2] on the point of [0, 0] and
then you see where you end up. You can also think of vector sum
as a sequence of movements in space. The first vector tells you the
first movement. When you sum another vector to it, you take another
movement, starting from where you ended up with the previous
movement.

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
