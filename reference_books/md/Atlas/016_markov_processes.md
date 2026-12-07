# I Background Knowledge > Probability Theory > Markov Processes

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 30-32. Cite as [Atlas/016_markov_processes.md p.N].

<!-- p.30 -->
30
the atlas for the aspiring network scientist
(a)
(b)
(c)
Figure 2.5: Three realizations of
a Brownian stochastic motion
on a two dimensional plane.
8 Specifically, it is a right stochastic
matrix: the rows sum to one, although
there’s a bit of rounding going on. In a
left stochastic matrix, the columns sum
to one.
the intrinsic randomness of the change of direction.
Whenever you encounter the word “stochastic” in this book or in a
paper, we’re referring to a process governed by these dynamics. For
instance, a stochastic matrix is a matrix whose rows and/or columns
sum up to one. We call it stochastic, because such matrices are rou-
tinely used to describe stochastic processes. By having their rows to
sum to one, you can interpret each entry of the row as the probability
of its corresponding event. The row in which you are tells you the
current state of the process, the column tells you the next possible
state, and the cell value tells you the probability of transitioning to
each of the next possible states (column) given the current state (row).
In other words, it is the probability of one possible realization of a
single step in a stochastic process. In network science, you normally
have stochastic adjacency matrices, which are the topic of Section 8.2.
Figure 2.6: A right stochastic
matrix.
Figure 2.6 is a stochastic matrix8. The rows tell you your current
state and the columns tell you your next state. If you are in the first
row, you have a 30% probability of remaining in that state (the value
of the cell in the first row and first column is 0.3). You have a 20%
probability of transitioning to state two (first row, second column), 8%
probability of transitioning to state three, and so on.
2.7
Markov Processes
It should be clear now that, even if the next state is decided by a
random draw, a stochastic process isn’t necessarily uniformly ran-
dom. In Brownian motion, the next position is determined by your

<!-- p.31 -->
probability theory
31
previous position as well as a random kick. This observation is at the
basis of a fundamental distinction between three flavors of stochas-
tic processes, which are the most relevant for network science. The
three flavors are: Markov processes, non-Markov processes, and
higher-order Markov processes.
In a Markov process, the next state is exclusively dependent on
the current state and nothing else. No information from the past is
used: only the present state matters. That is why a Markov process
is usually called “memoryless”. The stochastic process I described
when discussing Figure 2.6 is a typical Markov process. The only
thing we needed to know to determine the next state was the current
state: in which row are we?
The classical Markov process in network science is the random
walk. A random walker simply chooses the next node it wants to oc-
cupy, and its options are determined solely by the node it is currently
occupying. Rather surprisingly, random walks are one of the most
powerful tools in network science and have been applied to practi-
cally everything. I’m going to introduce them properly in Chapter 11,
but they will pop up throughout the book – for instance, in commu-
nity discovery (Part X) and in network sampling (Chapter 29). Figure
2.7 shows an example of a random walk. As you can see, we start
from the leftmost node. From that state, reaching the two rightmost
ones is impossible because the nodes are not connected. Only when
you transition to another state, new states become available.
Figure 2.7: A random walk. The
green arrows show the state
transitions.
A bit more formally, let’s assume you indicate your state at time
t with Xt. You want to know the probability of this state to be a
specific one, let’s say x. x could be the id of the node you visit at the
t-th step of your random walk. If your process is a Markov process,
the only thing you need to know is the value of Xt−1 – i.e. the id of
the node you visited at t −1. In other words, the probability of Xt = x
is P(Xt = x|Xt−1 = xt−1). Note how Xt−2, Xt−3, ..., X1 aren’t part of
this estimation. You don’t need to know them: all you care about is
Xt−1.
On the other hand, a non-Markov process is a process for which
knowing the current state doesn’t tell you anything about the next
possible transitions. For instance, a coin toss is a non-Markov process.
The fact that you toss the coin and it lands on heads tells you nothing

<!-- p.32 -->
32
the atlas for the aspiring network scientist
about the result of the next toss – under the absolute certainty that
the coin is fair. The probability of Xt = x is simply P(Xt = x): there’s
no information you can gather from your previous state.
Finally, we have higher-order Markov processes. Higher-order
means that the Markov process now has a memory. A Markov pro-
cess of order 2 can remember one step further in the past. This means
that, now, P(Xt = x|Xt−1 = xt−1, Xt−2 = xt−2): to know the probabil-
ity of Xt = x, you need to know the state value of Xt−2 as well as of
Xt−1. More generally, P(Xt = x|Xt−1 = xt−1, Xt−2 = xt−2, ..., Xt−m =
xt−m), with m ≤t.
The classical network examples of a higher order Markov pro-
cess is the non-backtracking random walk (Figure 2.8). In a non-
backtracking random walk, once you move from node u to node
v, you are forbidden to move back from v to u. This means that,
once you are in v, you also have to remember that you came from u.
Higher order Markov processes are the bread and butter of higher
order network problems, which is the topic of Chapter 34.
No backtracking!
Figure 2.8: A non-backtracking
random walk. The green arrows
show the state transitions.
2.8
Alternatives to Probability Theory
When it comes to dealing with uncertainty, probability theory is not
the only game in town. Here I briefly present two alternatives. These
will be handy when we focus specifically on probabilistic networks in
Chapter 28.
Dempster-Shafer’s Theory of Evidence
In Dempster-Shafer’s theory of evidence (DST) we take the key
insight from Bayes and we turn it up to eleven. One thing that under-
lies Bayesian thought is that probabilities are subjective. If two people
have different priors, say A and B such that P(A)̸ = P(B), then they
will disagree on the probability of event C, which will depend on the
priors. This doesn’t happen with a frequentist framework, because
there are no priors and P(C) is based on objective data available
to everyone. However, besides this subjectivity, Bayes still uses the
axioms and the rules of probability theory.
