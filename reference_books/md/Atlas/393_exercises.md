# XIII Visualization > Network Layouts > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 754-756. Cite as [Atlas/393_exercises.md p.N].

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

<!-- p.755 -->
network layouts
755
Visualize it using all three alternatives and motivate your answer
based on the result and the characteristics of the network.
3. Which network layout is more suitable to visualize the network at
http://www.networkatlas.eu/exercises/51/3/data.txt? Choose
between hierarchical, force directed, and circular. Visualize it using
all three alternatives and motivate your answer based on the result
and the characteristics of the network.

<!-- p.756 -->
Part XIV
Useful Resources
