# VIII The Hairball > Network Backboning > Noise-Corrected

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 391-393. Cite as [Atlas/209_noise_corrected.md p.N].

<!-- p.391 -->
network backboning
391
Figure 27.11: An example of
hub dominance in the DF filter-
ing schema. Edge thickness is
proportional to the weight. We
check the same edge from both
perspectives (blue arrows).
15 Navid Dianati. Unwinding the hairball
graph: pruning algorithms for weighted
complex networks. Physical Review E, 93
(1):012304, 2016
16 Valerio Gemmetto, Alessio Cardillo,
and Diego Garlaschelli. Irreducible
network backbones: unbiased graph
filtering via maximum entropy. arXiv
preprint arXiv:1706.00230, 2017
17 Michele Coscia and Frank MH Neffke.
Network backboning with noisy data. In
2017 IEEE 33rd International Conference
on Data Engineering (ICDE), pages
425–436. IEEE, 2017
We check New York against a small town in the south, for instance
Franklington in Louisiana. Let’s say that New York’s connections, on
average, involve 10k travelers. The traveler traffic with Franklington
involves only 1k. This is way less than New York’s average so, when
we check this edge from New York’s perspective, we mark it for dele-
tion. However, on average, Franklington’s connections involve only
500 travelers. Thus, when we check the edge from Franklington’s
perspective, we will find it significant and so we will keep it.
Since you need one success out of the two attempts to keep the
edge, you end up with strong hubs connected to the entire net-
work, and few peripheral connections (hub-spoke structure, or core-
periphery, with no communities). In other words, the disparity filter
tends to create networks with high centralization (Section 14.8),
broad degree distributions, and weak communities. In many cases,
that is fine. For some other scenarios, we might want to consider an
alternative.
In summary, this means that the disparity filter ignores the
weights of the neighbors of a node when deciding whether to keep
an edge or not. There is a collection of alternatives15,16 that take this
additional piece of information into account and are thus less biased.
In this section I explained the disparity filter only in the case of
undirected networks. You can apply the same technique also for di-
rected networks. In this case, you need to make sure that you’re prop-
erly accounting for direction in your p-value calculation: the edge
must be significant either when compared to the out-connections of
the node sending the edge, or when compared to the in-connection
weights of the node receiving it.
27.6
Noise-Corrected
The noise-corrected (NC) approach attempts to fix the issues of the
disparity filter17. In spirit, it is very similar to it. However, the focus
is shifted towards an edge-centric approach: each edge has a different

<!-- p.392 -->
392
the atlas for the aspiring network scientist
threshold it has to clear if it wants to be included in the network.
The assumption is that an edge is a collaboration between the nodes.
It has to surpass the weight we expect given both nodes’ typical
connection strength. Again, we have to make sure that this difference
is statistically significant. Figure 27.12 depicts a simplification of the
method.
1
2
4
4
2
3
3
1
3
1.75 + 3.25 / 2
= 2.5
1+2+1+3 / 4
~1.75
4+4+3+2 / 4
~3.25
Figure 27.12: A schematic sim-
plification of Noise Corrected
network backboning. The edge
determines its customized
threshold by building an expec-
tation of the average connection
strength of its two nodes. If
its weight is higher than the
expectation in a statistically
significant way then the edge is
kept.
Formally speaking, the p-value of NC is calculated by looking at
the CDF of a binomial distribution. The observed value (number of
successes) is the weight of the edge wu,v, the number of trials is the
total sum of edge weights in the network ∑
u,v wu,v, and the probability
of success is given by:
pu,v =
∑
v′∈Nu
wu,v′ ×
∑
u′∈Nv
wu′,v
 
∑
u′,v′ wu′,v′
!2
.
So, in practice, we’re looking at the probability of having a weight
higher than wu,v in a binomial distribution with ∑
u,v wu,v trials and a
probability of success pu,v. Given that we use a binomial as a null
model, you can see that NC works only for discrete counts as edge
weights, because the binomial is a discrete distribution (Section
3.2). Moreover, all the elements here (wu,v, ∑
u,v
wu,v, and pu,v) are the
same in the perspective of u and v, thus this measure is u, v specific,
differently from the disparity filter. Of course, if your network is
directed, wu,v̸ = wv,u and you’ll get a different null expectation for
either direction of the edge, because the u, v edge is different from
the v, u edge.
In the mobility network example I used before, a way to under-
stand the difference between DF and NC is that, in NC, we require
both nodes to agree to keep the edge. So, in this case, the edge be-
tween Franklington and New York will not be kept, because New

<!-- p.393 -->
network backboning
393
York voted for deletion. If you attempt to create backbones with the
same number of edges, Franklington will end up connecting to its
local neighborhood, because those edges are more likely to be agreed
upon by all the smaller towns nearby our focus.
8
5
7
3
9
2
6
1
4
Figure 27.13: Different choices
between DF and NC backbon-
ing. Edge width is proportional
to its weight. Edge color: red
= selected by both DF and NC;
blue = DF only; purple = NC
only; gray = neither.
Figure 27.13 abstracts from our geographical example to show the
crux of the difference between DF and NC. DF favors the centraliza-
tion around a hub. NC favors the horizontal peripheral connections
which are the basis of the community structure of the network.
As you might expect, these methods exist because they give very
different results. It is up to you to decide which of their assumptions
best fits the network you are analyzing and the type of things you
want to say about the network. A naive threshold fixes the same
obstacle for all nodes no matter how strong, favoring the connections
of the hub; HSS can include weaker links if they’re the only path to a
node; DF is similar to naive, but can recognize important weak edges;
and NC overweights peripheries and communities: it is the most
punishing method for the central hubs.
27.7
Summary
1. Backboning is the process of removing edges in a network. Rea-
sons to do so span from a simple need of getting a sparser net-
work, to facilitate computation on large networks, to the removal
of connections that are not statistically significant. Most methods
are developed assuming weighted networks, although you could
apply some of them to unweighted networks as well.
2. One cannot simply establish a fixed threshold and remove all
edges with a weight lower than the threshold. Edge weights
usually distribute broadly and are correlated in different parts of
the network, both factors that make the naive threshold approach
not reasonable.
