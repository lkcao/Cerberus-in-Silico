# I Background Knowledge > Machine Learning > Dealing with Computational Complexity

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 66-68. Cite as [Atlas/032_dealing_with_computational_complexity.md p.N].

<!-- p.66 -->
66
the atlas for the aspiring network scientist
23 Chao-Yuan Wu, R Manmatha, Alexan-
der J Smola, and Philipp Krahenbuhl.
Sampling matters in deep embedding
learning. In Proceedings of the IEEE
international conference on computer vision,
pages 2840–2848, 2017
24 Zhen Yang, Ming Ding, Chang Zhou,
Hongxia Yang, Jingren Zhou, and Jie
Tang. Understanding negative sampling
in graph representation learning. In
ACM SIGKDD, pages 1666–1676, 2020
For the figure, I set pH = 0.66. Then our classifier needs to spit out
the qH it believes being the closest to the real pH. The closest qH is to
0.66, the lower cross entropy is. You can see how cross entropy shoots
up the farther we get from our mark, while being tolerant of smaller
mistakes – the function is pretty flat around 0.66.
4.4
Dealing with Computational Complexity
One last important thing I should point out about machine learning
is that it is normally done on a truckload of data. If you don’t have a
lot of observations, the appeal of machine learning is not that great.
The more data points you have, the more likely it is you’re going to
discover whatever pattern lurks in them. Otherwise, the patterns
might be overpowered by whatever other random fluctuation affects
the observations. This introduces the problem of computational
complexity. If you’re going to do machine learning, you need to do it
quickly, to process large amounts of information in a short time.
This is a problem because, even if the operations you perform are
simple, you need to do them for each observation, potentially billions
of times, which will take time. There are two main solutions to this
issue: sampling and batching.
Sampling
In sampling, you decide not to perform your operation on all data
points, but on a selection of them. That selection is a sample. The
key problem to solve here is to get a representative sample: if all
data points in your sample are “weird” in the same way, you might
discover a pattern that is not present in your overall dataset. There
are a few techniques to ensure that your sample is representative, but
I’m not covering them here in details. That doesn’t mean that you
should avoid learning how to sample, since it’s quite important23.
What I will say, though, is that sampling complex networks is its own
variation of the problem, one we will look at in Chapter 29.
Of particular interest is a specific type of sampling called negative
sampling24. Here a network example is helpful, let’s look together at
Figure 4.11. I know that I haven’t formally introduced networks yet,
but hopefully you can follow with some intuition.
Suppose we want to figure out what causes connections between
nodes in Figure 4.11. We should collect various features and compare
connections with non-connections. The problem is that the number of
non-connections dwarfs the number of connections. We have 10 con-
nections, but – trust me on this – a whopping 45 pairs of nodes that
are not connected. And this is a super tiny network! Imagine what

<!-- p.67 -->
machine learning
67
3
10
4
11
5
6
7
1
8
2
9
Figure 4.11: A network with
fewer connections than non-
connections.
25 Nils Bjorck, Carla P Gomes, Bart
Selman, and Kilian Q Weinberger.
Understanding batch normalization.
Advances in neural information processing
systems, 31, 2018
26 Priya Goyal, Piotr Dollár, Ross
Girshick, Pieter Noordhuis, Lukasz
Wesolowski, Aapo Kyrola, Andrew
Tulloch, Yangqing Jia, and Kaiming He.
Accurate, large minibatch sgd: Training
imagenet in 1 hour. arXiv preprint
arXiv:1706.02677, 2017
would happen if you had an actually large one. You won’t be able to
look at all the negative instances – the non-connections. That is why
you need to sample them, usually to have as many negative samples
as observations – so here you’d pick 10 random non-connected node
pairs. This is negative sampling.
Batching
Ok, now we’ve cut the potentially gigantic number of negative obser-
vations with negative sampling. Are we good? Not really. What you
have now is twice the number of data points – for each data point
you have a companion generated via negative sampling. This can still
be pretty huge, if you have a lot of data points – as you should. What
now?
Now, batching25. In many common machine learning infrastruc-
tures, it is much faster – and it requires less memory – to run the
training process on a small portion of the data at a time. Once you
learn your parameters with this first chunk, you restart the learn-
ing process, updating the parameters with another portion of the
data. Rinse and repeat until you have used all of your data. These
chunks are the batches. Sometimes, it makes sense to use really small
batches, and we have a cute pet name for them: minibatches26.
The advantages of batching are faster computation and less mem-
ory required. This might come at a cost of accuracy, so batching
should be done with care – specifically when choosing the batch size.
To remember the difference between batching and sampling,
you can summarize them in your head as follows. If you only do
sampling, you train once on part of the data. If you do only batching,
you train multiple times on all your data, one chunk at a time.
Of course, you might end up doing both sampling and batching.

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
