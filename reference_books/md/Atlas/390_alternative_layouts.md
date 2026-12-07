# XIII Visualization > Network Layouts > Alternative Layouts

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 744-750. Cite as [Atlas/390_alternative_layouts.md p.N].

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

<!-- p.745 -->
network layouts
745
20 Michael Behrisch, Benjamin Bach,
Nathalie Henry Riche, Tobias Schreck,
and Jean-Daniel Fekete. Matrix reorder-
ing methods for table and network
visualization. In Computer Graphics
Forum, volume 35, pages 693–716. Wiley
Online Library, 2016
This is a default visualization scenario, as correlations are always
defined between any pair of nodes, and thus the network will be
complete.
Figure 51.12: A matrix view of
a nested network.
That is not to say that this is the only use case of a matrix visual-
ization. Even for sparser networks, sometimes a matrix is worth a
thousand nodes. Consider the case of nestedness (Section 32.4), a par-
ticular core-periphery structure for bipartite networks where you can
sort nodes from most to least connected. The most connected node
connects to every node in the network, while the least connected
nodes only connects to the nodes that everyone connects to. This
sort of linear ordering naturally lends itself to a matrix visualization.
While a node-link diagram would make a mess of such a core, ren-
dering the message difficult to perceive, a matrix view is deceptively
simple, as I show in Figure 51.12.
This case is a good example of the main problem in visualizing
networks as matrices: the order of the rows/columns you choose
is the most important thing. You should put your nodes in the se-
quence that highlights the crucial structural characteristics the best.
In the nestedness case, nodes are sorted by degree (or total incom-
ing weight sum). If your network has communities, you want to
have nodes next to their community mates. This creates the classical
block diagonal matrices. There are other criteria you might want to
consider20.
Hive Plots
The issue with all traditional node-link diagrams is that the posi-
tion in space of a node is arbitrary: it does not reflect its properties,
but it is just relative to its connections. As such, layouts are not re-
producible, because a small change in the initial conditions in the

<!-- p.746 -->
746
the atlas for the aspiring network scientist
21 Martin Krzywinski, Inanc Birol,
Steven JM Jones, and Marco A Marra.
Hive plots – rational approach to
visualizing networks. Briefings in
bioinformatics, 13(5):627–644, 2011
22 Vahan Yoghourdjian, Tim Dwyer,
Karsten Klein, Kim Marriott, and
Michael Wybrow. Graph thumbnails:
Identifying and comparing multiple
graphs at a glance. IEEE Transactions on
Visualization and Computer Graphics, 24
(12):3081–3095, 2018
placement of a single node will result in a completely different lay-
out. Hive plots21 try to fix these issues by providing a way to have a
deterministic node layout placement.
The idea is the following: first, the user determines a set of rules.
The aim of these rules is to divide nodes into classes. Nodes in the
same class will be grouped together on the same axis. Then, the user
selects a specific measure, which determines the position of a node
on that axis. The hive plot will then attempt to place the axes in such
a way to minimize edge crossings. If there are connections between
the nodes on the same axis, the axis will be duplicated in order to
avoid confusing loops.
(a)
(b)
Figure 51.13: (a) A graph where
I encode with colors the node
and edge types. (b) The hive
plot version of (a).
Figure 51.13 shows a simple example. In Figure 51.13(a) we have
three node types, which result in three axes in Figure 51.13(b). How-
ever, the blue nodes also connect to each other, and have more com-
plex connecting patterns with the other groups. Thus, we duplicate
the blue axis, meaning that we have a copy of it at slightly different
angles. The blue-blue links flow between the copies, and we divided
the connections between blue and other nodes as to minimize the
number of crossings.
The position of nodes on the axes is determined by the degree.
The nodes with high degree on each axis are the ones on top, sepa-
rated by the rest. The other nodes have all the same degree, so they
are grouped, although we separate them so that the nodes don’t over-
lap with each other. You can choose which measure to use for the
node positioning on the axis, you are not forced to use the degree.
Graph Thumbnails
Just like hive plots, also graph thumbnails22 aim to provide a de-
terministic layout, where two isomorphic graphs result in the same
visualization. In graph thumbnails, we decide to give up the ability
of analyzing local structures. We are not seeing each individual node:
the visualization is a summary of the graph’s global structure. The

<!-- p.747 -->
network layouts
747
23 Charles R Collins and Kenneth
Stephenson. A circle packing algorithm.
Computational Geometry, 25(3):233–256,
2003
idea is to dissect a graph into its main core components in a hierarchi-
cal fashion. Each core is then visualized as a circle, whose color tells
us its core level. You should use graph thumbnails when you need
to compare a large number of graphs in a compact way and you care
about the high-level organization of the graph as a whole, rather than
the meso-level communities – or the individual nodes.
The decomposition is done via the classical k-core detection – see
Section 14.7. Each connected component of a network is part of a 1-
core. Then, there could be multiple k-cores around the network. Each
k-core is represented as a circle, and it is nestled inside the (k −1)-core
that contains it.
(a)
(b)
Figure 51.14: (a) A graph and
its (b) graph thumbnail visual-
ization. The color of the circle
encodes the k value of the k-
core, while its size is (loosely)
proportional to the number of
nodes in that particular core.
Figure 51.14 shows an example. The graph in Figure 51.14(a)
has two communities. All nodes in the graph are part of the 1-core
because it’s a single connected component. Some nodes are not part
of the 2-core, but they are only the peripheral dangling ones: both
communities are part of the same 2-core. The communities split
when we consider the 3-core, that is why the second circle in the
graph thumbnail in Figure 51.14(b) contains two subcircles. The
smallest community only contains a 4-core, while the largest goes up
to a 6-core, explaining why the second circle goes to darker hues.
A disadvantage of the graph thumbnail visualization is that it
needs to apply a circle packing algorithm23. It is impossible to pack
circles efficiently inside other circles. In this specific example, both
the 1- and the 2-core circles are larger than they should be given the
number of nodes they contain. I needed to enlarge them, because
otherwise they could not contain properly the two 3-cores of the
network.

