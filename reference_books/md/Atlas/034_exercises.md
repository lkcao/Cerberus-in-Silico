# I Background Knowledge > Machine Learning > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 68-70. Cite as [Atlas/034_exercises.md p.N].

<!-- p.68 -->
68
the atlas for the aspiring network scientist
4.5
Summary
1. Machine learning is a set of techniques to discover patterns from
data without necessarily knowing in advance what they might be.
Generally, you have an algorithm with some parameters and you
learn them through a training phase.
2. In the training phase, you might have the right answers you’re
interested in finding and your algorithm can learn from them. This
is supervised learning. If you don’t have them, you’ll be doing
unsupervised learning.
3. During training you might overfit, i.e. learn the odd peculiarities
of the training set rather than the general patterns in the data.
Having a separate validation set can help you to spot overfitting.
4. To update the parameters and producing an output you need
to pass information about the data. This is the job of the acti-
vation functions: they take a generic signal and return one that
satisfies some properties we care about – e.g. to make it into an
interpretable probability.
5. Loss functions drive your training phase by telling you how far
from the objective your method is. They should not be confused
with error functions, which are used in testing phase to tell you
how wrong your final answers are – and, since they are final, they
cannot be changed, unlike training outputs.
6. Machine learning operates on large datasets. To increase effi-
ciency you can sample your data points, learning only on a part of
them. You can also do batching, updating your parameters in the
training phase on one small chunk of your data at a time.
4.6
Exercises
1. Generate a random vector with 100 normally distributed random
values (with zero average and standard deviation of one). Imple-
ment the softmax function. Plot the result with the original vector
on the x axis and the softmax output on the y axis.
2. Generate a random vector with 100 normally distributed random
values (with zero average and standard deviation of one). Imple-
ment the ReLU function. Plot the result with the original vector on
the x axis and the ReLU output on the y axis.
3. Generate a random vector with 100 normally distributed random
values (with zero average and standard deviation of one). Imple-

<!-- p.69 -->
machine learning
69
ment the MAE and MSE functions and compare their outputs
when applied to the vector, by plotting each of them.
4. Plot the likelihood function for pH and pT for the events {H, H, T, H, T}.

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
