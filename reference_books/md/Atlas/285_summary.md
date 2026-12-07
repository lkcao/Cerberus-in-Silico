# X Communities > Hierarchical Community Discovery > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 540-541. Cite as [Atlas/285_summary.md p.N].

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

<!-- p.541 -->
hierarchical community discovery
541
Iterations
Modularity
Density
(a)
Iterations
Modularity
Density
(b)
Iterations
Modularity
Density
(c)
Iterations
Modularity
Density
(d)
Figure 37.11: The contrast be-
tween modularity and density
at different cuts in the hierarchi-
cal community organization: (a)
every node in the same commu-
nity; (b) sub-optimal high-level
partition; (c) optimal low-level
partition; (d) maximal density
but low modularity partition.
3. In the top-down or splitting approach, you start with the network
encapsulated in a single community and you recursively split it
following some guiding principle, e.g. removing the edges with
the highest betweenness.
4. The third alternative is to model your network as a hierarchical
system, and then find the hierarchical organization that is the most
likely explanation of your observed data.
5. Not all communities at all levels of the hierarchy maximize the
internal density and/or the external sparsity of your communities.
Thus, even if totally valid, hierarchical communities defy our
classical definition of communities based on edge density.
37.6
Exercises
1. Use the edge betweenness algorithm to find hierarchical commu-
nities in the network at http://www.networkatlas.eu/exercises/
37/1/data.txt. Since the algorithm has high time complexity,
perform only the first 10 splits. What is the split with the highest
modularity?
