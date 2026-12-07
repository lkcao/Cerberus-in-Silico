# XIII Visualization > Network Layouts > Force-Directed

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 736-739. Cite as [Atlas/387_force_directed.md p.N].

<!-- p.736 -->
736
the atlas for the aspiring network scientist
2 Erkki Mäkinen. How to draw a
hypergraph. International Journal of
Computer Mathematics, 34(3-4):177–185,
1990
3 Naheed Anjum Arafat and Stéphane
Bressan. Hypergraph drawing by
force-directed placement. In International
Conference on Database and Expert
Systems Applications, pages 387–394.
Springer, 2017
4 Manlio De Domenico, Mason A Porter,
and Alex Arenas. Muxviz: a tool for
multilayer analysis and visualization of
networks. Journal of Complex Networks, 3
(2):159–176, 2015c
5 Fintan McGee, Mohammad Ghoniem,
Guy Melançon, Benoît Otjacques, and
Bruno Pinaud. The state of the art in
multilayer network visualization. In
Computer Graphics Forum, volume 38,
pages 125–149. Wiley Online Library,
2019
6 Jun Tao, Jian Xu, Chaoli Wang, and
Nitesh V Chawla. Honvis: Visualizing
and exploring higher-order networks.
In 2017 IEEE Pacific Visualization Sym-
posium (PacificVis), pages 1–10. IEEE,
2017
example of what I mean.
The aim of this chapter is to present a few of the classical network
layouts, trying to provide a rough guide on what should be used
when – although this is sometimes subtle and a matter of personal
preferences.
There is a general issue you should be aware of: the vast majority
of network layouts were developed with single layer networks in
mind. However, they are commonly used for tasks that go beyond
these types of networks. For instance, we will see that one common
layout principle is the force directed one. People have been applying
it to more complex structures such as hypergraphs2,3, or multilayer
networks4.
Unfortunately, there is not much visual research that I am aware
of in these subfields. How to visualize a hypergraph or a multilayer
network is a problem with its own challenges and they are both in
need of finding their own conventions. The conventions I used when
talking about these structures, specifically in Sections 7.2 and 7.3, are
a good starting point. Otherwise, you should check out some recent
surveys5.
Another entry in the “weird network types that we don’t really
know how to visualize” is high order networks – see Chapter 34. As
far as I know, HoNVis6 is the only technique occupying the high
order network visualization niche, so you might as well just read that
paper.
51.1
Force-Directed
By far, the layout you will see in network science papers most often
is the force directed layout. There are many variants of the same
basic principle, but here I’ll limit myself to explain the mechanics
underlying most of them, and provide four examples you can find
implemented in Cytoscape.
+
+
(a)
+
+
(b)
Figure 51.2: (a) Nodes behave
like particles of the same charge
repelling each other. (b) Edges
behave like springs, bringing
connected nodes together.
The basic principle underlying any force directed method is that
nodes should try to repel each other so that they do not overlap, as
you can see in Figure 51.2(a). However, connected nodes should be

