# XII Holistic Network Analysis > Topological Distances > Network Fusion

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 708-709. Cite as [Atlas/370_network_fusion.md p.N].

<!-- p.708 -->
708
the atlas for the aspiring network scientist
6
1
4
3
2
5
(a)
1
2
3
...
2
2
4
...
1
1
2
...
1
1
1
...
0
0
1
...
Node
(b)
Figure 48.9: (a) A graph. (b) A
node-motif table, counting how
many times each node is part of
a given motif.
41 Vikram Saraph and Tijana Milenkovi´c.
Magna: maximizing accuracy in global
network alignment. Bioinformatics, 30(20):
2931–2940, 2014
42 Lars Kai Hansen and Peter Salamon.
Neural network ensembles. IEEE
transactions on pattern analysis and
machine intelligence, 12(10):993–1001,
1990
43 Sung-Bae Cho and Jin H Kim. Mul-
tiple network fusion using fuzzy logic.
IEEE Transactions on Neural Networks, 6
(2):497–501, 1995
44 Xianzhi Du, Mostafa El-Khamy,
Jungwon Lee, and Larry Davis. Fused
dnn: A deep neural network fusion
approach to fast and robust pedestrian
detection. In 2017 IEEE winter conference
on applications of computer vision (WACV),
pages 953–961. IEEE, 2017
45 Bo Wang, Aziz M Mezlini, Feyyaz
Demir, Marc Fiume, Zhuowen Tu,
Michael Brudno, Benjamin Haibe-Kains,
and Anna Goldenberg. Similarity
network fusion for aggregating data
types on a genomic scale. Nature methods,
11(3):333, 2014a
dropping the worst matches41.
48.3
Network Fusion
The final problem related to network distance/similarity is network
fusion. Network fusion is a relatively old term and branch of com-
puter science that up until recently had little to do with network
science proper. It was introduced a few decades ago in the field of
neural networks42,43. The idea was that you trained a neural network
on some data. The network has grown to be able to capture as much
of the variation as possible. If you use the same algorithm to train
on different data, you might end up with a similar, but not identical,
configuration in your neural network. Some connections are stronger,
others are weaker. Most of the variation between the same neural
networks trained on different data is due to overfitting. Thus you
want to build yet another neural topology, smoothing out all the
noise. This is network fusion, because effectively you want to fuse
together all the neural networks that you have trained. This might be
an old idea, but is still an area of active research44.
Figure 48.10 is the easiest mental picture you need to understand
the principle of network fusion. We have two aligned networks in
Figure 48.10(a) and Figure 48.10(b). We decide that we want to fuse
them together by calculating the average edge weight. We also decide
that we keep a connection in the fused network only if its resulting
average weight is higher than 2. Figure 48.10(c) is the result. Of
course, real network fusion algorithms are much smarter and more
sophisticated than this.
Slowly but surely, network fusion crept into network science and
found applications that go beyond increasing the performance and
applicability of neural networks. For instance, consider genomic data.
You can collect samples of interactions from many individuals. These
are similar, but not always the same. You might want to combine
them to create a prototypical interaction network45. Alternatively, it
could be that some of these samples are incomplete, and you can use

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
