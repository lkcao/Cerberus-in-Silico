# VIII The Hairball > Uncertainty & Measurement Error > Specific Probabilistic Network Solutions

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 402-408. Cite as [Atlas/215_specific_probabilistic_network_solutions.md p.N].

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

<!-- p.403 -->
uncertainty & measurement error
403
28 Amin Kaveh, Matteo Magnani, and
Christian Rohner. Comparing node
degrees in probabilistic networks.
Journal of Complex Networks, 7(5):749–
763, 2019
29 Francesco Bonchi, Francesco Gullo,
Andreas Kaltenbrunner, and Yana
Volkovich. Core decomposition of
uncertain graphs. In SIGKDD, pages
1316–1325, 2014
• Node degree (for the classical version, see Chapter 9);
• Ego networks (which I formally introduce only in Section 30.1);
• Betweenness centrality (see Section 14.2 for a refresher);
• Connected components (which we deal with in Section 10.4);
• Finding the densest subgraph (similar to k-core decomposition –
Section 14.7).
Some of these things we’ll only see later in the book, so I’ll give a
brief context for the time being.
Node Degree
If you wanted to know the degree distribution of the network in
Figure 28.4, what would you do? The naive approach would be to
determine the expected degree of each node: go over all the possible
worlds and take the average of the degrees of the node, weighted by
how likely the world is to exist.
1.0
1.0
0.4
1.0
(a)
1.0
0.8
0.6
1.0
(b)
0.5
1.0
1.0
0.5
0.4
(c)
0.4
0.8
0.2
0.8
0.3
0.6
(d)
Figure 28.6: Probabilistic net-
works. The edge label reports
an edge’s probability of exist-
ing.
However, that would be a bit silly: the degree is a count, it
shouldn’t be a continuous number. The interpretability of what
you’d do by averaging would go out of the window. To see why,
consider Figure 28.6. The nodes in the figure have the same expected
degree (3.4 – what the hell does it mean for a node to have degree
equal to 3.4?), but their connection topologies are radically different.
It is much better to give each node a probability distribution for
each possible degree value which allows you to differentiate between
the nodes in Figure 28.6. In Figure 28.7(a), I focus on node 3 of Figure
28.4. Once you do all your weighted averages for all the possible
worlds with their likelihoods, you’ll end up with the correct degree
distribution in Figure 28.7(b). To get to Figure 28.7(b) the method
needs to take into account the whole probability distribution for the
node, rather than a simple point estimate28.
One way to do it is by counting how many nodes had a specific
degree in each of the worlds in Figure 28.5 and then weight the
probability of those discrete values with the likelihood of the world.
Similar approaches can work, e.g., to perform core decomposition in

<!-- p.404 -->
404
the atlas for the aspiring network scientist
 0
 0.1
 0.2
 0.3
 0.4
 0.5
 0.6
 0
 1
 2
 3
Probability
Degree
(a)
 0
 0.1
 0.2
 0.3
 0.4
 0.5
 0.6
 0
 1
 2
 3
PDF
Degree
(b)
Figure 28.7: (a) The probability
(y axis) for node 3 in Figure
28.4 to have a given degree (x
axis). (b) The probabilistic de-
gree PDF for the entire network
in Figure 28.4.
30 Amin Kaveh, Matteo Magnani,
and Christian Rohner. Defining and
measuring probabilistic ego networks.
Social Network Analysis and Mining, 11:
1–12, 2021a
probabilistic networks29, since to perform core decomposition you
need to know the degrees of the nodes (see Section 14.7).
Ego Networks
As we will see in Section 30.1, an ego network is a subset of a graph.
The subset contains one node – the “ego” –, all of its direct neighbors
and all of the connections between these nodes (ego + neighbors).
When dealing with probabilistic networks, there are fundamentally
two ways of extracting an ego network30. You can generate first the
possible worlds and then get the ego networks from each world
separately (Figure 28.8) or you can extract the ego network directly
from the probabilistic network and then apply specialized algorithms
to calculate your measure of interest on the probabilistic ego network
(Figure 28.9).
You might think this is a “Well, duh” moment, but I invite you to
consider a few fun things that could happen. In an ego network, by
definition, the ego is connected to all of its neighbors. Logically, ego
networks must have a single connected component. If you go for the
first option “possible worlds first, ego networks later,” both of these
properties are guaranteed in your result. However, if you extract an
ego network as a probabilistic network, when you then realize the
various possible worlds you are likely to get a few neighbors that
are not connected to the ego and you might even get disconnected
components!
More in general, the results you’d get from these two approaches
are highly correlated, but they’re not the same. So this choice matters.
And having disconnected ego networks or an ego not connected to
all of its neighbors can be a valid way to analyze your ego network,
depending on the requirements you need to satisfy to answer your
research question. So there isn’t necessarily a “best option” between
the two.

