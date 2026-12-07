# II Graph Representations > Extended Graphs > Dynamic Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 113-116. Cite as [Atlas/056_dynamic_graphs.md p.N].

<!-- p.113 -->
extended graphs
113
32 Soon-Hyung Yook, Hawoong Jeong,
A-L Barabási, and Yuhai Tu. Weighted
evolving networks. Physical review letters,
86(25):5835, 2001
33 Alain Barrat, Marc Barthélemy, and
Alessandro Vespignani. Weighted
evolving networks: coupling topology
and weight dynamics. Physical review
letters, 92(22):228701, 2004b
34 Petter Holme and Jari Saramäki.
Temporal networks. Physics reports, 519
(3):97–125, 2012
35 Vincenzo Nicosia, John Tang, Cecilia
Mascolo, Mirco Musolesi, Giovanni
Russo, and Vito Latora. Graph metrics
for temporal networks. In Temporal
networks, pages 15–40. Springer, 2013
36 Naoki Masuda and Renaud Lam-
biotte. A Guidance to Temporal Networks.
World Scientific, 2016
what they are. On the other hand, a hyperedge with four nodes
only contains those four nodes, it does not logically contain any
three-node hyperedge – unless that specific three-node hyperedge is
explicitly coded as part of the data, but it is a wholly separate entity.
In the paper writing example, four people writing a paper make a
four-node hyperedge, but only a different paper with three of those
authors will generate a hyperedge contained in it – while a 3-simplex
will naturally contain all 2-simplices with no extra paper.
A simplicial complex – a network with simplices – has a di-
mension: the largest dimension of the simplices it contains. The
simplicial complex in Figure 7.9 has dimension 3. A facet of a sim-
plicial complex is a simplex that is not a face of any other larger
simplex. The facets in the simplicial complex of Figure 7.9 are:
[{1, 2}, {1, 3}, {2, 3, 4}, {4, 5}, {4, 6, 7, 8}]. The sequence of facets of
a simplicial complex fully distinguishes it from any other simplicial
complex. Just like with uniform hypergraphs, we can also have pure
simplicial complexes, which are complexes that contain only facets
of the same dimension. Figure 7.9 is not pure because it has facets of
dimension three, two and one. Figure 7.10(d) is a 3-pure simplicial
complex, because it only contains a simplex of dimension three. If
you were to ignore all simplices and analyze the network without
them, you’d be working with the skeleton of the simplicial complex.
In practice, any network is a skeleton of one or more simplicial com-
plexes.
Simplicial complexes are one of the main ways to analyze high-
order interactions in networks, and so we’re going to look at them
extensively in Chapter 34.
7.4
Dynamic Graphs
Most networks are not crystallized in time. Relationships evolve: they
are created, destroyed, modified over time by all parties involved.
Every time we use a network without temporal information on its
edges, we are looking at a particular slice of it, that may or may not
exist any longer.
For many tasks, this is ok. For others, the temporal information is
a key element. Imagine that your network represents a road graph.
Nodes are intersections, and edges are stretches of the street con-
necting them. Roadworks might cut off a segment for a few days. If
your network model cannot take this into account, you would end up
telling drivers to use a road that is blocked, creating traffic jams and
a lot of discomfort. That is why you need dynamic – or temporal –
networks32,33,34,35,36.
Consider Figures 7.11(a) to (d) as an example. Here, we have a

