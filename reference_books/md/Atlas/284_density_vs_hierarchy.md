# X Communities > Hierarchical Community Discovery > Density vs Hierarchy

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 540-540. Cite as [Atlas/284_density_vs_hierarchy.md p.N].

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
