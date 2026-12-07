# IV Centrality > Node Ranking > HITS

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 217-219. Cite as [Atlas/112_hits.md p.N].

<!-- p.217 -->
node ranking
217
22 Jon M Kleinberg, Ravi Kumar, Prab-
hakar Raghavan, Sridhar Rajagopalan,
and Andrew S Tomkins. The web as
a graph: measurements, models, and
methods. In International Computing
and Combinatorics Conference, pages 1–17.
Springer, 1999
23 Jon M Kleinberg. Authoritative sources
in a hyperlinked environment. Journal of
the ACM (JACM), 46(5):604–632, 1999
ECv =
∞
∑
k=1 ∑
u∈V
(Ak)uv,
then we can express Alpha centrality as the same sum, plus am
external source of non-network importance:
ECv = (1 −α)ev +
∞
∑
k=1 ∑
u∈V
α(Ak)uv.
Differently from Katz, α doesn’t change as the length k increases:
it just regulates how much weight we give to the traditional part
of the eigenvector centrality. If α = 0, then 100% of the node’s
importance comes from the vector e. Each entry ev of e is the external
importance of node v. In the Web network, Google’s ev would be
through the roof. On the other hand, if α = 1, this reduces to the
classical eigenvector centrality.
14.5
HITS
HITS22,23 is an algorithm designed by Jon Kleinberg and collabora-
tors to estimate a node’s centrality in a directed network. It is part
of the class of eigenvector centrality algorithms from Section 14.4,
but it deserves its own section due to its interesting characteristics.
Differently from other centrality measures, HITS assigns two values
to each node. In fact, one can say that HITS assigns nodes to one of
two roles – we will see more node roles in Chapter 15. The two roles
are “hubs” and “authorities”.
(a) Hub.
(b) Authority.
Figure 14.10: Hubs and authori-
ties in directed networks.
In a sense, both hubs and authorities are central nodes in the
network. However, when you’re dealing with directed networks,
there are two ways in which a core member of a community can
play its role. A core member might be a person who maybe does not
know many things, but knows the people who know them. You will
go to this member with a question and she will point to someone who
knows the answer. We call such linking resource a “hub”. Figure
14.10(a) provides an illustration.

<!-- p.218 -->
218
the atlas for the aspiring network scientist
The converse role of a hub is an authority. This is in principle
the exact opposite of a hub – although it’s possible for a node to
be partly a hub and partly an authority at the same time –: this
person might not know many people in the social circle, but she has
mastered her own topic of specialization. Everybody knows that,
and so she is pointed by everyone when someone asks about that
particular topic. This happens because she is an “authority” on the
subject. Figure 14.10(b) provides an illustration.
Hubs and authorities are an instance in which the quantitative
approach of the centrality measures and the qualitative approach
of the node roles meet. There is a way to estimate the degree of
“hubbiness” and “authoritativeness” in a network. This is what the
HITS algorithm does. The underlying principle is very simple. A
good hub is a hub that points to good authorities. A good authority
is an authority which is pointed by good hubs. These recursive
definitions can be solved iteratively – or, more efficiently, with clever
linear algebra – and they eventually converge.
1|1
1|1
1|1
1|1
1|1
1|1
1|1
1|1
1|1
(a) 0th iteration.
.5|.25
0|1
1|0
.25|.25
0|.75
1|.25
.5|0
0|.75
.75|.75
(b) 1st iteration
0|.88
0|.57
0|1
1|.3
.6|.36
.18|.2
.84|0
.6|0
.57|.88
(c) n-th iteration.
Figure 14.11: A sample pro-
gression of the HITS algorithm
to estimate hub and authority
scores. Node labels are their
authority (left) and hub (right)
scores, separated by a pipe.
Figure 14.11 shows the progress when calculating the measure.
Before the first iteration we assume that each node is equal. They
thus have all the same hub score and authority score, equal to one
– Figure 14.11(a). At each iteration, we sum all the incoming hub
scores of a node to determine its authority score. At the same time,
we sum all the outgoing authority scores of a node to obtain its
new hub score. We then normalize so that the maximum hub and
authority score is one. At the first iteration – Figure 14.11(b) – hub
and authority scores are equivalent to a normalized out- and in-
degree, respectively.
After a sufficient number of iterations – Figure 14.11(c) – the scores
stabilize. We can see that nodes with the same in-degree can have
different authority scores – the same holds for hub scores. Consider
the two nodes with in-degree four: one has the maximum score of
one, while the other has a score of 0.84. This is because the more

<!-- p.219 -->
node ranking
219
24 Tamara Kolda and Brett Bader. The
tophits model for higher-order web link
analysis. In Workshop on link analysis,
counterterrorism and security, volume 7,
pages 26–29, 2006
25 Ronny Lempel and Shlomo Moran.
Salsa: the stochastic approach for link-
structure analysis. ACM Transactions
on Information Systems (TOIS), 19(2):
131–160, 2001
26 Nan Lin. Foundations of social research.
McGraw-Hill Companies, 1976
27 Massimo Marchiori and Vito Latora.
Harmony in the small-world. Physica A:
Statistical Mechanics and its Applications,
285(3-4):539–546, 2000
28 Yannick Rochat. Closeness centrality
extended to unconnected graphs: The
harmonic centrality index. Technical
report, 2009
29 Paolo Boldi and Sebastiano Vigna. Ax-
ioms for centrality. Internet Mathematics,
10(3-4):222–262, 2014
30 Edith Cohen and Haim Kaplan.
Spatially-decaying aggregation over a
network. Journal of Computer and System
Sciences, 73(3):265–288, 2007
31 Raj Kumar Pan and Jari Saramäki.
Path lengths, correlations, and centrality
in temporal networks. Physical Review E,
84(1):016105, 2011
authoritative node has, on average, incoming connections from more
reputable hubs.
HITS is an important algorithm in the computer science portion of
the network analysis community. It was modified and extended in a
number of ways, notably to work on multilayer networks24, enabling
topic-dependent hub-authority scores. SALSA25 is also a related
method.
14.6
Harmonic
PageRank solves the problem of networks with multiple connected
components. This is a common problem to have: all centrality mea-
sures based on shortest paths or random walks are ill defined when
your network has pairs of unreachable nodes. This includes close-
ness, betweenness, reach, ... practically everything. But PageRank
and its teleportation trick is not the only way to deal with multiple
components.
The crux of the issue is that you cannot compare the closeness
centrality of two nodes from different connected components, be-
cause one might have a higher closeness simply because its connected
component is smaller. One approach to fix this issue is to consider
the component size in the measure. We want the desirable property
of saying that a central node in a large component is more impor-
tant than a central node in a smaller component. Lin’s centrality26
achieves this by multiplying the closeness centrality of a node by the
size of its connected component, which – incidentally – just means to
square the numerator:
LCv = (|Vv| −1)2/ ∑
u∈Vv
|Pvu|,
with Vv ⊆V here being the set of nodes part of the component in
which v resides.
Harmonic centrality represents another alternative which has
been discussed in many slight different variations and scenar-
ios27,28,29,30,31. In practice, you calculate the harmonic mean of
all distances – even those between unreachable nodes. Thus:
HCv = ∑
u
1
|Pvu|.
The harmonic centrality handles unreachable nodes properly,
based on the assumption that 1/∞= 0.