<!-- p.405 -->
uncertainty & measurement error
405
0.8
0.7
0.8
0.7
0.5
0.5
0.7
0.6
0.6
0.7
0.8
0.9
0.8
0.9
0.6
6
2
3
7
4
e
2
3
4
e
2
3
4
5
6
1
7
e
5
6
2
1
e
7
2
1
e
Figure 28.8: The process of
extracting an ego network from
a probabilistic network by first
realizing the possible worlds
and then extracting their ego
networks. Ego marked with the
“e” label.
0.7
0.7
0.5
0.5
0.7
0.6
0.6
0.8
0.8
0.9
0.9
0.8
0.5
0.8
0.9
0.7
0.6
0.8
0.6
0.8
0.7
0.6
0.7
0.7
0.6
0.7
0.8
3
4
5
6
7
4
e
5
5
4
1
3
2
e
2
1
4
e
2
3
1
e
2
Figure 28.9: The process of
extracting an ego network from
a probabilistic network by first
extracting a probabilistic ego
network and then realizing its
possible worlds. Ego marked
with the “e” label.
Betweenness Centrality
Not everything is more difficult when working with probabilistic
networks. Sometimes, you’re lucky. Betweenness centrality is one
of those cases. You remember from Section 14.2 that betweenness
centrality is the number of shortest paths passing through a node. In
probabilistic networks, you have to weight each path by its probabil-
ity of existing.
Since a path is a sequence of edges, and since each edge has a
probability of existing, it follows that a long path is – under reason-
able assumptions – less likely to exist than a short path. A path can
only exist if all of the edges composing it exist. Therefore, its proba-
bility of existing is the product of all its edge probabilities. Here we
assume that each edge’s existence probability is independent from all
other edges, which is what people normally assume when working
with probabilistic networks. And the probability of two independent
events happening is the product of their probabilities – the proba-
bility of getting heads twice is the probability of getting heads once,

<!-- p.406 -->
406
the atlas for the aspiring network scientist
31 Amin Kaveh, Matteo Magnani, and
Christian Rohner. Probabilistic network
sparsification with ego betweenness.
Applied Network Science, 6:1–21, 2021b
32 Ruoming Jin, Lin Liu, and Charu C
Aggarwal. Discovering highly reliable
subgraphs in uncertain graphs. In
Proceedings of the 17th ACM SIGKDD
international conference on Knowledge
discovery and data mining, pages 992–
1000, 2011
33 Arijit Khan, Francesco Bonchi, Aris-
tides Gionis, and Francesco Gullo. Fast
reliability search in uncertain graphs. In
EDBT, pages 535–546, 2014
squared – see Section 2.3 for a refresher.
Imagine a probabilistic network where every single edge has 50/50
odds of existing. Any path of length 3 in this network exists with
probability p = (1/2)3 = 0.125. But a path of length 4 has p =
(1/2)4 = 0.0625 and one of length 5 has p = (1/2)5 = 0.03125. As
you can see, these probabilities keep halving. At some point, we can
decide that the contributions from paths of length l is negligible, and
simply ignore them. The resulting betweenness will be practically the
same31. This speeds up computation quite a bit. On the other hand,
the number of possible paths will go up, which might counteract the
vanishing probabilities. Finding the right balance is something that
probably depends on the probability distributions on your edges and
there is no silver bullet.
Connected Components
In a deterministic network, when two nodes are part of the same con-
nected component they are reachable: there exists a path following
the edges of the network leading you from one node to another (see
Section 10.4). This is not necessarily true in a probabilistic network.
Once you think about this in terms of probabilistic networks, it is not
hard to see why.
0.1
0.6
0.7
0.2
0.6
0.1
0.4
0.9
0.8
0.7
0.3
0.2
0.2
3
4
5
6
7
1
8
2
(a)
1
2
3
4
5
6
7
8
(b)
Figure 28.10: (a) A probabilistic
network with edge probabilities
as the edge’s labels. (b) One of
the possible worlds of (a).
Consider Figure 28.10(a). This is a probabilistic network in which
nodes 1 and 2 are not only in the same component, they are directly
connected to each other. However, many of the possible worlds of
Figure 28.10(a) have nodes 1 and 2 in different components – Figure
28.10(b) is but one example.
In probabilistic networks, we can estimate a probability that two
nodes are reachable – i.e. they are part of the same connected com-
ponent. We call this probability ‘reliability”. The reliability of node
pairs (1, 2) is simply the sum of the probabilities of all possible
worlds in which they are in the same connected component32,33.

