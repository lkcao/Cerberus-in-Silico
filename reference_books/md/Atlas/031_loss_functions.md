# I Background Knowledge > Machine Learning > Loss Functions

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 61-66. Cite as [Atlas/031_loss_functions.md p.N].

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

<!-- p.62 -->
62
the atlas for the aspiring network scientist
 0
 0.5
 1
 1.5
 2
 2.5
-1.5
-1
-0.5
 0
 0.5
 1
 1.5
Loss
Error
MAE
MSE
Log-Cosh
Figure 4.6: Different loss func-
tions (line color): the loss
function value (y axis) for a
given error (x axis).
17 Shruti Jadon. A survey of loss func-
tions for semantic segmentation. In 2020
IEEE conference on computational intelli-
gence in bioinformatics and computational
biology (CIBCB), pages 1–7. IEEE, 2020
18 Cort J Willmott and Kenji Matsuura.
Advantages of the mean absolute error
(mae) over the root mean square error
(rmse) in assessing average model
performance. Climate research, 30(1):
79–82, 2005
important as the activation function that propagates information. I
show you a few examples of loss functions in Figure 4.6.
The reason why you have many loss functions is because you
might want to treat differently different types of errors. For instance,
you can see how the MSE function in Figure 4.6 – which I’m about
to define – shoots up for large errors. This means it is sensitive to
outliers, which are expected to produce large errors. An alternative,
such as Log-Cosh will give less weight to these outliers, producing a
lower loss for the same error level17.
Again, be reminded of the difference between loss and errors. Loss
is something you care about minimizing during training, and loss
functions should be generic enough not to lead to overfitting. Errors
are an evaluation in test phase on which you cannot and should
not minimize, only hope you get them as small as possible. When it
comes to error functions, you can be as specific as you want, because
you already passed the phase in which overfitting was a concern.
Mean Errors
Two classical examples are mean absolute error (MAE) and mean
squared error (MSE). In MAE, if yi is the real outcome and ¯yi is
what your method says, then you average the absolute value of the
difference18:
MAE( ¯Y) = ∑
i
|yi −¯yi|/|Y|,
where ¯Y is your vector with all your answers and Y is the vector
with the corresponding correct answers.
It should be clear why we need the absolute value: if you were to
make symmetric errors (for each overestimation you also make, for a
different observation, an equal underestimation) your loss would be
zero – confusing symmetric errors with no errors at all. In MSE you
solve the same issue of symmetric errors by taking not the absolute

<!-- p.63 -->
machine learning
63
19 Peter J Bickel and Kjell A Doksum.
Mathematical statistics: basic ideas and
selected topics, volumes I-II package.
Chapman and Hall/CRC, 2015
20 Anthony William Fairbank Edwards.
Likelihood. In Time Series and Statistics,
pages 126–129. Springer, 1972
value, but the squared error19 (which is always positive, also for
underestimates):
MSE( ¯Y) = ∑
i
(yi −¯yi)2/|Y|.
If you find it distasteful to take the square because then you have
an error in different units than your observation, you can always take
the square root of the result and you have the root mean squared er-
ror – just like you can take the root of the variance to get the standard
deviation (Section 3.1). Figure 4.7 gives you a graphical representa-
tion of how the errors are calculated.
MAE
MSE
}
Model
Data
Figure 4.7: Given a model (blue)
for data points (green), we have
two ways to interpret the errors
(red).
In Figure 4.7, for MAE, only the length of the segment matters. For
MSE, you instead consider the entire area of the square.
(Log) Likelihood
The likelihood function is a function that tells you what is the prob-
ability of observing an event given a (set of) parameter(s) regulating
such an event20. Notation-wise, we use L to indicate the likelihood
function, x is the outcome of the event, and θ is the set of parameters.
Let’s make a simple example. Suppose that we are tossing a coin
three times. The sides on which it lands, let’s say heads twice and
tails once, is our x = {H, H, T}. θ tells us the parameter regulating
the coin. A coin is a fairly simple system, so it has only one parame-
ter: the probability of the coin landing on heads – which is 50% when
we know nothing about the coin and whether it is fair. So we can say
θ = {pH = 0.5}. At this point we can estimate L(θ, x) – which, in
our case, is L({pH = 0.5}, {H, H, T}) – which is the likelihood of the
coin being fair given that we observe that given event. In this case, to
know the L value given the event for any pH value we need to evalu-
ate the formula p2
H(1 −pH) – because we got two heads and one tails

