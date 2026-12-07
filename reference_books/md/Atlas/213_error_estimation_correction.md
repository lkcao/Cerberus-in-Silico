# VIII The Hairball > Uncertainty & Measurement Error > Error Estimation & Correction

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 396-400. Cite as [Atlas/213_error_estimation_correction.md p.N].

<!-- p.396 -->
396
the atlas for the aspiring network scientist
6 Lise Getoor and Ashwin Machanava-
jjhala. Entity resolution: theory, practice
& open challenges. Proceedings of the
VLDB Endowment, 5(12):2018–2019, 2012
7 Shoshana J Wodak, Shuye Pu, James
Vlasblom, and Bertrand Seéraphin.
Challenges and rewards of interaction
proteomics. Molecular & Cellular
Proteomics, 8(1):3–18, 2009
8 Aaron Clauset and Cristopher Moore.
Accuracy and scaling phenomena in
internet mapping. Physical Review Letters,
94(1):018701, 2005
9 Peter V Marsden. Network data and
measurement. Annual review of sociology,
16(1):435–463, 1990
everybody using this network cites it. The fun thing about this graph
is that we actually don’t know whether it has 77 or 78 edges. The
bewildering thing about this graph is that almost no one even mentions
this problem!
I start the chapter with a few methods that model measurement
error to return a classical adjacency matrix, on which we can operate
with classical algorithms. The rest of the chapter, instead, deals with
probabilistic networks, structures whose edges have a probability of
existing. Then, we want to define techniques to extract various things
we care about – such as the degree distribution or the shortest paths
– from a network containing edges that we’re not certain they are
there.
To wrap up this introduction, let’s mention one obvious thing
someone might want to do when they know their networks are
affected by measurement error: to correct these errors! We’ll see
some techniques in this chapter, but in general one can use generic
algorithm to find missing edges (link prediction, in Chapter 23), to
throw away spurious edges (network backboning, in Chapter 27),
or to find node duplicates. In the latter case, we can use network
techniques to find such nodes, e.g. with node similarity (Section
15.2). However, you could also approach this task with non-network
techniques such as entity resolution6 – e.g. figuring out that two
nodes with different names “Sofia Coppola” and “Sophia Coppola”
are actually referring to the same entity. This is a natural language
processing task and therefore not of interest here.
28.1
Error Estimation & Correction
To be more concrete about errors in network, we can talk about
some specific cases in which we have certified experience of such
imperfections. For instance, there is a great deal of uncertainty when
it comes to detect interactions between proteins in living organisms7.
Some researchers have worked trying to reconstruct the physical
backbone of the Internet8, but as technology evolves this task gets
harder and harder. Finally, social networks are not immune to this
problem9: people might answer to surveys incorrectly – because their
memory is faulty –, and researchers can do it as well – as in the case
of Zachary.
Let’s organize all the ways in which measuring a network can go
wrong. I have a graphical representation in Figure 28.1 of what could
be happening.
• Missing nodes/edges: failing to report entities or connections
between them that should have been there. This can be considered

<!-- p.397 -->
uncertainty & measurement error
397
Figure 28.1: A network with all
sorts of errors. Correct features
are in green, errors are in red.
akin to having false negatives in your data. In Figure 28.1 you
can see a node with a dashed red outline that we missed, and its
corresponding red dashed edge – we missed that too;
• Additional nodes/edges: reporting entities or connections that
don’t actually exist. This is instead more similar to have false
positives. In Figure 28.1, those would be the solid red nodes and
edges;
• Duplicated nodes: an entity might exist, but it has been mistakenly
split in two nodes. For instance, if you are making a network of
actors, you might not know that the same actor might act under
different pseudonyms. In Figure 28.1, the solid red node could be
a duplicate of one of the green nodes;
• Aggregated nodes: it is possible to mistakenly think of a group
of distinct entities as a single one. For instance, a music group
might be reported as a single entity, even if we are interested
in individual artists. In Figure 28.1, we have a big node with
three green nodes in them: we didn’t see the green nodes and
mistakenly thought they were the red one (who appears to be very
shocked by this);
• Misestimated node/edge features: the edge might exist, but in a
weighted network we might be unsure about the actual strength
of the relationship; in a directed network we may have gotten
the direction wrong; or nodes and/or edge attributes might be
incorrect. In Figure 28.1, there is a directed edge that does exist,
but its arrowhead is red, because we got the direction wrong.
So what do you do when these things happen in your network?
We’re mostly focusing here on presence/absence of edges, because
that’s the case in which network techniques are most useful. As
mentioned before, some of these problems can be tackled with non-
network techniques, such as when you need to disambiguate nodes.

