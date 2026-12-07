# VIII The Hairball > Uncertainty & Measurement Error > Probabilistic Networks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 400-402. Cite as [Atlas/214_probabilistic_networks.md p.N].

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

<!-- p.401 -->
uncertainty & measurement error
401
0.9
0.7
0.3
0.5
3
4
1
2
Figure 28.4: A probabilistic
network. The edge label indi-
cates the edge’s probability of
existing.
19 Yongxin Tong, Xiaofei Zhang,
Caleb Chen Cao, and Lei Chen. Ef-
ficient probabilistic supergraph search
over large uncertain graphs. In CIKM,
pages 809–818, 2014
20 Francesco Bonchi, Francesco Gullo,
Andreas Kaltenbrunner, and Yana
Volkovich. Core decomposition of
uncertain graphs. In SIGKDD, pages
1316–1325, 2014
21 Xiaofeng Gao, Zhiyin Chen, Fan Wu,
and Guihai Chen. Energy efficient
algorithms for k-sink minimum move-
ment target coverage problem in mobile
sensor network. IEEE/ACM Transactions
on Networking, 25(6):3616–3627, 2017
22 Sriganesh Srihari and Hon Wai Leong.
A survey of computational methods
for protein complex prediction from
protein interaction networks. Journal of
bioinformatics and computational biology,
11(02):1230002, 2013
23 Michalis Potamias, Francesco Bonchi,
Aristides Gionis, and George Kollios. K-
nearest neighbors in uncertain graphs.
Proceedings of the VLDB Endowment, 3
(1-2):997–1008, 2010
24 Takayasu Fushimi, Kazumi Saito,
Tetsuo Ikeda, and Kazuhiro Kazama. A
new group centrality measure for max-
imizing the connectedness of network
under uncertain connectivity. In Complex
Networks and Their Applications VII:
Volume 1 Proceedings The 7th International
Conference on Complex Networks and Their
Applications COMPLEX NETWORKS
2018 7, pages 3–14. Springer, 2019
25 George Kollios, Michalis Potamias,
and Evimaria Terzi. Clustering large
probabilistic graphs. IEEE Transactions
on Knowledge and Data Engineering, 25(2):
325–336, 2011
26 Lin Liu, Ruoming Jin, Charu Ag-
garwal, and Yelong Shen. Reliable
clustering on uncertain graphs. In 2012
IEEE 12th international conference on data
mining, pages 459–468. IEEE, 2012
Of course the models can be more complex than simply attach-
ing a probability to edges (what about nodes19? What about edge
weights20?), but to preserve our mental sanity we’ll go with this
simpler example and then it’s up to you if you want to go down this
specific rabbit hole. It’s worth reiterating a difference between prob-
abilistic network analysis and network backboning: in the latter we
want to remove spurious edges, here we want to use all the informa-
tion we have and integrate it in the analysis, no matter how unlikely
an edge is to exist.
Probabilistic networks have been used in many different fields
from mobility sensors21, to protein-protein interactions in biology22.
They have been used to extend the k nearest neighbor algorithm
to work with probabilities23 and, as we’ll see, to estimate centrality
measures for road networks24, and communities25,26 (of course).
The naive approach to deal with probabilistic networks would be
to realize that each edge (u, v) can either exist or not. So you could
create two “possible worlds”, which is to say two alternative net-
works, one with the edge and one without. The first has likelihood
pu,v (because the edge exists) and the other has likelihood 1 −pu,v
(because the edge doesn’t exist). These likelihoods act as a sort of
weight. For instance, if you’re absolute certain about the existence
of an edge (pu,v = 1) the network in which that edge doesn’t exist
isn’t considered in the degree distribution calculation, because that
possible world happens with probability zero.
The problem with this naive approach is that you need to do this
for each edge. In a network with |E| edges, you have 2|E| possible
worlds, with each possible combination of edges existing or not
existing. This can (and will) get out of hand pretty quickly. Even the
simple network in Figure 28.4(a) will generate the monstrous amount
of possible worlds I show in Figure 28.5 – and here I omit all possible
words with p = 0, for instance the one connecting only node 1 to
node 4.
Looking at Figure 28.5, it is immediately obvious that one cannot
compute all possible worlds for networks beyond a trivial size. Even
if one could do it, it would still be a bad idea. What do you do
when your analysis is by itself already expensive to calculate on a
single network – as is the case, for instance, for the calculation of the

<!-- p.402 -->
402
the atlas for the aspiring network scientist
3
4
1
2
(a) p = 0.0105
3
4
1
2
(b) p = 0.0945
3
4
1
2
(c) p = 0.0045
3
4
1
2
(d) p = 0.0245
3
4
1
2
(e) p = 0.0105
3
4
1
2
(f) p = 0.0945
3
4
1
2
(g) p = 0.2205
3
4
1
2
(h) p = 0.0405
3
4
1
2
(i) p = 0.0105
3
4
1
2
(j) p = 0.0045
3
4
1
2
(k) p = 0.0245
3
4
1
2
(l) p = 0.0945
3
4
1
2
(m) p = 0.0405
3
4
1
2
(n) p = 0.2205
3
4
1
2
(o) p = 0.0105
3
4
1
2
(p) p = 0.0945
Figure 28.5: Each possible
world from the probabilistic
network in Figure 28.4. The sub-
captions report the probability
of the possible world.
27 Panos Parchas, Nikolaos Papailiou,
Dimitris Papadias, and Francesco
Bonchi. Uncertain graph sparsification.
IEEE Transactions on Knowledge and Data
Engineering, 30(12):2435–2449, 2018
average shortest path length? One solution would be to sparsify27:
if you have fewer probabilistic edges to begin with, you have much
fewer possible worlds.
There is one way to sparsify that picks the edges to keep by mini-
mizing entropy, which will give you the most representative possible
worlds for the measure you want to calculate. The reason why you
want to minimize entropy is that because you want to sample possi-
ble worlds using a Monte Carlo approach (we briefly mentioned it
in Section 19.2): in this case, the lower the entropy the more accurate
results you will get by sampling fewer possible worlds. However,
this sampling approach is not general purpose: the edges you want
to keep are going to be different depending on your objective – for
instance clustering coefficient rather than average path length.
This leads to focus on specific problems we want to solve and
see how specialized approaches can lead us to deal with uncertain
graphs.
28.3
Specific Probabilistic Network Solutions
I will make a small deep dive into the following classical problems
and one of their possible solutions in probabilistic networks:
