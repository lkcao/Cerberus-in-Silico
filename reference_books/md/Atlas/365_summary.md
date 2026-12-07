# XII Holistic Network Analysis > Node Vector Distance > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 695-695. Cite as [Atlas/365_summary.md p.N].

<!-- p.695 -->
node vector distance
695
47.6
Summary
1. The node vector distance problem is the quest for finding a way
to estimate a network distance between two vectors describing
the degree of occupancy of the nodes in the network. If at time t
I occupy nodes 1, 2, and at time t + 1 I occupy nodes 3, 4, 5, how
much did I move in the network?
2. The Euclidean distance can be used to estimate distances between
vectors in a homogeneous space. Thus, a family of solution focuses
on “warping” the space so that it is described by the topology of
the network. At that point, you can use the Euclidean distance on
such a warped space.
3. Another family of solutions uses shortest paths: you calculate all
shortest paths between all nodes of origin and destination, and
you aggregate the results somehow. Alternatively, you can try to
find only those shortest paths minimizing the resulting distance.
4. You can add several constraints to the optimized shortest path
strategy. For instance, you could model a real infrastructure net-
work: nodes and edges have finite capacity.
5. Finally, you can use signal cleaning techniques. You can see
your network as describing sets of sensors that return correlated
results. Thus, two “signals” are far apart if they are reported by
uncorrelated sensors, which are not connected to each other.
6. You are not limited to calculating distances between node vectors.
One can also extend the basic concepts of variance and correlation
to the case in which the vector lives in the complex space defined
by a graph.
47.7
Exercises
1. Calculate the distance between the node vectors in http://www.
networkatlas.eu/exercises/47/1/vector1.txt and http://
www.networkatlas.eu/exercises/47/1/vector2.txt over the
network in http://www.networkatlas.eu/exercises/47/1/data.
txt, using the Laplacian approach. The vector files have two
columns: the first column is the id of the node, the second column
is the corresponding value in the vector. Normalize the vectors so
that they both sum to one.
2. Calculate the distance using the same data as the previous ques-
tion, this time with the average linkage shortest path approach.
Normalize the vectors so that they both sum to one.
