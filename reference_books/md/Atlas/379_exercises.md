# XIII Visualization > Node Visual Attributes > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 726-727. Cite as [Atlas/379_exercises.md p.N].

<!-- p.726 -->
726
the atlas for the aspiring network scientist
with the node’s area size. You can use pie charts and icons to
embed additional information on the nodes.
49.5
Exercises
1. Import the network at http://www.networkatlas.eu/exercises/
49/1/data.txt, calculate the nodes’ degrees and use them to set
the node size. Make sure you scale it logarithmically. This can be
performed entirely via Cytoscape. (The solution will be provided
as a Cytoscape session file)
2. Import the community information from http://www.networkatlas.
eu/exercises/49/2/nodes.txt and use it to set the node color.
(The solution will be provided as a Cytoscape session file)

<!-- p.727 -->
50
Edge Visual Attributes
When it comes to edge visual attributes, most of the things already
mentioned for nodes in Chapter 49 still apply. So this is going to be
mostly a recap, with a few additional warnings.
50.1
Classical Visual Elements
Size
The equivalent for edges of node size is the thickness. As in the
previous case, this is mostly for quantitative attributes on edges. The
most trivial one is the edge’s weight: heavy edges usually appear to
be more thick. Another common use case is to put edge betweenness
as the determinant of the edge thickness. This works well when used
in conjunction with nodes sizes following the same semantics. It
gives a sense of balance to the visualization, so you can see which
edges are contributing to the node’s centrality. Figure 50.1 shows an
example.
Figure 50.1: In this network the
edge thickness is proportional
to its edge betweenness value.
The node size is proportional to
the node betweenness.
Just like node betwenness, also edge betweenness is unevenly
distributed across edges. And, as you already saw, typically edge
weights distribute equally broadly – see Chapter 27 for a refresher.
So you have to apply the same pseudo log scaling for edge thickness
as you did for node size. Lines are considered one dimensional,
so you shouldn’t worry too much about the square area problem I
mentioned for node sizes. It will start to be a problem only if your
edges are so large that your eyes start interpreting lines as rectangles,
at which point they’re probably already too large!
