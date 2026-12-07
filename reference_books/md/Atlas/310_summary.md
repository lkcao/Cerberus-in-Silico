# X Communities > Multilayer Community Discovery > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 585-586. Cite as [Atlas/310_summary.md p.N].

<!-- p.585 -->
multilayer community discovery
585
data clustering algorithms from data mining. These algorithms
will simply take as input the adjacency matrix of the graph as if it
was an attribute table. The meaning of the communities found this
way would change, though: these are not any more nodes densely
connected to each other, but rather nodes connected to the same
neighbors (Section 39.4).
• Finally, as we saw in this chapter, we need to adapt density to the
multilayer case as well. However, this is necessarily an ambiguous
operation with multiple valid alternatives, as multilayer density
can be intended both in a “redundancy” and in a “complemen-
tary” sense.
The moral of this story is that you can intend “communities”
in complex networks in a thousand different ways. Performing
community discovery is not a neutral operation you would do like
adding two numbers. It is a complex problem that starts from the
question: what is a community for me? Or for my data? What am I
actually looking for? Just picking an algorithm because someone tells
you so, or because it is the most used, is guaranteed to misfire.
This is also why, if you encounter somebody who uncritically
tells you the classical definition or uses it in their paper without at
least a mention of these caveats, you should tell them they’re wrong,
otherwise Michele would have written these 100 pages for nothing.
40.6
Summary
1. Multilayer community discovery is the adaptation of community
discovery for networks with multiple edge types. The simplest
approach is to flatten the multilayer structure by collapsing all
layers into a weighted simple graph.
2. Alternatively, you can find communities using a non-multilayer
algorithm on each of your layers separately. Then, you would
merge the results.
3. One can adapt modularity to multilayer networks by adding a
term that takes into account the inter-layer connection strength,
binding the nodes in the communities across layers. There are
similar adaptations for random walks and label percolation ap-
proaches.
4. The concept of “multilayer density” is intrinsically ambiguous.
One could intend it as the requirement of all nodes connected
through all layers at the same time, or in a single different layer for
each node pair.

<!-- p.586 -->
586
the atlas for the aspiring network scientist
40.7
Exercises
1. Take the multilayer network at http://www.networkatlas.eu/
exercises/40/1/data.txt. The third column tells you in which
layer the edge appears. Flatten it twice: first with unweighted
edges and then with the count of the number of layers in which
the edge appears. Which flattening scheme returns a higher NMI
with the partition in http://www.networkatlas.eu/exercises/40/
1/nodes.txt? Use the asynchronous label percolation algorithm
(remember to pass the edge weight argument in the second case).
2. Using the same network, perform label percolation on each layer
separately. Build the |V| × |C| table, perform kMeans (setting k = 4)
on it to merge the communities. Does this return a higher NMI
when compared with the ground truth?
3. Calculate the redundancy of each community you found for the
previous exercises.
