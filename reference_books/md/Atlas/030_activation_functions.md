# I Background Knowledge > Machine Learning > Activation Functions

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 58-61. Cite as [Atlas/030_activation_functions.md p.N].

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

<!-- p.59 -->
machine learning
59
8 John S Bridle. Probabilistic interpre-
tation of feedforward classification
network outputs, with relationships
to statistical pattern recognition. In
Neurocomputing: Algorithms, architectures
and applications, pages 227–236. Springer,
1990
can interpret, roughly as the probability or degree of belonging to a
certain class. To understand what that means, let’s take a look at a
popular option, the softmax function8:
so f tmax(X)i =
exi
∑
xj∈X
exj ,
where X is a vector of numbers and we want normalize its ith
entry.
The softmax function is useful because it can transform arbitrary
vectors of real numbers into probabilities, which is convenient if
you’re doing a classification task with multiple possible outcomes.
But why do we need such a complex function? Why all the exponen-
tiations? Can’t we just divide X by its sum and call it a day? Well,
let’s compare what happens if we try to do that for a network task
with both softmax and this normalization approach – which I show
in Figure 4.3.
0
0.2
0.4
0.6
0.8
1
0
5
10 15 20 25 30 35 40 45 50
Output
Input
0
0.2
0.4
0.6
0.8
1
0
1
2
3
4
5
6
7
8
9
Output
Input
10-16
10-12
10-8
10-4
100
0
5 10 15 20 25 30 35 40 45 50
Output
Input
10-4
10-3
10-2
10-1
100
0
1
2
3
4
5
6
7
8
9
Output
Input
Normalization
Case #1:
Lots of data
Case #2:
Sparse data
Softmax
Figure 4.3: Different activations
for plain normalization (left
column) and softmax (right
columns) for different scenarios
with data richness (top row)
or sparsity (bottom row). Each
plot shows the activation func-
tion value (y axis) for a given
input (x axis).
Suppose you want to classify people into social circles or com-
munities (Chapter 35). A totally legit way to do it is by counting
the number of friends you have who we already sorted in a group.
The more of your friends belong to community c1 the more likely
it is that you’re part of c1 yourself. If you have four communities,
for a given person v you might have these membership counts:
[48, 24, 12, 6] – meaning you have 48 friends in the first group, and
so on. A simple normalization would give you a probability of 53%
of belonging to the first community, while softmax will be almost
certain at more than 99.9% – this is the top row of Figure 4.3.

<!-- p.60 -->
60
the atlas for the aspiring network scientist
9 Neil A Gershenfeld. The nature of
mathematical modeling. Cambridge
university press, 1999
10 Incidentally, “hyperbolic tangent” also
describes well my writing style.
The reason is that simple normalization applies a frequentist
approach, while softmax is more Bayesian (see Section 2.1): each
friend in the first community is additional evidence you’re part of
that community. Consider what happens if we decrease all counts:
[8, 4, 2, 1]. For the normalization approach nothing changes, because
the proportions are the same. But this person has much fewer friends,
so the Bayesian will admit more ignorance and give “only” a 97.8%
probability of belonging to the first community. This is the bottom
row of Figure 4.3 – and pay attention to the differences in the y axis
scales.
Another argument for softmax over normalization is that softmax
can take a vector with negative numbers and still return probabilities.
For instance passing [4, 1, −1, −4] through softmax gives (approxi-
mately) [0.946, 0.047, 0.006, 0.001]. Passing the same vector to a plain
sum normalization returns instead [W, T, F, ?].
Softmax is nice for classification tasks with multiple options, but
more often than not you just want to know whether an output is
or isn’t a particular thing – i.e. you’re doing a binary classification.
For instance, in link prediction (Chapter 23), either a link exists or
it doesn’t. Doing softmax in this case is an overkill and you can use
other popular activation functions such as the logistic9 (or sigmoid),
the Gaussian, and the hyperbolic tangent10, which I show in Figure
4.4. Logistic is actually equivalent to softmax if softmax gets only two
options. Note that, in the figure, I renormalize the hyperbolic tangent
to be between 0 and 1, rather than its normal −1 to +1 interval.
 0
 0.1
 0.2
 0.3
 0.4
 0.5
 0.6
 0.7
 0.8
 0.9
 1
-5
-4
-3
-2
-1
 0
 1
 2
 3
 4
 5
