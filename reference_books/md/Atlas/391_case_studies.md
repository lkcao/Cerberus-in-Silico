# XIII Visualization > Network Layouts > Case Studies

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 750-754. Cite as [Atlas/391_case_studies.md p.N].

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

<!-- p.751 -->
network layouts
751
1
2
3
4
5
6
7
Figure 51.18: Network timeline
visualization of an SIS process.
The node’s line is red when the
node is infected (I) and blue
when it is susceptible (S). A con-
tagion happens probabilistically
when a red line joins a blue line,
when it happens the connection
is red. Note node 4 that gets
reinfected after recovering.
27 César A Hidalgo, Bailey Klinger,
A-L Barabási, and Ricardo Hausmann.
The product space conditions the
development of nations. Science, 317
(5837):482–487, 2007
28 Ricardo Hausmann, César A Hidalgo,
Sebastián Bustos, Michele Coscia,
Alexander Simoes, and Muhammed A
Yildirim. The atlas of economic complexity:
Mapping paths to prosperity. Mit Press,
2014
custom visualization, bending and breaking rules along the way. No
one should really follow your workflow, because it applies only to
your specific aim with your specific data. However, seeing some of
these examples could be helpful in making you realize that you are
not mad: sometimes you really do know better than everybody else.
The aim of this section is to empower you in being daring: try to look
at your data and your communication objective, and create your way
to bringing them together.
I touch on two examples I worked on. These are custom ways of
displaying a node-link diagram that I found useful. These node-link
diagrams have special configurations given the need to highlight
specific features of the networks they represent. Of course, there’s
much more out there, but these are two cases I’m familiar with.
Product Space
The Product Space27,28 is a popular example. The Product Space
is a network in which each node is a product that is traded among
countries in the global market. Two products are connected if the sets
of countries exporting them have a large overlap. The idea of this
visualization is to show you which products are similar to each other,
because if your country can make a given set of products, via the
Product Space it can figure out which are the most similar products it
should consider trying to export.
The original way to try and visualize the Product Space was a
simple force directed layout, as I show in Figure 51.19(a). However, as
I mentioned previously, the force directed layouts have this tendency
of forcing your networks on a sphere. This happens to work really
poorly in the case of the Product Space. The reason is that not all
products are the same. Some products are harder to export than
others. This is a key concept in the original research, known as
Economic Complexity.
This means that the Product Space has an inherent “direction”.
Countries want to move from simple to more complex products, as
the latter is a more rewarding category to be able to export. However,
the circle has no direction. It is a loop: you always get back to where

<!-- p.752 -->
752
the atlas for the aspiring network scientist
(a)
(b)
Figure 51.19: The Product
Space. (a) Classical force di-
rected layout. (b) Manually
adjusted linear force directed.
The node color is a product’s
Leamer category.
29 Eerily looking like an angel from
Neon Genesis Evangelion, with that
creepy head with multiple green eyes...
Am I the only one seeing it?
30 Stephen Kosack, Michele Coscia,
Evann Smith, Kim Albrecht, Albert-
László Barabási, and Ricardo Haus-
mann. Functional structures of us state
governments. Proceedings of the National
Academy of Sciences, 115(46):11748–11753,
2018
you started. The shape of the Product Space in Figure 51.19(a) does
not allow us to perceive the development path. That is why it is
necessary to stretch out the visualization as I do in Figure 51.19(b):
now the Product Space is a (complex, multidimensional) line29
and you can see that there is a clear direction going from right to
left, from less to more complex products. It is still a type of force
directed layout, but it needed to be customized to remove its inherent
circularity.
Cathedral
In another paper of mine, I analyze government networks30. My
nodes are government agencies and I establish edges between them
if the website of an agency has an hyperlink pointing to the website
of another agency. One key question is verifying if this network has
a hierarchical organization – see Chapter 33. One obvious way to
explore this question is visualizing the network and see if it looks like
a hierarchy. Unfortunately, the network is relatively large and dense.
So I need to come up with a custom layout. Such layout is useful to
visualize dense hierarchical networks, and thus can be considered as
an enhancement of the classical hierarchical layout presented earlier,
that works only for tree-like structures.
The first step is to group nodes into a 2-level functional classifica-
tion. This means to assign to each agency the function it performs
in the government. For instance, a school is part of the education
system (level 1 function) and of the primary & secondary education
(level 2 function). Or: a city government is part of general adminis-
tration (level 1 function) and of the municipal administration (level 2
function).
There are not many level 2 functions so I can collapse all agencies

<!-- p.753 -->
network layouts
753
into their level 2 function. Then I display these functions in a scatter
plot. On the x axis, I report the centrality of the level 1 function.
The most central level 1 function is in the middle and, as we get to
the edges of the visualization, we get to progressively less central
level 1 functions. Now, in this plot, each column contains all level
2 functions belonging to a specific level 1 function. On the y axis I
report the centrality of the level 2 function. Functions at the top are
more central than functions at the bottom. The result is in Figure
51.20. It looks like a nice hierarchy!
The attack you could do to this visualization is that it might
make any network look like a hierarchical network, no matter if
it is actually hierarchical or not. That is why I embed a small inset
in the top left corner. The network in the inset is the result of a
configuration model version of the original network: it has the same
number of nodes, edges, and the same degree distribution. The
connections are rewired randomly, destroying the hierarchy – if
any is present. When I apply the same layout strategy, I obtain the
visualization in the inset: there is not a trace of hierarchy any more!
This proves that the layout is not showing hierarchies where there are
none.
Figure 51.20: The triangular
two-level centrality plot I de-
scribe in the main text – image
by Kim Albrecht.

<!-- p.754 -->
754
the atlas for the aspiring network scientist
51.6
Summary
1. A network layout is an algorithm that determines where the
nodes of your network visualization should be in a 2D space. The
positions of the nodes are determined by the connections between
them.
2. The most common principle is the one of the force directed layout.
Nodes are charges of the same sign repelling each other and edges
are springs trying to keep connected nodes together. This layout
works for sparse networks with communities, whose topology fits
on a circle.
3. Specialized layouts exists for even sparser networks with a hierar-
chical organization. Circular layouts can work for denser networks,
provided that you use edge bends, bundling edges between nodes
located in the same regions of the circle.
4. Edge bends help in many layouts, particularly avoiding the cre-
ation of “ghost edges”. These happen when your network layout
places a node on top of an edge that is not connected to it, giving
the appearance that the node is part of a chain.
5. Node-link diagrams representing nodes as circles and edges as
lines are not the only solution. For very dense networks you can
show the network as a matrix, as a graph thumbnail via k-core
decomposition, or with a probabilistic layout associating a node to
a cloud of probability in space.
6. In many cases, your network will have a clear and unique message
that has never been visualized before. In those cases, you need to
bend rules and create a unique visualization serving your specific
communication objective.
51.7
Exercises
1. Which network layout is more suitable to visualize the network at
http://www.networkatlas.eu/exercises/51/1/data.txt? Choose
between hierarchical, force directed, and circular. Visualize it using
all three alternatives and motivate your answer based on the result
and the characteristics of the network.
2. Which network layout is more suitable to visualize the network at
http://www.networkatlas.eu/exercises/51/2/data.txt? Choose
between hierarchical, force directed, and circular. You might
want to use the node attributes at http://www.networkatlas.
eu/exercises/51/2/nodes.txt to enhance your visualization.