<!-- p.398 -->
398
the atlas for the aspiring network scientist
10 Mark EJ Newman. Network structure
from rich but noisy data. Nature Physics,
14(6):542–545, 2018b
11 The “likelihood” I mention here is the
log-likelihood loss function I introduced
in Section 4.3.
12 Todd K Moon. The expectation-
maximization algorithm. IEEE Signal
processing magazine, 13(6):47–60, 1996
The basic way to go about estimating (and correcting) measure-
ment error is by measuring network data multiple (random and
independent) times10. This is a way to reconstruct a primary error es-
timate, i.e. to diagnose how good or bad our data collection is. Before
going to networks, let’s consider what you do with normal data, for
instance estimating a quantity.
Measured Values
Expected Error
True Value
Figure 28.2: Estimating a true
quantity (in green) with differ-
ent measurements (in blue). In
red we have the distribution of
the expected errors. The x-axis
represents the measurement
value, the y-axis the likelihood
of observing a given measure-
ment value.
Figure 28.2 shows the usual scenario: you make a lot of measure-
ments, none of them is the exact value you look for, but you can
assume a Gaussian error. Once you know what sort of errors you
might expect, you can do what one calls “maximum likelihood11
estimation”: given the measurements I have and the expected distri-
bution of the errors, what is the most likely true value? One powerful
algorithm to deal with this problem is Expectation Maximization12
(EM) – we already mentioned it for link prediction (Section 23.7) and
we will encounter it again when talking about community discovery.
The same framework – maximum likelihood estimation via Ex-
pectation Maximization – can be done also for networks. There is
nothing magical differentiating estimating an adjacency matrix A
from a single number. It’s just a little bit more complicated. One
needs to introduce additional parameters – dealing with different
types of errors I before dubbed false positives (extra edges) and
false negatives (missing edges). The additional complexity is not
a problem for the EM algorithm, and has the nice advantage that
this framework is basically performing link prediction and network
backboning at once.
Inferring directly the most likely adjacency matrix A is not neces-
sarily the best thing you can do. If you focus on a specific measure of
the network – say, the clustering coefficient – you can get its expected
value with this method. The reason why this is better is because,
this way, we can use alternative As that might be slightly less likely
than the most likely A, but still pretty likely. As a consequence,
rather than having a single number that is the clustering coefficient
of the most likely A, you get a distribution of potential values, each
weighted by how likely their corresponding A is. The distribution
would represent a more accurate and useful information than the
simple estimate – since the most likely A could still be pretty unlikely