Output
Input
Logistic
Gaussian
Norm Hyperbolic Tan
Figure 4.4: Different activations
functions (line color): the activa-
tion function value (y axis) for a
given input (x axis).
For the logistic, the higher the value going in, the more likely it
is to be an example of a positive class. For the Gaussian, we instead
want to be close to a given value, usually zero – which can be inter-
preted as “the class is positive if its distance from a reference point is
low”. The hyperbolic tangent is not interpretable as a probability, but
you can still normalize it if you want – as I did just to plot this figure.

<!-- p.61 -->
machine learning
61
-5
-4
-3
-2
-1
 0
 1
 2
 3
 4
 5
-5
-4
-3
-2
-1
 0
 1
 2
 3
 4
 5
Output
Input
(a) Linear
 0
 1
-5
-4
-3
-2
-1
 0
 1
 2
 3
 4
 5
Output
Input
(b) Step
 0
 1
 2
 3
 4
 5
-5
-4
-3
-2
-1
 0
 1
 2
 3
 4
 5
Output
Input
(c) ReLU
-1
 0
 1
 2
 3
 4
 5
-5
-4
-3
-2
-1
 0
 1
 2
 3
 4
 5
Output
Input
(d) ELU
-1
 0
 1
 2
 3
 4
 5
-5
-4
-3
-2
-1
 0
 1
 2
 3
 4
 5
Output
Input
(e) GeLU
Figure 4.5: Five examples of
activation functions passing
information in a machine learn-
ing framework. Input of the
function on the x axis and out-
put on the y axis. I draw an
horizontal gray line to show
where the zero output is, to
contextualize and compare the
outputs.
11 Sepp Hochreiter. The vanishing
gradient problem during learning
recurrent neural nets and problem
solutions. International Journal of
Uncertainty, Fuzziness and Knowledge-
Based Systems, 6(02):107–116, 1998
12 Kunihiko Fukushima. Visual feature
extraction by a multilayered network
of analog threshold elements. IEEE
Transactions on Systems Science and
Cybernetics, 5(4):322–333, 1969
13 Prajit Ramachandran, Barret Zoph,
and Quoc V Le. Searching for ac-
tivation functions. arXiv preprint
arXiv:1710.05941, 2017
14 Xavier Glorot, Antoine Bordes, and
Yoshua Bengio. Deep sparse rectifier
neural networks. In Proceedings of
the fourteenth international conference
on artificial intelligence and statistics,
pages 315–323. JMLR Workshop and
Conference Proceedings, 2011
15 Djork-Arné Clevert, Thomas Un-
terthiner, and Sepp Hochreiter. Fast
and accurate deep network learning by
exponential linear units (elus). arXiv
preprint arXiv:1511.07289, 2015
16 Dan Hendrycks and Kevin Gimpel.
Gaussian error linear units (gelus). arXiv
preprint arXiv:1606.08415, 2016
Passing Information
Not to go onto another hyperbolical tangent, I’ll keep this section
barebone and mention that the activation functions we’re dealing
with here want to transform their input to make it more useful for
a further analysis. In this case, activation functions should augment
the informative character of their input and/or prevent problems
down your analytic pipeline – fancy stuff that has esoteric names
used to evoke a sense of wonder and mystery such as “vanishing
gradients11”. Let’s focus on a handful of activation functions, which I
show in Figure 4.5.
The Linear activation function does nothing at all: what you pass
in goes out. The Step activation function tests whether the input is
positive or negative, and returns a binary output. If you want to go
all fancy and impress people at cocktail parties, you can call it the
Heaviside Step Function – and enjoy the uuhhs and aaahs.
The Rectified Linear Unit12 – ReLU for its friends – is the star of
the bunch and probably the most used one13, since it works so well
in neural networks14. If the input is negative it returns zero, and if
it is positive ReLU is like the Linear function and it does nothing.
In practice, ReLU(x) = max(0, x). ELU15 and GeLU16 are slight
modifications of ReLU with more complex formulas, but they follow
ReLU’s approach.
4.3
Loss Functions
Whenever you’re training your predictor, you’re going to get things
wrong. If you’re never wrong during training, either your problem
is so trivial you don’t need machine learning, or something fishy
is going on and there must be a mistake somewhere. The role of
a loss function is to drive the training process to minimize its mis-
takes. Once you have a loss function, you can compare two potential
updates in the training phase to pick the best one. Training means
nothing else than trying something, calculate the loss function, try
something else and, if the loss now is lower, keep the change and
keep going in that direction. It follows that the loss function is as
