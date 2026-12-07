# XII Holistic Network Analysis > Topological Distances > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 709-709. Cite as [Atlas/371_summary.md p.N].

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
