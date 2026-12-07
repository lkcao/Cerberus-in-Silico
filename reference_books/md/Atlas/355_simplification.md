# XII Holistic Network Analysis > Graph Summarization > Simplification

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 674-675. Cite as [Atlas/355_simplification.md p.N].

<!-- p.674 -->
674
the atlas for the aspiring network scientist
18 Zeqian Shen, Kwan-Liu Ma, and
Tina Eliassi-Rad. Visual analysis of
large heterogeneous social networks
by semantic and structural abstraction.
IEEE transactions on visualization and
computer graphics, 12(6):1427–1439, 2006
19 Cheng-Te Li and Shou-De Lin. Ego-
centric information abstraction for
heterogeneous social networks. In 2009
International Conference on Advances
in Social Network Analysis and Mining,
pages 255–260. IEEE, 2009
the graph to save every node or edge we can, regardless whether
we’re uncovering common patterns or not. The existence of M in the
compression category, instead, forces us only to perform an aggrega-
tion if it results in a leaner and more elegant M. As a consequence,
M itself is an important result of the procedure, because it contains
information about the common patterns you can find in your original
structure.
46.3
Simplification
In this class we group solutions that are the lovechildren of network
sampling (Chapter 29) and backboning (Chapter 27). The idea here is
not to create “super nodes” like in the previous two classes. Here, we
look at the original structure. However, we simplify it by removing
nodes and edges that we consider “unimportant”. Sampling and
backboning techniques can be considered simplification strategies
that are purely structural: they only use information coming from the
graph’s topology.
Daniel Craig
Tim Burton
Johnny Depp
Eva Green
Bernardo Bertolucci
Helena Bonham 
Carter 
Timur Bekmambetov
(a)
Helena Bonham 
Carter 
Johnny Depp
Eva Green
(b)
Figure 46.5: (a) An input graph:
directors (in blue) and actors
(in red) connected if they collab-
orated with each other. (b) Its
simplification via the selection
of only actor-type nodes di-
rectly connected to Tim Burton.
Those are not the only valid approaches. If the graph also has
metadata attached to nodes – or edges – we can exploit them. For
instance, Ontovis18 allows the simplification of the graph via the
specification of a set of attribute values we’re interested in studying.
For instance, the graph in Figure 46.5(a) can be simplified into the
one in Figure 46.5(b), if we’re only interested in knowing the rela-
tionships between actors (node type value) working with Tim Burton
(topology attribute).
Ontovis finds the best way to simplify the graph, primarily fo-
cusing on its visual characteristics when plotted in 2D: it is first
and foremost a visualization-aiding tool. Ontovis focuses on node
attributes, but one could also switch their focus to edges19.
Note, also, that another difference with sampling is that, in graph
simplification, we are not really interested in preserving any spe-
cific property of the original graph. This is, instead, a core focus of

<!-- p.675 -->
graph summarization
675
20 Surajit Chaudhuri and Umeshwar
Dayal. An overview of data warehousing
and olap technology. ACM Sigmod record,
26(1):65–74, 1997
21 Yuanyuan Tian, Richard A Hankins,
and Jignesh M Patel. Efficient aggre-
gation for graph summarization. In
Proceedings of the 2008 ACM SIGMOD
international conference on Management of
data, pages 567–580, 2008
22 Chen Chen, Xifeng Yan, Feida Zhu,
Jiawei Han, and S Yu Philip. Graph olap:
Towards online analytical processing on
graphs. In ICDM, pages 103–112. IEEE,
2008
23 Peixiang Zhao, Xiaolei Li, Dong Xin,
and Jiawei Han. Graph cube: on ware-
housing and olap multidimensional
networks. In Proceedings of the 2011 ACM
SIGMOD International Conference on
Management of data, pages 853–864, 2011
24 Ning Zhang, Yuanyuan Tian, and
Jignesh M Patel. Discovery-driven graph
summarization. In ICDE, pages 880–891.
IEEE, 2010
25 Kook Jin Ahn, Sudipto Guha, and
Andrew McGregor. Graph sketches:
sparsification, spanners, and subgraphs.
In SIGMOD-SIGACT-SIGAI, pages 5–14,
2012
26 Edo Liberty. Simple and deterministic
matrix sketching. In SIGKDD, pages
581–588, 2013
27 Mina Ghashami, Edo Liberty, and
Jeff M Phillips. Efficient frequent
directions algorithm for sparse matrices.
In SIGKDD, pages 845–854, 2016
network sampling.
Product
Place
Time
Full Database
Time
Place
Slice
Dice
Product
Place
Time
Drill
Product
Which products sold
when and where
Time and place of
all purchases across
all products
What sold when and
where, for a subset
of products, places,
& times
Which products
a place sold
Figure 46.6: An example of op-
erations on an OLAP database.
When not necessarily focusing on visualization, the simplifica-
tion approach uses a database metaphor to help the user navigate
between different “views” of the network data. A classical database
infrastructure is OLAP20, which stands for OnLine Analytical Pro-
cessing. In an OLAP database you have data that is inherently mul-
tidimensional, for instance sales can happen in different shops, at
different times, via different product categories, and customer classes,
etc. OLAP allows you to represent this with a “data cube” that you
can slice and dice to aggregate the dimensions. Figure 46.6 shows
you a visual representation of what different operations look like –
and mean.
Graph OLAP21,22,23 is fundamentally the same thing applied to
networks, using node/edge attributes and characteristics to drive the
simplification procedure. While traditional graph OLAP works best
with categorical node attributes, there are also ways to dice and slice
your graph using numeric attributes24, allowing you to also consider
node properties such as the degree.
Another related category of approaches is “graph sketches”25,26,27.
46.4
Influence Based
In influence-based summarization one is interested in having a sum-
marized graph in which influence events follow the same dynamics
as in the original graph. That is: if something is flowing through the
graph, percolating node to node, the percolation in the summarized
graph follows the same dynamics as in the original graph.
There are a few ways to wrap your head around this concept. I
feel that I can provide two very different approaches for you, that
should serve different types of understanding graph dynamics. The
