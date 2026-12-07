# XII Holistic Network Analysis > Topological Distances > Network Alignment

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 706-708. Cite as [Atlas/369_network_alignment.md p.N].

<!-- p.706 -->
706
the atlas for the aspiring network scientist
31 David J Galas, Gregory Dewey,
James Kunert-Graf, and Nikita A
Sakhanenko. Expansion of the kullback-
leibler divergence, and a new class of
information metrics. Axioms, 6(2):8, 2017
32 Christopher L McClendon, Lan Hua,
Gabriela Barreiro, and Matthew P
Jacobson. Comparing conformational
ensembles using the kullback–leibler
divergence expansion. Journal of chemical
theory and computation, 8(6):2115–2126,
2012
33 Anirban Banerjee. Structural distance
and evolutionary relationship of
networks. Biosystems, 107(3):186–196,
2012
34 Huynh Thanh Trung, Nguyen Thanh
Toan, Tong Van Vinh, Hoang Thanh
Dat, Duong Chi Thang, Nguyen
Quoc Viet Hung, and Abdul Sattar.
A comparative study on network
alignment techniques. Expert Systems
with Applications, 140:112883, 2020
35 Brian P Kelley, Roded Sharan,
Richard M Karp, Taylor Sittler, David E
Root, Brent R Stockwell, and Trey
Ideker. Conserved pathways within
bacteria and yeast as revealed by global
protein network alignment. Proceedings
of the National Academy of Sciences, 100
(20):11394–11399, 2003
in Figure 48.7(b) increases the requirement to 11 total bits instead of
the original 9.
In its original formulation, the KL-divergence is defined for pairs
of vectors. However, one can expand it to allow it to consider differ-
ent inputs31. One can say that entries in the vectors are dependent on
each other. Thus, if you consider a graph as a series of |V| variables,
one per node, you can express the pairwise dependencies as the
edges of the graph. This approach has applications in chemistry32.
Another way of comparing networks by means of analyzing their
adjacency matrices comes from comparing the eigenvectors of their
Laplacians33. Similar networks will experience similar spreading
patterns, which are reflected in their spectra.
48.2
Network Alignment
Earlier in the chapter, I mentioned what aligned networks are: two
networks are aligned if we have a node to node mapping, i.e. for each
node in network G1 we have a corresponding node in G2 represent-
ing the same entity. Many networks are naturally aligned. The most
typical case of aligned networks are time-evolving networks. Two
snapshots of a structure are simply two different networks: since we
have the same ids on the nodes, we have the alignment for free. An-
other example could be networks describing brain scans: we divide
the brain in different areas for all individuals, and these areas might
interact differently between individuals. The areas are the nodes,
thus their identities are known, while the interactions are the edges,
which might change. In general, any multilayer network (Section
7.2) could be seen as a collection of aligned networks: each layer is
a network and the inter layer couplings are the mappings from one
layer to another.
However, you might not be as lucky as in the case of evolving
networks: sometimes you have two observations that you think
you should be able to align, but you actually do not have neither
consistent node ids, nor a reliable node mapping. For instance, you
might have collected a bunch of data from different social media.
You know that people have profiles in different platforms, but these
platforms will use different and mutually incompatible identifiers.
Thus, you will need to figure out who is who in all the networks
you collected. This is the network alignment problem34. A classical
application of network alignment is the attempt to map the protein-
protein interaction of different organisms35, discovering that many
biological pathways are preserved across species.
Figure 48.8 shows an example. Given two graphs as input with V1
and V2 as their node sets, you want to produce a |V1| × |V2| matrix

<!-- p.707 -->
topological distances
707
36 Oleksii Kuchaiev and Nataša Pržulj.
Integrative network alignment reveals
large regions of global network similar-
ity in yeast and human. Bioinformatics,
27(10):1390–1396, 2011
37 Giorgos Kollias, Shahin Mohammadi,
and Ananth Grama. Network similarity
decomposition (nsd): A fast and
scalable approach to network alignment.
IEEE Transactions on Knowledge and Data
Engineering, 24(12):2232–2243, 2011
38 Gunnar W Klau. A new graph-based
method for pairwise global network
alignment. BMC bioinformatics, 10(1):S59,
2009
39 Rob Patro and Carl Kingsford. Global
network alignment using multiscale
spectral signatures. Bioinformatics, 28(23):
3105–3114, 2012
40 Tijana Milenkovi´c, Weng Leong Ng,
Wayne Hayes, and Nataša Pržulj. Opti-
mal network alignment with graphlet
degree vectors. Cancer informatics, 9:
CIN–S4744, 2010
telling you the probability of each node from the first graph to be
the node in the second graph. The way this matrix is built can rely
on any structural similarity measure, we saw a few in different parts
of this book. Then, the idea is to pick the cells in this matrix so that
the sum of the scores is maximized and, at the same time, we match
as many nodes as possible36. If |V1|̸ = |V2| you will have to face a
choice: either you do not map some nodes or you allow nodes from
one network to map to multiple nodes in the other. This common ap-
proach can be extended, for instance, by calculating multiple versions
of this matrix using different measures and then seeking a consensus
matrix which is a combination of all the similarity measures.
6
1
4
3
2
5
(a)
e
b
c
f
d
a
(b)
(c)
Figure 48.8: Two graphs of
which we want to discover the
alignment. (c) assigns to each
node pair from (a) and (b) an
alignment probability.
One could also find just a few node mappings with extremely
high confidence and then expand from that seed37, assuming that
the neighborhoods around these high confidence nodes should look
alike. Of course, a large portion of network alignment solutions rely
on solving the maximum common subgraph problem: if you find
isomorphic subgraphs in both networks, chances are that the nodes
inside these subgraphs are the same, and thus should be aligned
to each other38. Other approaches rely on the fact that isomorphic
graphs have the same spectrum, thus similar values in the eigenvec-
tors of the Laplacian imply that the nodes are relatively similar39.
Another approach uses a dictionary of networks motifs. Each
node is described by counting the number of motifs it is part of. We
can then describe the node as a numerical count vector. Two nodes
with similar vectors are similar40. This approach has to solve the
graph isomorphism problem as well, but it needs to do so only for
small graph motifs rather than for – supposedly – large common
subgraphs. This way, it can be more efficient.
Figure 48.9 shows an example: here I choose a relatively small
set of motifs, which generate a short vector. However, one could
define as many motifs as they are relevant for a specific application,
and obtain much more precise vectors describing the nodes. A final
approach I mention is MAGNA, which uses a genetic algorithm ap-
proach: it tries aligning by exploring the search space of all possible
node mappings, allowing the best matches to survive and evolve, and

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
