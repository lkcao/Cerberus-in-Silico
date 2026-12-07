# X Communities > Hierarchical Community Discovery > Directed Communities

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 538-540. Cite as [Atlas/283_directed_communities.md p.N].

<!-- p.538 -->
538
the atlas for the aspiring network scientist
1
0.46
1
1
0.32
1
1
1
2 6 2 5
1
2 8
1
2 7
1
1 9
8
1 8
6
2 0
1 7
5
0.15
1
0.32
0.1
0.46
1
1
1
1
2 2
2 3
1 5
2 1
1 6
1 4
2 4
1 3
3 2 2 9
3 4
3 0
3 6
3 5
3 1
3 3
1
0.32
1
1
0.46
1
1
1
1
1
1
1
1
1
1
4
1 0 1 2
9
7
1 1
2
3
1
Figure 37.8: A likely HRG rep-
resentation of Figure 37.7. Pur-
ple nodes are internal nodes. I
label them according to their pi
probability, which is the num-
ber of edges between nodes in
the branches over all possible
number of edges between them.
If this sounds familiar, you’re not wrong. This looks like a special
hierarchical version of stochastic blockmodels. You are basically
assigning to each node pair a different pi probability of connecting,
depending on which is their most proximate common internal node
ancestor i.
At this point, finding the dendrogram that most likely fits the
data is just a choice of how you want to explore the space of all
possible dendrograms. In the original paper, authors use a Markov
chain Monte Carlo method, where each dendrogram is sampled
proportionally to its likelihood value.
Note that the dendrogram in Figure 37.8 is not the only possible
good description of Figure 37.7. For instance, I could have grouped
nodes 1 and 3 together, at the lowest level, rather than 1 and 2. The
resulting dendrogram would have been equally likely, and would
generate an equally good hierarchical representation.
37.3
Directed Communities
HRGs allow us to transition to a slightly different way of interpreting
hierarchical community discovery. HRGs still group communities
into super communities, but takes a more statistical approach rather
than applying a recursive merge/split operation. Pushing further
this idea, we can get to the scenario of directed community discovery:
to find communities in directed networks. Here we totally reject the
idea that we should group communities into super communities and
we simply establish that the communities we found organize in a
hierarchy. Some communities are at the bottom because they preva-
lently point to other communities – here pointing to is interpreted as

<!-- p.539 -->
hierarchical community discovery
539
14 Tiago P Peixoto. Ordered community
detection in directed networks. Physical
Review E, 106(2):024305, 2022
15 Darong Lai, Christine Nardini, and
Hongtao Lu. Partitioning networks
into communities by message passing.
Physical review E, 83(1):016115, 2011
being below in the hierarchy.
One approach14 is relatively similar to HRGs: we’re still doing a
degree corrected SBM. However, as Figure 37.9, our objective is not to
merge communities, but to figure out how to arrange them vertically
so that most links point upwards. Note how in Figure 37.9(b) all
edges going from one community to another always point upwards.
The algorithm will find the vertical positioning of the communities
most appropriate to guarantee this feature the best way it can. As a
result, you can consider the top community as the one dominating
the network, in a hierarchical fashion.
(a)
(b)
Figure 37.9: (a) A classical
community partition for a net-
work. The node color identifies
the node’s community. (b) A
hierarchy-aware directed com-
munity partition, using the
vertical dimension to show the
community’s ranking.
Of course, this is not the only way to intend directed community
discovery. I already showed you in Section 36.1 that you could use
(one of the many competing versions of) directed modularity to do
the job. In general, directed networks open the possibility of finding
communities with a logic that is different from the usual one based
on density. We might want to identify groups of nodes that follow a
certain pattern15. For instance, Figure 37.10(a) shows that nodes can
be grouped not because they connect to each other – in the classical
density case – but because they are pointed by (or point to) the same
nodes. In this case, red points to blue and blue points to green.
(a)
(b)
Figure 37.10: The node color
identifies the node’s community.
(a) A pattern-based directed
community partition. (b) A
flow-based directed community
partition.

<!-- p.540 -->
540
the atlas for the aspiring network scientist
This does not necessarily imply the hierarchical directionality we
just saw. You can have a headless flow-based pattern like in Figure
37.10(b) that still satisfies the definition I just gave, without allowing
you to find any hierarchical organization. In this case, blue points to
red, red to green and green to blue, so there’s no head to this cycling
pattern.
37.4
Density vs Hierarchy
Hierarchical community discovery poses some issues with our tradi-
tional community definition based on density. If there is a partition
with maximum internal density in the network, then a partition at
a different hierarchical level must have a lower density – by defini-
tion. Is that still a valid partition of the network? When you perform
hierarchical community discovery you’d say yes, and that would be
totally valid. There are valid analytic scenarios where you can divide
up a social network at multiple levels. For instance the example I
made at the beginning, dividing it up into a layman and scientific
community, and then breaking down the scientific community in
fields and subfields. But that is in direct contradiction with our
classical community definition.
This is particularly tricky since even modularity, which should be
defined as in direct correspondence with this density-based defini-
tion, actually disagrees with it. In other words, the density profile
changes differently from the modularity profile. When we group
everything in a community, there’s some density even if modularity
is zero (Figure 37.11(a)). At the top hierarchical level we have high
modularity but low internal density (Figure 37.11(b)). At the best
partition we have agreement (Figure 37.11(c)). But density is still high
even with low modularity for a partition that puts together connected
node pairs (Figure 37.11(d)).
37.5
Summary
1. You can find communities at different scales in a network. Mean-
ing that there are communities of nodes, communities of com-
munities, communities of communities of communities, and so
on. The process to find such structures is hierarchical community
discovery.
2. You can find hierarchical communities with either a top-down or
a bottom-up approach. In the bottom-up or merging approach,
you start with each node in its own community and then you
recursively merge communities optimizing a quality function.