<!-- p.114 -->
114
the atlas for the aspiring network scientist
(a) t = 1
(b) t = 2
(c) t = 3
(d) t = 4
Figure 7.11: An example of
dynamic network. Each figure
represents the same network,
observed at different points in
time.
social network. People are connected only when they are actually
interacting with each other. We have four observations, taken at
four different time intervals. Suppose that you want to infer if these
people are part of the same social group – or community. Do they?
Looking at each single observation would lead us to say no. In each
time step there are individuals that have no relationships to the rest
of the group. Adding the observations together, though, would create
a structure in which all nodes are connected to each other. Taking
into account the dynamic information allows us to make the correct
inference. Yes, these nodes form a tightly connected group.
In practice, we can consider a dynamic network as a network with
edge attributes. The attribute tells us when the edge is active – or
inactive, if the connection is considered to be “on” by default, like
the road graph. Figure 7.12 shows a basic example of this, with edges
between three nodes.
A
B
B
C
A
C
Time
Figure 7.12: An example of dy-
namic edge information. Time
flows from left to right. Each
row represents a possible po-
tential edge between nodes A,
B, and C. The moments in time
in which each edge is active are
represented by gray bars.
More formally, our graph can be represented as G = (G1, G2, ..., Gn),
where each Gi is the i-th snapshot of the graph. In other words,
Gi = (Vi, Ei), with Vi and Ei being the set of nodes and edges active
at time i.
How do we deal with this dynamic information when we want
to create a static view of the network? There are a four standard
techniques.
• Single Snapshot – Figure 7.13(a). This is the simplest technique. You
choose a moment in time and your graph is simply the collection
of nodes and edges active at that precise instant. This strategy
works well when the edges in your network are “on” by default.

<!-- p.115 -->
extended graphs
115
A
B
C
A
B
C
A
B
C
A
B
B
C
A
C
Time
(a) Single Snapshot.
A
B
C
A
B
C
A
B
C
A
B
B
C
A
C
Time
(b) Disjoint Windows.
A
B
C
A
B
C
A
B
C
A
B
B
C
A
C
Time
(c) Sliding Windows.
A
B
C
A
B
C
A
B
C
A
B
B
C
A
C
Time
(d) Cumulative Windows.
Figure 7.13: Different strategies
for converting dynamic edges
into a graph view.
It risks creating an empty network when edges are ephemeral
and/or there are long lulls in the connection patterns, for instance
in telecommunication networks at night.
• Disjoint Windows – Figure 7.13(b). Similar to single snapshot. Here
we allow longer periods of time to accumulate information. Dif-
ferently from the previous technique, no information is discarded:
when a window ends, the next one begins immediately. Works
well when it’s not important to maintain continuity.
• Sliding Windows – Figure 7.13(c). Similar to disjoint windows, with
the difference that we allow the observation periods to overlap.
That is, the next window starts before the previous one ended.
Works well when it is important to maintain continuity.
• Cumulative Windows – Figure 7.13(d). Similar to sliding windows,
but here we fix the beginning of each window at the beginning
of the observation period. Information can only accumulate: we
never discard edge information, no matter how long ago it was
firstly generated. Each window includes the information of all

<!-- p.116 -->
116
the atlas for the aspiring network scientist
previous windows. Works well when the effect of an edge never
expires, even after the edge has not been active for a long time.
Note how these different techniques generate radically different
“histories” for the network in Figure 7.13(a) to (d), even when the
edge activation times are identical.
7.5
Attributes on Nodes
Earlier I defined what a bipartite network is: a network with two
node types and edges connecting exclusively nodes of unlike type.
You could consider the node type as a sort of binary attribute on the
node. Once you make the step of adding some metadata to the nodes,
why stopping at just two values? And why constraining how edges
can connect nodes depending on their attributes? Welcome to the
world of node attributes!
A
A
A
A
A
B
B
B
B
(a)
3
5
2
4
4
3
4
4
3
(b)
Figure 7.14: (a) A network with
qualitative node attributes,
represented by node labels
and colors. (b) A network with
quantitative node attributes,
represented by node labels and
sizes.
Here we do not have the requirement of only establishing edges
between nodes with unlike attribute values. Moreover the attributes
don’t have to be binary. They also don’t have to be qualitative at all
(as in Figure 7.14(a)): they can be quantitative, as in Figure 7.14(b).
For instance, the number of times a user logged into their social me-
dia profile. Finally, nodes can have an arbitrary number of attributes
attached to them, not just one.
Consider for instance a trade network. The nodes in this network
are the various countries. They connect together if one country ex-
ports goods to another. We can have multiple quantitative attributes
on each country. For instance, it can be its GDP per capita, its pop-
ulation, its total trade volume. On the other hand, we can also put
countries in different categories: in which world region are they lo-