<!-- p.407 -->
uncertainty & measurement error
407
34 Andrew V Goldberg. Finding a
maximum density subgraph. 1984
35 Bahman Bahmani, Ravi Kumar, and
Sergei Vassilvitskii. Densest subgraph in
streaming and mapreduce. Proceedings of
the VLDB Endowment, 5(5), 2012
36 Zhaonian Zou. Polynomial-time
algorithm for finding densest subgraphs
in uncertain graphs. In Proceedings of
MLG Workshop, 2013
37 Zhaonian Zou, Hong Gao, and
Jianzhong Li. Discovering frequent sub-
graphs over uncertain graph databases
under probabilistic semantics. In
SIGKDD, pages 633–642, 2010
38 Odysseas Papapetrou, Ekaterini
Ioannou, and Dimitrios Skoutas.
Efficient discovery of frequent subgraph
patterns in uncertain graph databases.
In EDBT, pages 355–366, 2011
Densest Subgraph
In many applications, we might want to extract the densest subgraph
of a network34. As the name implies, the densest subgraph of a
network is a subset of its nodes and the edges between them such
that its density is the highest than the one of any other subgraphs in
the network. You cannot find a subgraph denser than the one you
extracted. Of course there are trivial solutions – for instance any
connected node pair is a densest subgraph because it has density
one – but one can specify a minimum number of nodes they are
interested in, or a different measure to optimize such as the average
degree.
Of course, there are ways to solve this problem in many different
scenarios, for instance in streaming graphs as the data comes in little
by little35, but here we’re interested in probabilistic networks specif-
ically. The idea is, as usual, to try and define a measure of expected
density for a subgraph, which is its density across all possible worlds
weighted by their probability of existing. There are many methods to
do so, and a few notable ones can also avoid making the assumption
that the edge existence probabilities are independent36.
One related problem is to find not the densest, but any specific
subgraph instead of a large graph. This is something we will see in
depth when we talk about subgraph mining (Chapter 41). For now,
let’s just say that you might have a specific pattern in mind and you
want to know how many times it appears in the data. When you have
a probabilistic network, you could instead ask for all patterns that are
more likely to exist than a certain probability37,38.
The potentially huge search space – a large graph has a lot of
potential subgraphs – can be efficiently reduced. Let’s take a look at
Figure 28.11(a).
This probabilistic network is extremely simple – it’s only a chain
with four nodes and three edges. Even this ridiculously simple net-
0.8
0.4
4
1
0.6
3
2
(a)
(b)
(c)
(d)
Figure 28.11: (a) A probabilistic
network with edge probabilities
as the edge’s labels. (b-d) Some
subgraphs that can be extracted
from (a). They exist with proba-
bilities: (b) p = 0.8, (c) p = 0.32,
(d) p = 0.192 – the probability
of a pattern is the maximum
combined probability of the
set of edges that can form the
pattern.

