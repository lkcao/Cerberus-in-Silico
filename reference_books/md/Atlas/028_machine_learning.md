# I Background Knowledge > Machine Learning

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 55-56. Cite as [Atlas/028_machine_learning.md p.N].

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

<!-- p.56 -->
56
the atlas for the aspiring network scientist
4.1
General Structure
To explain machine learning, I’m going to rely on a generic architec-
ture I depict in Figure 4.1. This is a bit of a simplification, but for a
network science book it will do. It also looks daunting, but it’s just a
bunch of pipes, and I’m going to make a plumber out of you now.
Validation
Test
Result
Quality
Validation Set
Training Set
Information Passing
Output
Parameters
Loss
Evaluation
Fea
tures
Truth
Truth
Fea
tures
Truth
Fea
tures
Figure 4.1: A generic machine
learning pipeline. Arrows in-
dicate the flow of information.
The red arrows and the truth
boxes are only present for
supervised learning.
At a bird’s eye view, you have three phases: training, validation,
and test. Here, we deal only with the first two, leaving the test phase
for Chapter 25 about link prediction.
The objective of the training phase is to make your algorithm
learn the patterns in your data. The way you do it is by passing
the data into your algorithm governed by a bunch of parameters,
possibly through a pipeline of several different operations – passing
the processed information –, and getting out an output. Then you
have to figure out how good your output is and there are two ways to
do it.
If you already have the right answers for a given problem, you can
use them to drive the learning process: the algorithm should learn
from that truth and you can estimate how much it is currently getting
it wrong. This is supervised learning, because we can supervise the
algorithm and drive what it learns by using the correct answers.
Otherwise, you might just have a (bunch of) generic quality func-
tion(s) you want to maximize/minimize. This is unsupervised learn-
ing, because the algorithm can roam freely through the parameter
space in search of the patterns. Since there are no hard truth to reach
in supervised learning, the evaluation functions could look rather dif-
ferent from the loss functions you use for training! One classical case
is large language models: your evaluation could be how spooked
humans are when reading the output, which is quite difficult to use
as a loss function in the training phase – given that you don’t want to
