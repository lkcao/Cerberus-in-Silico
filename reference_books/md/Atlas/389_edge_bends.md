# XIII Visualization > Network Layouts > Edge Bends

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 741-744. Cite as [Atlas/389_edge_bends.md p.N].

<!-- p.741 -->
network layouts
741
Figure 51.6: A circular layout.
14 Danny Holten. Hierarchical edge
bundles: Visualization of adjacency
relations in hierarchical data. IEEE
Transactions on visualization and computer
graphics, 12(5):741–748, 2006
15 Danny Holten and Jarke J Van Wijk.
Force-directed edge bundling for graph
visualization. In Computer graphics forum,
volume 28, pages 983–990. Wiley Online
Library, 2009
16 Emden R Gansner and Yehuda
Koren. Improved circular layouts.
In International Symposium on Graph
Drawing, pages 386–398. Springer, 2006
the communities, and clearly points at how many and where the
inter-community connections are. In a force directed layout, these
connections would stretch long and be forced in the background of
denser areas, with the effect of being difficult to appreciate. However,
the real kicker for circular layouts happens when you consider the
use of an additional visual feature: edge bends.
51.3
Edge Bends
The default choice in network layouts up until recently was to show
edges as straight lines. However this is usually not pleasing visually.
Go back to Figure 51.3(a) and you will feel how clunky the long thick
edges feel. People started playing with edge bends and discovered
that they can solve a series of other problems, rather than being a
simple cosmetic enhancement.
The first strategy to bend your edges is to bundle together the
ones coming/going from/to more or less the same part of the net-
work14,15. This is extremely useful for the very dense networks in
circular layouts I teased at the end of the previous section16. Con-
sider Figure 51.7(a): here the circular layout isn’t helping us much
in making sense of this extreme density. However, once we bundle
edges in Figure 51.7(b), we obtain a much clearer idea of what is go-
ing where. Sure, the visualization is still complex and it is still hard
to tell which nodes are connected to which other. However, that is a
much better situation than the alternative visualization you would
get from a force directed without edge bends. Figure 51.7(c) is my
proof.

<!-- p.742 -->
742
the atlas for the aspiring network scientist
(a)
(b)
(c)
Figure 51.7: The same network
displayed with different layouts:
(a) circular with no bends, (b)
circular with edge bundling, (c)
Prefuse force directed.
17 Benjamin Bach, Nathalie Henry Riche,
Christophe Hurter, Kim Marriott, and
Tim Dwyer. Towards unambiguous
edge bundling: Investigating confluent
drawings for network visualization.
IEEE transactions on visualization and
computer graphics, 23(1):541–550, 2016
You can use edge bundling in other layouts too. Usually this will
reduce clutter and make your visualization clearer and easier to
parse. For instance, in a force directed layout communities will re-
duce to flower bouquets where all connections collapse in the same
point. See Figure 51.8(a) for an example. This is as if the community
is a hyperedge connecting all the nodes that it groups. This is not ex-
actly the full topological information in the network, but oftentimes it
is an acceptable approximation.
A hierarchical network layout benefits from edge bends as well –
see Figure 51.8(b). This is because it is difficult to display hierarchies
in a tight space, they tend to grow horizontally and vertically. With
edge bends you can make your edges take a slightly longer route
which increases the picture’s readability. Of course, a bend can
decrease the readability if you are then unable to clearly distinguish
which edge goes where in a bundle. So there are techniques to make
this distinction17.
Bending edges helps in a second scenario. When squeezing com-
plex multidimensional structures, such as dense networks, onto a
two dimensional plane, you’ll often have no good placement choice
for your nodes and edges. In many cases this is just awkward and
displeasing to the eye, but in many others it can create problems and
untruthful visualizations. The most dreaded case you should avoid at
all cost is ghost edges.
Consider Figure 51.9. Suppose we know that the network’s topol-
ogy involving those three nodes is on the left. Node 1 is connected
to node 2 which is connected to node 3 in a chain. However, these
three nodes don’t live in a vacuum. There are thousands of other
nodes and edges around them, pulling and pushing them in different
directions. After a few layouts, you might not notice that your three
nodes ended up in the configuration to the right.

<!-- p.743 -->
network layouts
743
(a)
(b)
Figure 51.8: Edge bundles
in (a) force directed and (b)
hierarchical network layouts.
1
2
3
(a)
1
2
3
(b)
Figure 51.9: A scenario in
which you might create ghost
edges.
18 Tim Dwyer, Kim Marriott, and
Michael Wybrow. Integrating edge
routing into force-directed layout.
In International Symposium on Graph
Drawing, pages 8–19. Springer, 2006
Seeing that configuration, a viewer would instantly assume that
node 1 is connected to both node 2 and 3, without a connection
between the latter two. This, as we know, is wrong. Worse still,
there’s no way by looking at the configuration to the right to know
what really is going on between these three nodes. It might be that
node 1 is not connected to either of those, and ended up there by
accidents of your layout. Or that could be a squeezed triangle. Or it
might be even true that the three nodes are not connected at all to
each other, and that’s just a long edge connecting two other nodes
out of sight. There are so many ways to lie in a 2D network layout –
whether you do it accidentally or on purpose.
Edge bends can partially save you. In particular, the trick is to use
organic or orthogonal edge routing18, implemented by yFiles. To
know what it looks like, consider Figure 51.10. In the figure, there
are many cases in which the vanilla force directed layout would pass
a straight edge across the nodes. As it happens, some of those cases
were actually two edges with a node in between. The organic edge
router would not change the edge shape in that case. But some edges
get a dramatically evident bend, because the vanilla force directed
would make you believe they connected nodes while, in reality, they
did not.

<!-- p.744 -->
744
the atlas for the aspiring network scientist
Figure 51.10: A force directed
layout with organic edge rout-
ing.
19 If your network is this dense and also
unweighted, consider changing job.
51.4
Alternative Layouts
In this section, we break the assumption that nodes are circles and
edges are lines. We try to find weird ways to summarize the network
topology in a way that is more compact and compelling.
Matrix Layouts
What’s the last resource for networks in which the density is too high
even for a circular layout plus edge bundles? If your network is so
dense, then you don’t have a network: you have a matrix and you
should visualize it as such. In these cases, what matters more is not
really which area is denser than which other, but which blocks of
nodes have connections with higher and lower weights.19
(a)
(b)
Figure 51.11: (a) A matrix view
of a network with progressive
edge weights. (b) A matrix
view of a network with diver-
gent edge weights, such as
correlations.
Color scales should be chosen depending whether your edge
weights are defined as progressive or divergent. The first case, in
Figure 51.11(a), is the classical case of an edge indicating the intensity
of the connection between two nodes, or the cost of edge traversal.
The second case, in Figure 51.11(b), is a classical correlation network.
