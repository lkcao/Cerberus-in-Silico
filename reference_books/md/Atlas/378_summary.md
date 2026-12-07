# XIII Visualization > Node Visual Attributes > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 725-726. Cite as [Atlas/378_summary.md p.N].

<!-- p.725 -->
node visual attributes
725
Figure 49.17: A network with
fully transparent nodes, where
all the topological information
is conveyed by the edge colors.
broken. I present one in Figure 49.17. I’m not arguing that the figure
is a good visualization: what I’m saying is that being able to see the
nodes would not make much of a difference, especially since they do
not have attributes of interest. Rather, the visualization allows you to
see where different types of edges create red and green clumps, and
which edge type keeps the network together in which branches. And
how to deal with edge visual attributes is exactly the topic of the next
chapter.
49.4
Summary
1. The first visual attribute of nodes is their size. Usually, you want
to show quantitative attributes via size – the degree, the capacity,
etc. Be aware that you should always manipulate the area of the
node, which is what your viewer perceives. If your software only
allows you to control a node’s radius, keep in mind that your area
will change quadratically for each linear change of the radius.
2. Second, you can control a node’s color. Usually, this is for qualita-
tive attribute, e.g. community affiliation. Use no more than nine
distinct colors, from a perceptual-aware space (not RGB rainbows!).
3. Gradients can be used for quantitative attribute: diverging ones
for quantities with a clear midpoint – e.g. correlations –, otherwise
sequential ones for quantities going from zero to an arbitrary
maximum.
4. You can augment your nodes with additional visual elements.
Labels could be used – sparingly – and their size should be locked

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