<!-- p.399 -->
uncertainty & measurement error
399
13 Carter T Butts. Network inference,
error, and informant (in) accuracy: a
bayesian approach. social networks, 25(2):
103–140, 2003
14 Roger Guimerà and Marta Sales-
Pardo. Missing and spurious interac-
tions and the reconstruction of complex
networks. Proceedings of the National
Academy of Sciences, 106(52):22073–22078,
2009
15 Ye Yuan, Guoren Wang, Lei Chen, and
Haixun Wang. Graph similarity search
on large uncertain graph databases. The
VLDB Journal, 24(2):271–296, 2015
16 Tiago P Peixoto. Reconstructing
networks with unknown and heteroge-
neous errors. Physical Review X, 8(4):
041011, 2018
in absolute terms, and thus its clustering coefficient might be very
wrong.
This all sounds awesome, but there are a couple of problems with
this approach. First, we need to make an assumption about the errors
on our measurement. Different networks will call for different error
models for networks. Those models are available13,14, but you’re still
going to be uncertain whether you have picked the right error model
for your network.
Second, it is very very unlikely you’re going to measure your net-
work multiple times. The most likely scenario is that you will either
measure it once, or that you’re going to work with a network you
find in the literature, also measured once and without any possibility
of making a second measurement. Finally, it is extremely likely that,
even if you can measure the same network twice, your measurements
are not going to be independent. In a social setting, if people forget
one of their social relationships, they’re likely to forget it again if they
are asked a second time. And that’s a problem15.
Luckily there are ways out. For instance, in the paper I cited in the
introduction of this chapter16, the author can build a clever Bayesian
framework to find the most likely false positive and false negative
edges. One still has to have a model, but instead of modeling the
errors as we did above, we actually model the signal. We assume
that the observed network fits a specific model and then we can use
the model to figure out which edges are more or less likely to be
unobserved or spurious.
p(Edge Exists)
Node Pair
(a)
# Null Models
p(Edge Exists)
1
0.5
(b)
Figure 28.3: (a) The probabil-
ity (y axis) of a node pair (x
axis) being connected given a
network model. Node pairs
are sorted from least to most
likely. The gray horizontal
dashed line represents the
probability threshold for ac-
cepting/rejecting an edge hy-
pothesis. Red points represent
errors in the data according to
the model. (b) Number of null
models (y axis) producing a
probability for an edge existing
(x axis) for different network
models: Gn,p (red), configura-
tion model (blue), stochastic
blockmodel (green).
You can use any of the network generative methods I showed in
Part V. Any of those will allow to get edge probabilities. If you do
things properly, you should see something like Figure 28.3(a). For
each node pair you get a probability of them being connected. At
some point, you’ll find a discontinuity, transitioning from very low
to very high existence probabilities. That’s where you can put your
threshold (above that threshold you expect the edge to exist, below
you expect it not to exist. Any unconnected node pair above this

<!-- p.400 -->
400
the atlas for the aspiring network scientist
17 Tiago P Peixoto. Nonparametric
bayesian inference of the microcanon-
ical stochastic block model. Physical
Review E, 95(1):012317, 2017
18 Ye Yuan, Guoren Wang, Lei Chen,
and Haixun Wang. Efficient subgraph
similarity search on large probabilis-
tic graph databases. arXiv preprint
arXiv:1205.6692, 2012
threshold (in red in the figure) is likely to be a missing edge. Any
connected node pair below this threshold is likely to be a spurious
edge (also in red in the figure). In green in the figure you see cases
in which theory and data agree: expected edges actually there (above
the dashed line) and unexpected edges that are indeed absent from
the data (below the line).
However, if the model you choose is not a good representation
of the data you have, your estimates are going to be way off. Figure
28.3(b) shows an example of this. Each model run will give you a
distribution of probabilities for an edge existing. If the model is
pretty bad – say a Gn,p model (Chapter 16) – you’ll probably end up
with a 50-50 chance of having or not having the edge, which is pretty
useless. Better models fitting the data better, like the configuration
model (Section 18.1) or stochastic blockmodels (SBMs, Section 18.2),
will give more useful estimates. In the figure we’re testing for an
edge we know it’s there, and thus these more accurate models have
most of their guesses close to p = 1.
Of course, it’s not a given that these models will work better for
your data. Different data will call for different models. So if you
don’t find a good model fitting your data, you’re back at square
one. The original paper uses a sophisticated Hierarchical Degree
Corrected SBM17 (HDCSBM). HDCSBM is great, because it can
model both (hierarchical) communities and the degree distribution.
Still, it won’t be able to fit every single network and it may not be the
best choice in any case, so you’re still left with the task of finding the
best model for your network.
28.2
Probabilistic Networks
In the previous section we saw how to estimate errors and assign
probabilities to edges. The papers I cited so far give you an idea
on how to work with edge probabilities, assuming a model of the
network or of the errors. In some cases, you might have neither.
One example could be that the edges in your network come already
with their own probabilities, and you don’t know the model that
generated them. In this case, you have to use a probabilistic network.
A probabilistic network is a graph defined as G = (V, E, Π). In
this case, Π is a vector that assigns a probability of existence pu,v to
each observed u, v edge in E. Normally, the probabilities in Π are
all independent from each other – we’re going to work with this
assumption here, but it’s not the only one: in some cases the edge
probabilities should be dependent, as for instance in some cases edge
failures might affect the local structure of the network18. Figure 28.4
provides an example.
