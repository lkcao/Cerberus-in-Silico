# V Synthetic Graph Models > Evaluating Statistical Significance > Network Shuffling

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 274-277. Cite as [Atlas/147_network_shuffling.md p.N].

<!-- p.274 -->
19
Evaluating Statistical Significance
One of the big issues when it comes to analyzing complex networks
is that, usually, you only have one network to base your observations
on. Therefore, whenever you observe a given property – power
law degree distribution, reciprocity, clustering – you don’t have the
statistical power to claim that what you’re observing is interesting.
You need to have multiple versions of your network, a null model, to
test your observation. If keeping everything fixed about a network
minus the property of interest gives you something indistinguishable
from your observation, then you know that the particular feature
arose at random. There is no fundamental non-random force behind
it.
To do so, you need to generate a (set of) synthetic graph(s), which
is why I put this chapter in this part of the book. In other words,
you consider your observed network as part of a family of networks,
which all have the same fixed properties. Then you ask if the one you
did not fix is also a typical characteristic of this family of networks. If
it is, then it’s not an interesting discovery. If it isn’t, the deviation of
the network from its family is interesting.
As far as I know, there are two ways to generate this network
family: the easy way – network shuffling, Section 19.1 –, and the right
way – the Exponential Random Graph approach, Section 19.2.
19.1
Network Shuffling
Network shuffling is a way to generate synthetic networks that is
based on directly manipulating your observed network. At a fun-
damental level, it is a process of rewiring edges for a given number
of times, until we think that we are sufficiently far from the start-
ing point. I call this the “easy” way because, as we’ll see in a mo-
ment, the process is usually straightforward. On the other hand, this
method is significantly less rigorous than the Exponential Random
Graph model (ERGM), and thus should be used only when you don’t

<!-- p.275 -->
evaluating statistical significance
275
1
2
3
4
(a)
2
3
1
4
(b)
Figure 19.1: The edge swap
procedure.
1 Noga Alon, Erik D Demaine, Moham-
mad T Hajiaghayi, and Tom Leighton.
Basic network creation games. SIAM
Journal on Discrete Mathematics, 27(2):
656–668, 2013
2 Giulio Bottazzi and Davide Pirino.
Measuring industry relatedness and
corporate coherence. 2010
need the statistical power ERGM can give you.
The fundamental basis of the network shuffling model is the edge
swap operation. Figure 19.1 depicts it in all its simplicity. You pick
two pairs of connected nodes, in this examples node 1 is connected
to node 2, and node 3 is connected to node 4. Then, you flip the edge
around, deleting (1, 2) and replacing it with (1, 3), and deleting (3, 4)
replacing it with (2, 4). If you do this enough times, the resulting
network will be quite different from your original one. However, it
will still have the same number of nodes, the same number of edges,
and the same degree distribution – also in case of a directed network,
provided that you always swap edges in the correct direction.
This procedure is usually performed in network games, where
edges are rewired with some objective in mind1. Note that the num-
ber of swaps to perform before stopping is a non trivial quantity to
evaluate2.
An attentive reader will surely notice that this result is practically
the same as the one you would obtain from a configuration model.
However the two approaches have completely different objectives.
The configuration model wants to simply generate a network with
more or less the same degree distribution. The networks generated
by shuffling are significantly more similar to the original network
than the ones obtained from a configuration model, because they
need to be compared to it.
This becomes more obvious once you explore the differences with
the configuration model more in depth. First, edge swapping is
always possible, while at some point in the configuration model pro-
cess you might have to create self-loops or parallel edges. You cannot
create self-loops in network shuffling unless there were already self
loops in the original network. You can easily avoid parallel edges by
checking that your node pairs are not connected – for instance, you
can reject the operation in the example in Figure 19.1 if either the
(1, 3) or the (2, 4) edges are already in the network.
Second, what I explained is only the simplest way to perform
network shuffling. You can add a few more features that are hard to
embed in a configuration model. For instance, you can keep fixed
the number of connected components, by rejecting an edge swap if it