<!-- p.737 -->
network layouts
737
7 Jeffrey Heer, Stuart K Card, and
James A Landay. Prefuse: a toolkit for
interactive information visualization.
In Proceedings of the SIGCHI conference
on Human factors in computing systems,
pages 421–430. ACM, 2005
8 Roland Wiese, Markus Ei-
glsperger, and Michael Kaufmann.
yfiles—visualization and automatic
layout of graphs. In Graph Drawing
Software, pages 173–191. Springer, 2004
9 Tomihisa Kamada and Satoru Kawai.
A simple method for computing
general position in displaying three-
dimensional objects. Computer Vision,
Graphics, and Image Processing, 41(1):
43–56, 1988
10 Ugur Dogrusoz, Erhan Giral, Ahmet
Cetintas, Ali Civril, and Emek Demir.
A layout algorithm for undirected
compound graphs. Information Sciences,
179(7):980–994, 2009
11 Thomas MJ Fruchterman and Ed-
ward M Reingold. Graph drawing by
force-directed placement. Software:
Practice and experience, 21(11):1129–1164,
1991
12 Ron Davidson and David Harel.
Drawing graphs nicely using simulated
annealing. TOG, 15(4):301–331, 1996
13 Arne Frick, Andreas Ludwig, and
Heiko Mehldau. A fast adaptive lay-
out algorithm for undirected graphs
(extended abstract and system demon-
stration). In International Symposium on
Graph Drawing, pages 388–403. Springer,
1994
closer to each other, to represent relatedness using spatial proximity.
The way this is usually implemented is to consider nodes to have the
same magnetic sign – creating the repulsive force. To bring connected
nodes together, edges are – rather than strings – springs. The spring
wants to be as short as possible and so it will pull connected nodes
close together – see Figure 51.2(b). Usually, springs are stronger than
the repelling charge force at long distances, but have a minimum
length, so that when the nodes are very close together they will
not overlap. Of course, as soon as you add more nodes to the mix
this gets pretty complicated, as nodes pull other nodes in different
directions and so springs overstretch, even if they’re stronger than
charges.
Different force-directed network layouts include Prefuse7, yFiles
organic8, regular9 and compound spring embedded10, Fruchterman-
Reingold11, simulated annealing12, GME13 and a bunch that I’m
probably forgetting. They’re all implemented in either Cytoscape
or igraph. They usually differ in the strength and length they give
to charges and springs, or in the strategy they apply to find the
configuration in which charges and springs are the least stressed, i.e.
the system has the minimal possible residual energy.
Of these, I provide a few visualizations of the typical results you’d
get in Cytoscape with its default parameters choices. They appear
to be quite similar, with a few differences. From the strongest to
the weakest charges: spring embedded (Figure 51.3(a)), Prefuse
(Figure 51.3(b)), yFiles organic (Figure 51.3(c)), and compound spring
embedded (Figure 51.3(d)).
Spring embedded (Figure 51.3(a)) tends to shoot nodes in the
stratosphere. It highlights clusters and central backbones better, but
nodes tend to overlap. Note how the purple community here looks
central. We’ll see it changing its relative position in the other layouts,
a sign that even different flavors of force directed can communicate
different messages about the centrality of nodes and/or communities.
Prefuse (Figure 51.3(b)) is the bread and butter of network visu-
alization. It isn’t particularly good, but works ok in most cases, and
tends to be computationally less expensive than the other force di-
rected alternatives. You will find Prefuse to be the default choice in
many cases, in Cytoscape for instance. It deploys a classical balance
between charges and springs. Note how the purple community isn’t
as central here as it was in Figure 51.3(a).
yFiles organic (Figure 51.3(c)) is very similar to Prefuse force
directed. It tends to cluster nodes a bit more snuggingly, usually
works a bit better for more complex networks than the one in Figure
51.3. It is my default choice, unless the network is too big, since the
yFiles organic algorithm has a higher computational complexity.

<!-- p.738 -->
738
the atlas for the aspiring network scientist
(a) Spring Embedded
(b) Prefuse
(c) yFiles organic
(d) Compound spring embedded
Figure 51.3: The same network
displayed with different flavors
of force directed layout. Node
colors are their communities,
node sizes are their degree.
Edge colors and sizes are pro-
portional to their betweenness
centrality.
Compound spring embedded (Figure 51.3(d)) is at the opposite
end of the spectrum when compared to spring embedded. It forces
nodes to be more or less equidistant from each other. It is a good op-
tion if the nodes are all more or less equivalent, but plays badly once
you have diverse node sizes. You can see a lot of nodes overlapping
in Figure 51.3(d).
My rule of thumb here is that, the more complex interconnections
you have the more you want your clusters – if you have any – to be
separated. So you would choose the spring embedded layout. On the
other hand, well balanced and separated clusters, with nodes more
or less on equal footing, will mean going to the opposite end of the
spectrum, to the compound spring embedded.
Note that Cytoscape’s implementation of layout algorithms is not
the most efficient. However, as most network plotting programs,
it will accept you to pass x and y coordinates as attributes of your
nodes, which you can use to display them. One trick is to calculate
the layout using a more efficient script – for instance igraph in R or
C – and then import the result in Cytoscape. Alternatively, remember
that you can have a force directed style layout even without applying
the force directed algorithm. Section 43.4 taught you how to use node
embeddings to determine the placement of nodes on a 2D space.
Force directed is a good choice for sparse to medium-sparse
networks. It works well when you have well defined clusters: any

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