<!-- p.748 -->
748
the atlas for the aspiring network scientist
24 Christoph Schulz, Arlind Nocaj,
Jochen Goertler, Oliver Deussen,
Ulrik Brandes, and Daniel Weiskopf.
Probabilistic graph layout for uncertain
network visualization. IEEE transactions
on visualization and computer graphics, 23
(1):531–540, 2016
Probabilistic Layout
Following the same “we can’t visualize all nodes” philosophy of
graph thumbnails, we have probabilistic layouts24. This technique is
handy when you have a generic guess of where the nodes should be,
but you cannot draw them all. You should use such layouts especially
for very large graphs that you couldn’t visualize otherwise, because
they have too many nodes and/or edges.
The idea is as follows. First, you sample the nodes in your net-
work, taking only a few of them. Then you calculate their positions
using a deterministic force directed layout. You repeat the procedure
multiple times, obtaining, for each node, a good approximation of
where it should be. If you have nodes that you never sampled, you
can reasonably assume that they are going to be in the area surround-
ing their neighbors. Since you’re applying the algorithm to a sample,
this won’t take much time even if the original network was too large
to be analyzed in its entirety.
Now each node is associated to a spatial probability distribution,
much like elementary particles in quantum physics. You can assume
that, if the node is anywhere, it’ll be somewhere in the area where
its probability is nonzero. At this point, you can merge nodes whose
spatial probabilities overlap, by detecting and drawing a contour
containing them. You should then bend edges and smudge them as
well, to reflect the uncertainty of where their endpoints are.
(a) Original
(b) α = 0.01
(c) α = 0.7
Figure 51.15: A graph and
its probabilistic layouts, for
different levels of α.
You can specify a parameter α regulating how tight your smudges
should be. For low values of α, you get the quickest results at the
price of large uncertainties. When α ∼1, your smudges become
points, tightening up all nodes belonging to a smudge in the same
area. Figure 51.15 shows a toy example, for two levels of α.
Revealing Matrices
One key visualization technique is scatterplot matrices or SPLOMs.
When you have multiple variables in your dataset, you might be
interested in knowing which one correlates with which other. So you
can create a matrix where each row/column is a variable, and each

<!-- p.749 -->
network layouts
749
Figure 51.16: An example of
SPLOM visualization.
25 Maximilian Schich. Revealing matrices.
2010
cell contains the scatter plot of the row variable against the column
variable. Figure 51.16 shows an example.
The same visualization technique can be applied to networks. In
revealing matrices25, each row/column of your matrix is an entity.
Then, each cell of the matrix contains a bipartite network, where the
nodes of one type are the row entity and the nodes of the other type
are the column entity.
One defect of SPLOMs is that the main diagonal of the matrix is a
bit awkward. In it, the row variable and the column variable are the
same. Thus the scatter plot is meaningless, as it is the same variable
on the x and y axes: a straight line. One could modify it by showing
some sort of statistical distribution of the variable, but that would
mean breaking the axis consistency of the SPLOM. For this reason,
the main diagonal of a SPLOM is often omitted.
This defect does not apply to the revealing matrices visualization.
The main diagonal in this case is well defined: it is simply the direct
relationship between entities of the same type. Thus, it contains a
unipartite network per node type in your database.
Timelines
Temporally evolving networks are tricky to visualize. The most
natural thing you can do is to use animations, showing a state of
the network per frame, but that’s unsatisfying. First because you
can’t put them on a piece of paper. Second because you cannot have

<!-- p.750 -->
750
the atlas for the aspiring network scientist
26 Petter Holme and Jari Saramäki.
Temporal networks. Physics reports, 519
(3):97–125, 2012
an overview of the dynamics all at once; you need to wait for the
animation to play out and you might have forgotten what was in the
first frame by the time you get to the last.
There is one visualization technique I first saw in 201226 (but
it could be older) that changes fundamentally how we visualize a
network to show time in a more natural way. Figure 51.17 shows an
example.
1
2
3
4
5
6
7
6
5
4
3
2
1
7
3
4
5
6
7
1
2
4
5
6
7
1
2
3
Figure 51.17: A network time-
line visualization: nodes as
horizontal lines, edges as ver-
tical lines. Each shaded area
shows one snapshot and the
corresponding classical node-
link diagram visualization
below it.
In the figure a node becomes a horizontal timeline. Time flows
from left to right, as we normally assume by convention. When
two nodes are connected, we join the corresponding timelines with
a vertical line. So, in this visualization, a node is a horizontal line
and an edge is a vertical line. You can easily see in the figure that
nodes 1 and 4 have a high level of activity and node 7 is low activity,
something that might be tricky to do otherwise. You may argue that
this is a gimmick that only works for a handful of nodes and edges,
but so are node-link diagrams, so checkmate there.
One neat thing that this visualization allows you to do is to keep
track of events on the network. For instance, consider an SIS model –
which I show in Figure 51.18. From the figure you can already infer
that, once the disease is exclusively in node 2 it is trapped and has
nowhere to go in the future, because node 2 won’t interact with any
other node. This kind of inference might be harder and/or slower to
do visually with a different visualization.
51.5
Case Studies
As it often happens in data visualization, what you want to say with
your network visualization might not be supported by any standard
visualization technique out there. Sometimes, you need to craft a