<!-- p.64 -->
64
the atlas for the aspiring network scientist
 0
 0.02
 0.04
 0.06
 0.08
 0.1
 0.12
 0.14
 0.16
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
Likelihood
px
pH
pT
Figure 4.8: The likelihood (y
axis) of the parameter pH (x
axis) for the {H, H, T} event.
in entirely independent events and so we multiply the probabilities
(Section 2.3). This is what Figure 4.8 shows in red.
So the likelihood of pH = 0.5 is 0.125, because that’s the value of
0.52(1 −0.5). That’s not the most likely value, since we got two heads.
The most likely value is pH = 0.66, or 0.2178. Note that this is all
symmetric to pT since H and T and independent, mutually exclusive,
and one is one minus the other. The figure also shows the likelihood
of pT, in blue, for the same data, which is symmetric to pH, being
pT(1 −pT)2.
Note that L is NOT the probability that the coin is fair given the
experiment result, because to reach that conclusion you should ap-
ply Bayes’s theorem (Section 2.5). What you observe is P(x|θ) – the
probability of the event given the fairness –, but that is NOT equiv-
alent to P(θ|x) – the probability of the fairness given the event. So
don’t make this mistake when looking at the results of the likelihood
function.
You can see from Figure 4.8 why likelihood is useful: by looking
at its value you can compare different parameter values and L will
tell you which one is more likely to be accurate – given the data you
have. So you can use L to drive your the training phase. Of course,
real world problems are much harder than figuring out how loaded
a coin is, so it is not this trivial to fine tune your parameters with the
likelihood function – also because you might have many parameters
and so you’re trying to explore a multidimensional space, which here
is monodimensional, since we only have pH to play with.
For practical reasons, it is common to use log(L), i.e. to take
the logarithm of the likelihood function rather than L itself. The
reason is that, as you saw above, to calculate the likelihood we need
to make a lot of multiplications. If we instead have log-likelihood
we only have to do sums, because the logarithm of the product of
two quantities is the sum of their logarithms. Sums are faster than
products, and so this is convenient computationally. Figure 4.9 shows

<!-- p.65 -->
machine learning
65
-10-3
-10-2
-10-1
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
log(Likelihood)
pH
HHT
HHTHHH
HHTTTT
Figure 4.9: The log-likelihood
(y axis) of the parameter pH (x
axis) for different events (line
color).
21 Zhilu Zhang and Mert Sabuncu. Gen-
eralized cross entropy loss for training
deep neural networks with noisy labels.
Advances in neural information processing
systems, 31, 2018
22 Anqi Mao, Mehryar Mohri, and Yutao
Zhong. Cross-entropy loss functions:
Theoretical analysis and applications.
In International Conference on Machine
Learning, pages 23803–23828. PMLR,
2023
a couple of log-likelihood functions for different events with our coin.
Since we’re taking the logarithm of the likelihood function, which
is always below 1, the log-likelihood is always negative. In the figure,
we can see that, when we get additional data, the log-likelihood
function changes – humping before for pH = 0.5 if we get a lot of
tails (meaning heads is less likely), or after if we keep getting heads.
Cross Entropy
In Section 3.5 I introduced the concept of information entropy, which
is how many bits you need to encode the occurrence of all events.
The formula is Hx = −∑
i
pi log2(pi), with pi being the probability
of event outcome i. If we have two different probability distribu-
tions, let’s call them p and q, we can calculate their cross entropy as
Hx = −∑
i
pi log2(qi). This can be used as a loss function21,22, be-
cause you can assume that p and q are describing the same events,
but p describes the real probabilities you’re trying to predict and q
describes instead the probabilities you get out of your model. Figure
4.10 shows how cross entropy works in our simplified example of
guessing the pH of a loaded coin.
 0
 0.5
 1
 1.5
 2
 2.5
 3
 3.5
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
Cross Entropy
qH
Figure 4.10: The cross entropy
(y axis) of our qH guess (x axis),
given that the real pH = 0.66.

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
