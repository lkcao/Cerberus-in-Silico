# I Background Knowledge > Machine Learning > General Structure

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 56-58. Cite as [Atlas/029_general_structure.md p.N].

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

<!-- p.57 -->
machine learning
57
3 Xue Ying. An overview of overfitting
and its solutions. In Journal of physics:
Conference series, volume 1168, page
022022. IOP Publishing, 2019
4 O. Chapelle, B. Scholkopf, and A. Zien.
Semi-Supervised Learning. Adaptive Com-
putation and Machine Learning series.
MIT Press, 2010. ISBN 9780262514125.
URL https://books.google.dk/books?
id=TtWMEAAAQBAJ
ask humans to evaluate millions of outputs.
Then there is the validation phase. This looks like the evaluation
we did in the training phase. The key difference is that the data we
use in the validation phase was never seen by the algorithm in the
training phase. We do the validation step to reduce the problem of
overfitting3. Figure 4.2 shows a classical case of overfitting. It’s pos-
sible for the algorithm to be getting better and better and better on
the training data, but starting to give very poor predictions for new
data. If we observe a much reduced quality / much higher errors
in the validation set than in the training set, it means the algorithm
cannot generalize and we should probably revise something about its
architecture.
Errors
Training Steps
Overﬁtting
Figure 4.2: Errors (y axis) as a
function of training iterations
(x axis) in the training (blue)
and validation (green) sets. The
red arrows highlights the mo-
ment in which we stop making
progress on the validation set, a
classical sign of overfitting.
It is important to know that we never optimize parameters over
the validation set data, which is only used once the training phase
is over. That is why I box the training phase in the gray outline in
Figure 4.1. If the validation set tells us we’re overfitting, we revise
the training phase in isolation and once we’re done with training we
try again to validate. If you were to accidentally leak information
from the validation set in the training phase, you might think you’re
solving overfitting, but you’re actually making the problem worse.
Once you’re happy about having fixed your overfitting, you can
move to the test phase. Note that no information ever makes it back
from here: once you get to testing, it’s do or die. Which means that
the data in the test set must be separated from both training and
validation. The performance reports you get from the test phase are
final.
There are alternatives to the supervised/unsupervised approach
I described. One could do semi-supervised learning4, where you have
a small portion of annotated data which you can use to kickstart

<!-- p.58 -->
58
the atlas for the aspiring network scientist
5 Leslie Pack Kaelbling, Michael L
Littman, and Andrew W Moore. Rein-
forcement learning: A survey. Journal of
artificial intelligence research, 4:237–285,
1996
6 Peter Henderson, Riashat Islam, Philip
Bachman, Joelle Pineau, Doina Precup,
and David Meger. Deep reinforcement
learning that matters. In Proceedings
of the AAAI conference on artificial
intelligence, volume 32, 2018
7 Chigozie Nwankpa, Winifred Ijomah,
Anthony Gachagan, and Stephen Mar-
shall. Activation functions: Comparison
of trends in practice and research
for deep learning. arXiv preprint
arXiv:1811.03378, 2018
a first phase of supervised learning, before moving to the bulk of
unlabeled data and use unsupervised learning that is guided by
what you learned in the supervised phase. Another big paradigm is
reinforcement learning5,6, but that matters most for AI and agents and
we skip it here.
Ok, so now I gave you a lot of empty labels that need filling.
• By data we mean anything we can store in a bunch of numerical
vectors. Think of describing a human being as its height, weight,
running speed, ... There is no distinction in quality between the
data in the training set or the one in the validation set – except that
they must be kept separate at all times. We’ll see in Part XI that it’s
tricky to do this with networks. In Chapter 42 we’ll see methods
to reduce complex network structures to numeric vectors, while
in Chapter 44 we’ll figure out how to do the machine learning
directly on the network structure.
• The parameters are the things regulating how the algorithm works.
If you’re trying to predict how weight influences height, your
algorithm could be simply to multiply the height with a given
number. That number is the parameter.
• By information passing we mean the mechanism to inform a phase
of your pipeline with the results of the previous phase – or to sum
up the results in an output. This is the job of activation functions,
which we see in Section 4.2.
• The errors can be estimated using a loss function, the topic of
Section 4.3. Loss functions can help both if you have errors on
your true answers, or you’re trying to minimize/maximize a given
outcome.
4.2
Activation Functions
Activation functions take the output of an arbitrary analysis and
transform it so that you can do either of two things with it. You can
either summarize all the information you have to make a choice,
or you can pass on information for further processing. We need
activation functions to ensure that the data passing through them
assumes some convenient properties that will facilitate either of those
two tasks7. We’ll see a couple of examples that fall in either class.
Summarizing Information
To summarize information, an activation function should take an
arbitrary real number as an input and return a number that you