<!-- p.276 -->
276
the atlas for the aspiring network scientist
would disconnect more nodes, or join two different components. You
can keep the clustering fixed, by making sure to keep the number of
triads and triangles constant. You can preserve the communities, by
only allowing edge swaps inside the clusters. And so on.
If all you want to do is to have a randomized version of your orig-
inal network, then you’re done. But, since I mentioned the problem
of determining the statistical significance of your observations, let’s
push on. How would you use the networks generated via edge swap
for such a task? I usually apply the following procedure:
1. Fix all reasonable properties of the network (at least number of
nodes, edges, and degree distribution) except the one of interest;
2. Generate a large set of shuffled networks, with independent
shuffles – the number of shuffles depends on the number of edges;
3. Calculate the property of interest in the observed and in the
generated networks;
4. Estimate the distribution of the property in the shuffled networks
and calculate how far from the expectation the observed value is.
 0
 300
 600
 900
 1200
 0
 0.1
 0.2
 0.3
 0.4
 0.5
# Null Models
Clustering
(a)
 0
 300
 600
 900
 0
 0.1
 0.2
 0.3
 0.4
 0.5
 0.6
# Null Models
Clustering
(b)
Figure 19.2: The edge swap
statistical test. The plot shows
how many null models (y-axis)
scored a given value of the
property of interest (in this
case clustering, x-axis). The
blue vertical bar shows the
observation.
Usually, this ends up with a plot looking like Figure 19.2(a) or
19.2(b). The histogram shows how many null models scored a value
of the property of interest in a given interval. The blue vertical bar
shows the value for the observed network.
In the easiest scenario, the null model will show a nice normal or
pseudo-normal distribution, making the estimation of statistical sig-
nificance easier. That’s the case for the figures I show, which means I
can simply calculate how many standard deviations from the average
my observation is. In the case of Figure 19.2(a) the observation is
significantly higher than expectation, given it’s three standard devi-
ations away from the average. That is not true for Figure 19.2(b): in
that case, we cannot reject the null explanation. The observation is
less than a standard deviation away from null expectation.

<!-- p.277 -->
evaluating statistical significance
277
3 When discussing discoveries in
physics, you’ll hear often the term “five
sigma” (5σ) thrown around. This means
a z-score equal to 5. In turn, this can
be converted to a (one-sided) p-value
lower than 10−6, way lower than the
p < 0.01 you’ll see in other fields. For
p < 0.01, you’re looking at a z-score a
bit higher than 2.3. I’m simplifying a lot
here, since this is not – and never will
be – a statistics book.
4 Carolyn J Anderson, Stanley Wasser-
man, and Bradley Crouch. A p* primer:
Logit models for social networks. Social
networks, 21(1):37–66, 1999
5 Garry Robins, Pip Pattison, Yuval
Kalish, and Dean Lusher. An intro-
duction to exponential random graph
(p*) models for social networks. Social
networks, 29(2):173–191, 2007
By the way, the thing that I call “number of standard deviations
above (or below) average” is know as z-score. You can automatically
convert from the z-score into a p-value (Section 3.3), provided that
you know whether you’re interested in a one-sided or a two-sided
test. The one-sided test means that your success is exclusively on
one side of the distribution – e.g. you want to score more than aver-
age, you’re not interested whether your score is significantly below
average3 (or vice versa).
Of course, if the null model distribution is not pseudo-normal,
estimating the statistical significance is a bit trickier. We don’t need to
go into that, because we’re about to learn how to perform this task in
the “right” way, using ERGMs.
19.2
Exponential Random Graphs
As introduced in this chapter, ERGM is a technique to generate a
set of graphs that have the same properties of an observed network.
ERGM is also know in the literature as p* model4,5. The observed
network is seen as the result of a stochastic (random) process with
a set of parameters. ERGM creates other networks using the same
process and the same parameters. The problem we need to solve
to generate an exponential random graph ensemble of networks is
figuring out which parameter values to use. This is usually achieved
through maximizing the likelihood function I introduced in Section
4.3.
The sketch of the solution is the following. Suppose you’re observ-
ing a graph G. There is an immensely large set of other random G
graphs we could have observed: they are those we could generate
with a random process with a given set of parameters (same number
of nodes, edges, ...). However, some of these random graphs are more
likely than others to be observed – namely, the ones most similar to
G. Knowing this, we can identify the parameters values these likely
Gs have in common. Once we find these values, we can generate
an arbitrary number of graphs with them. We can use them as new
synthetic graphs for our purposes, or we can test them against the
observed G to verify whether they also share with it some other prop-
erty we did not fix. Figure 19.3 provides a vignette of this process.
If you talk statistics, the following process might give you an
inkling about how ERGMs work. In this scenario, we consider an
edge as a random variable. In the simplest case of unweighted
network, this will be a binary variable, equal to one if the edge is
present, and to zero if it isn’t. You hypothesize what sort of process
might be the one determining the edge presence in your network.
This is sort of similar to estimating a logistic regression. You have
