# IV Centrality > Node Ranking > Harmonic

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 219-220. Cite as [Atlas/113_harmonic.md p.N].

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

<!-- p.220 -->
220
the atlas for the aspiring network scientist
32 Stephen B Seidman. Network structure
and minimum degree. Social networks, 5
(3):269–287, 1983
33 Vladimir Batagelj and Matjaz Zaver-
snik. An o (m) algorithm for cores
decomposition of networks. arXiv
preprint cs/0310049, 2003
14.7
k-Core
When it comes to node centrality, one common term you’ll hear
thrown around is one of “core” node. This is usually a qualitative
distinction – see Chapter 32, but sometimes we need a quantitative
one. With k-core centrality we look for a way to say that a node
is “more core” than another. A k-core in a network is a subset of
its nodes in which all nodes have at least k connections to each
other32. A connected component of a network is always a 1-core:
each node in the component has at least one connection to the rest
of the component. In a 2-core, each node must have at least two
connections to the other nodes in the 2-core.
One can easily identify the k-core of a network via the k-core
decomposition algorithm33. In Figure 14.12 we represent a stylized
version of it. Figure 14.12(a) shows the original network.
(a)
1
(b)
1
1
(c)
2
2
1
1
2
(d)
3
2
3
1
2
2
3
1
3
3
3
(e)
Figure 14.12: The steps to de-
termine the k-core value for
each node in the network. (a)
The starting network. (b-e) The
steps of the algorithm.
The first step is identifying the nodes with degree one. They
are labeled as part of the 1-core of the network, and removed from
the structure. – Figure 14.12(b). We need to apply this step recur-
sively: there could be nodes that originally had degree two, but now
have lower degree because we removed one of their neighbors (or
both!). Also these nodes are part of the 1-core of the network – Figure
14.12(c).
Once the minimum degree in the network is higher than one we
can proceed to the next phase. In this phase we identify the nodes
that are part of the 2-core of the network. These are, unsurprisingly,
the nodes with degree two – and all nodes whose degree lowers to
two or less once we remove their neighbors during this step (Figure
14.12(d)). We continue the procedure to detect 3-, 4-, ..., k-cores until
there are no remaining nodes in the network – Figure 14.12(e).
Note that the k-core decomposition approach is only the most
famous among many similar which define a structure of interest and
