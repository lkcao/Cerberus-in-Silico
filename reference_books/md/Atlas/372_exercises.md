# XII Holistic Network Analysis > Topological Distances > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 709-711. Cite as [Atlas/372_exercises.md p.N].

<!-- p.709 -->
topological distances
709
3
2
1
3
2
3
2
2
2
3
1
4
1
6
7
1
4
9
2
8
3
5
(a)
3
2
1
4
3
2
2
2
3
2
1
7
8
3
4
9
1
6
2
5
(b)
3.0
2.0
2.0
2.0
2.5
3.0
2.0
2.5
9
3
5
7
8
2
4
6
1
(c)
Figure 48.10: An example of
network fusion: (c) is the re-
sult of the fusion of (a) and (b).
Edge thickness proportional to
its weight.
their fusion as the complete genomic data.
48.4
Summary
1. In this chapter we explore different ways to estimate the similar-
ity/distance between the topologies of two networks: given two
graphs, quantitatively estimate how much of their topologies are
the same. Related applications are network alignment and fusion.
2. Network similarity can be done in many ways. One could com-
pare the global properties of the network such as degree distribu-
tion and clustering; or aggregate all the node pairwise similarities;
or estimate the number of edits needed to go from one network to
the other.
3. One can combine all those approaches in a holistic one, determin-
ing which elements of the similarities between networks are more
relevant, based on what the networks represent. Additionally, one
could see adjacency matrices as signals and calculate the mutual
information entropy between them.
4. Network alignment is the problem of finding a node-to-node
mapping between two networks. We hypothesize that the two
networks represent the connections between the same real world
entities and we need to re-identify them by looking exclusively at
the network topologies.
5. Network fusion is the process of taking multiple versions of the
same network and reconstructing the underlying structure. The
idea is that each observation might be noisy or incomplete, while
their combination should represent the ideal structure.
48.5
Exercises
1. Estimate the similarity between the networks at http://www.
networkatlas.eu/exercises/48/1/data1.txt, http://www.networkatlas.

<!-- p.710 -->
710
the atlas for the aspiring network scientist
eu/exercises/48/1/data2.txt, and http://www.networkatlas.
eu/exercises/48/1/data3.txt, by comparing their average degree,
average clustering coefficient, and density (average their absolute
differences). Which pair of networks are more similar to each
other?
2. Calculate the structural similarities of all pairs of nodes for all
pairs of networks used in the previous question. Derive a network
similarity value by averaging the node-node similarities. Since
the networks are aligned, the node-node similarity is the Jaccard
coefficient of their neighbor sets, and you should only calculate
them for pairs of nodes with the same id. Which pair of networks
are more similar to each other?
3. Calculate the graph edit distances between the networks used in
the previous questions. Remember that the networks are aligned,
thus you just need to iterate over nodes and compare their neigh-
borhoods. Which pair of networks are more similar to each other?
4. Fuse the three networks together to produce a consensus network.
You can keep an edge in the consensus network only if it appears
in two out of three networks – assume that their are aligned and
that nodes with the same id are the same node.

<!-- p.711 -->
Part XIII
Visualization
