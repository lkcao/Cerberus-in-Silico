# I Background Knowledge > Machine Learning > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 68-68. Cite as [Atlas/033_summary.md p.N].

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