<!-- p.408 -->
408
the atlas for the aspiring network scientist
39 Salma Ben Dhaou, Mouloud
Kharoune, Arnaud Martin, and
Boutheina Ben Yaghlane. A belief
approach for detecting spammed
links in social networks. In Interna-
tional Conference on Agents and Artificial
Intelligence, 2019
40 Sabrine Mallek, Imen Boukhris, Zied
Elouedi, and Eric Lefèvre. Evidential
link prediction in social networks based
on structural and social information.
Journal of computational science, 30:
98–107, 2019
41 Tiago Simas and Luis M Rocha.
Distance closures on complex networks.
Network Science, 3(2):227–268, 2015
42 Behnaz Moradabadi and Moham-
mad Reza Meybodi. Link prediction in
fuzzy social networks using distributed
learning automata. Applied Intelligence,
47:837–849, 2017
43 Ren-Jie Hu, Qing Li, Guang-Yu
Zhang, and Wen-Cong Ma. Centrality
measures in directed fuzzy social
networks. Fuzzy Information and
Engineering, 7(1):115–128, 2015
44 Baoding Liu. Uncertainty theory.
Springer, 2010
45 Yuan Gao, Lixing Yang, and Shukai
Li. Uncertain models on railway
transportation planning problem.
Applied Mathematical Modelling, 40(7-8):
4921–4934, 2016b
46 Yuhong Sheng and Xuehui Mei.
Uncertain random shortest path
problem. Soft Computing, 24:2431–2440,
2020
work already has a surprisingly high number of possible subgraphs.
However, Figures 28.11(b-d) shows a subset of them, and it also
shows that the probabilities of these patterns existing goes down
quite dramatically with their size (also discussed in Section 28.3).
A larger pattern has a strictly lower probability of existing than a
smaller pattern – basically the product of all its edges’ probabilities,
if these probabilities are all independent. If you say that you only
want patterns with 25% probability of existing or more, the number
of potential subgraphs you need to check in Figure 28.11(a) becomes
more sane.
28.4
Alternatives to Probability Theory
As I discuss in Chapter 2, probability theory is not the only game in
town when confronted with uncertainty. One could use Dempster-
Shafer’s theory of evidence (DST) or fuzzy logic (Section 2.8 – go
back and refresh your understanding of these two approaches, or
the rest of this section won’t make much sense). DST has been used
to classify39 and predict40 edges. Besides shortest path distance41
– as we will see in a moment – fuzzy logic has also been applied to
the problem of link prediction42 and to estimate the centrality of
nodes43. There is also uncertainty theory44, which has been used for
transportation planning45 and shortest paths46, but I won’t treat it
here.
For the sake of simplicity, I’ll focus on how DST and fuzzy logic
will represent a problem differently than probability theory and
lead to different results. I’ll limit the discussion to the estimation
of the path distance between two nodes. Figure 28.12 shows three
representations of the same network with uncertain edge weights. So
what is the distance between nodes 1 and 3 – counting the weights of
the edges?
Let’s start with probability theory – Figure 28.12(a). There are
four possible worlds out there: both weights could be 1 (with p =
0.2 × 0.5 = 0.1), then they could be 1-2 (with p = 0.2 × 0.5 = 0.1), 2-1
(with p = 0.8 × 0.5 = 0.4), or both 2 (with p = 0.2 × 0.5 = 0.4). So
probability theory will tell you that the distance between node 1 and
node 3 has a probability distribution: it could be 2 with p = 0.1, it
could be 3 with p = 0.5, or it could be 4 with p = 0.4. Splendid.
Onto DST, then. Looking at Figure 28.12(b) we see that we now
have also to deal with the fact that we might not be able to prove
that the edge weight is either 1 or 2. We know those are the only
two possibilities, though, so we need to estimate the belief and
plausibility of the weight being 2 – for brevity’s sake I’ll do the math
only for the first edge. The Belief of the 1, 2 edge having weight 2 is
