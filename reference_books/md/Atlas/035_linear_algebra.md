# I Background Knowledge > Linear Algebra

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 70-70. Cite as [Atlas/035_linear_algebra.md p.N].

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
