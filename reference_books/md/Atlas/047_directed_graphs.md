# II Graph Representations > Basic Graphs > Directed Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 94-95. Cite as [Atlas/047_directed_graphs.md p.N].

<!-- p.94 -->
94
the atlas for the aspiring network scientist
3
1
2
5
4
(a)
3-4
1-2
4-5
2-4
3-5
1-4
(b)
Figure 6.4: (a) A graph. (b) Its
linegraph version.
8 Frank Harary, Robert Zane Norman,
and Dorwin Cartwright. Structural
models: An introduction to the theory of
directed graphs. Wiley, 1965
are attached to the same node in G. Figure 6.4 shows an example of
line graph. We’ll see how you can use line graphs to represent high
order relationships in Chapter 34, to find overlapping communities in
Chapter 38, and to estimate similarities between networks in Chapter
48.
6.2
Directed Graphs
Simple graphs are awesome. They allow you to represent a surpris-
ing variety of different complex systems. But they are not the end all
be all of network theory. There are many phenomena out there that
cannot be simply reduced to a set of nodes interacting through a set
of edges. Sometimes you really need to complicate stuff. In this and
in the next section we’re going to see two ways to enhance the simple
graph models. They all work in the same way: by slightly modifying
the definition of an edge. We’re going to see even more fundamental
reworkings of the simple graph model in Chapter 7.
The first thing we will do is realizing that not all relations are
reciprocal. The fact that I consider you as my friend – and I do, my
dear reader – doesn’t necessarily mean that you also consider me as
your friend – wow, this book is getting very real very fast. We can
introduce this asymmetry in the graph model. So far we said that
(u, v) is an edge and we implicitly assumed that (u, v) is the same as
(v, u). Directed graphs8 are graphs for which (u, v)̸ = (v, u).
In a message passing game, (u, v) – or u →v – means that node
u can pass a message to node v, but v cannot send it back to u. Di-
rected graphs introduce all sorts of intricacies when it comes to
finding paths in the network, a topic we’re going to dissect in Chap-
ter 10. The use of the arrow is a pretty straightforward metaphor to
indicate the lack of reciprocity: relationships flow from the tail to the
head of the arrow, not the other way around. It comes as no surprise,
then, that we can use the arrow to indicate a directed edge, as we
do in Figure 6.5(a). If E contains directed edges, we have a directed

<!-- p.95 -->
basic graphs
95
(a)
(b)
Figure 6.5: (a) A directed edge.
(b) A directed graph.
9 Alain Barrat, Marc Barthelemy, Ro-
mualdo Pastor-Satorras, and Alessandro
Vespignani. The architecture of complex
weighted networks. Proceedings of the
national academy of sciences, 101(11):
3747–3752, 2004a
10 Mark EJ Newman. Analysis of
weighted networks. Physical review E, 70
(5):056131, 2004a
graph – Figure 6.5(b).
Note that, in a directed graph (or digraph) representation, an edge
always has a direction. If two nodes have a reciprocal relationship,
convention dictates that we draw two directed edges pointing in the
two directions, to make such relationship explicit.
In general, when you have a directed graph G, you can calculate
its reverse graph by flipping all edge directions.
6.3
Weighted Graphs
Another way to make edges more interesting is realizing that two
connections are not necessarily equally important in the network.
One of the two might be much stronger than another. We are all
familiar with the concepts of “best friend” and “Facebook friend”.
One is a much more tightly knit connection than the other.
For this reason, we can add weights to the edges9,10. A weight is
simply an additional quantitative information we add to the connec-
tion. A possible notation could be (u, v, w): nodes u and v connect
to each other with strength w. So our graph definition now changes
to G = (V, E, W), where W is our set of possible weights. W is prac-
tically always included in the set of real numbers, and most of the
times in the set of real positive numbers – i.e. W ⊆R+. Now we have
a weighted graph.
2
1
3
3
5
Figure 6.6: A weighted graph.
The weight of the edge dictates
its label and thickness.
Graphically, we usually represent the weight of a connection
either by labeling the edge with its value, or simply by using visual
elements such as the line thickness. I do both things in Figure 6.6.
Edge weights can be interpreted in two opposite ways, depending
on what the network is representing. They can be considered the
