# I Background Knowledge > Statistics > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 54-55. Cite as [Atlas/027_exercises.md p.N].

<!-- p.54 -->
54
the atlas for the aspiring network scientist
9. Another approach to measure of how related two random vari-
ables are is mutual information. It tells you how many bits of
information you gain about the status of one variable by knowing
the other.
3.7
Exercises
1. Calculate the mean, median, and standard deviation of the two
variables at http://www.networkatlas.eu/exercises/3/1/data.
txt (one variable per column).
2. Make a scatter plot of the variables used in the previous exercise
– with one variable on the x axis and the other on the y axis. Do
you think that they are skewed or not? Calculate their skewness to
motivate your answer.
3. Draw the mass function and the cumulative distribution of the
following outcome probabilities:
Outcome
p
1
0.1
2
0.15
3
0.2
4
0.21
5
0.17
6
0.09
7
0.06
8
0.02
4. Which correlation coefficient should you use to calculate the corre-
lation between the variables used in the exercise 2? Motivate your
answer by calculating covariance, and the Pearson and Spearman
correlation coefficients (and their p-values). Does the Spearman
correlation coefficient agree with the Pearson correlation calculated
on log-transformed values?
5. How many bits do we need to independently encode v1 and v2
from http://www.networkatlas.eu/exercises/3/5/data.txt?
How much would we save in encoding v1 if we knew v2?

<!-- p.55 -->
1 Ethem Alpaydin. Introduction to machine
learning. 2020
2 Jiawei Han, Jian Pei, and Hanghang
Tong. Data mining: concepts and techniques.
Morgan kaufmann, 2022
4
Machine Learning
Machine learning is a collection of data analysis techniques that aim
at discovering patterns in data. The main difference between statistics
and machine learning is that statistics is “top-down” and machine
learning is “bottom-up”. By “top-down” I mean that, in statistics,
you usually have a theory or hypothesis, you impose it on the data
from above, and then you see if it fits. On the other hand, machine
learning’s “bottom-up” means that you instead scout for patterns and
correlations in the data that you didn’t necessarily know about, and
you try to let them arise from the data.
Here’s the usual disclaimer – and I can tell you’re already sick
of it –: if you already know your machine learning, you can skip
this chapter. If, instead, you want to truly learn machine learning,
you should check out specialized texts1,2 that don’t cram superficial
explanations in a rushed chapter.
This chapter will not include one part of machine learning, which
are evaluation measures: the functions telling you how well you did
in your prediction task. There are a couple of reasons why. First,
because they fit better in the link prediction part (Part VII), since
they are used mostly for that specific task in network science. The
second reason is to highlight their difference with loss functions,
which are instead treated here. Ostensibly, evaluation measures and
loss functions do the same thing: given an objective, they tell you
how close you are to it. However, loss functions are used for training
while evaluation measures are used for testing. These two phases of
machine learning – as we’ll see shortly – are different, they should
be as separate as possible, and that is why we should always have
different measures and functions to drive them, which is why I create
this big divide between evaluation measures and loss functions.
