# XIII Visualization > Network Layouts > Other Node-Link Layouts

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 739-741. Cite as [Atlas/388_other_node_link_layouts.md p.N].

<!-- p.739 -->
network layouts
739
additional density coming from quasi-cliques is well handled because
the nodes will bunch up in a ball together no matter what. Problems
arise when the additional density comes from interconnections
spanning across clusters. Also, it tends to fit your network onto a
virtual sphere: its layouts tend to be circular. This is not always the
best choice, as some networks are going to fit different shapes better.
51.2
Other Node-Link Layouts
Hierarchical
If force directed and its variants are a good default choice, they are
not the only way to display your networks. As I concluded in the
previous section, they have some pretty limited use cases. What
happens when we go out of those use cases?
(a) yFiles organic
(b) yFiles tree
(c) yFiles radial
Figure 51.4: The same network
displayed with different layouts,
force directed and hierarchical.
The first scenario we consider is the one of extremely sparse
networks. In that case you can obviously use force directed. However,
it can arguably be not the better choice. Consider Figure 51.4(a): even
for this extremely sparse graph, the layout still manages to have
many awkward node-edge overlaps. This is because very sparse
networks are similar to trees, and a tree hardly fits the assumption
of a circular layout. A tree has a root and leaves, thus a inherent top-
down flow, which doesn’t fit well the “in-out” flow of a circle (from
the center to the circumference).
In this case you want to use a tree layout as I show in Figure
51.4(b). A popular variant would be a radial layout – Figure 51.4(c).
The radial layout is a compromise that still respects the tree-like
structure of sparse graphs and, at the same time, has a force-directed
“in-to-out” flavor to it.
As soon as your network becomes more dense than a quasi-tree,
you should probably stop considering the hierarchical layouts. In

<!-- p.740 -->
740
the atlas for the aspiring network scientist
(a)
(b)
Figure 51.5: (a) A dense net-
work still manageable with
a hierarchical layout. (b) An
example of a network too com-
plex to be displayed with a
hierarchical layout
some extreme cases they can work, if you want to highlight some
specific messages. For instance, I would not use it for the network
in Figure 51.5(a), but I can see how it can communicate something
about the clusters of the network. The layout manages to put nodes
in the same community in the same column, showing how some
communities have stronger – darker, thicker – connections than
others. However, a non-trivial number of nodes and edges would
make you network visualization completely unintelligible, as it
happens in Figure 51.5(b).
Circular
A second scenario to consider is the case of an extremely dense
network. The network could be so dense, that the force directed is
not able to pull nodes apart and show structure. In this case, the first
step of the solution involves considering a layout that might not seem
the best for the job, but has a few tricks up its sleeve: the circular
layout. Which is exactly what it sounds: it places nodes on a circle,
equidistant from one another.
The first part of the trick in using circular layouts is not to display
the nodes in a random order, but choosing an appropriate one. Ide-
ally, you want to place nodes in bunches such that most connections
happen across neighbors. Usually this is achieved by identifying the
nodes’ attribute which groups them best. You can also run a custom
algorithm deciding the order and then provide that as the attribute
for the circular layout.
Figure 51.6 shows an example. In the figure you can see that the
layout still works: it shows how most connections remain within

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
