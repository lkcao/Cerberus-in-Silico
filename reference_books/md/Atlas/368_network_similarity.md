# XII Holistic Network Analysis > Topological Distances > Network Similarity

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 697-706. Cite as [Atlas/368_network_similarity.md p.N].

<!-- p.697 -->
48
Topological Distances
In the previous chapter we learned how to estimate the distance
between two vectors describing the occupancy of sets of nodes in the
same network. In that problem, you get two vectors with |V| entries,
and you calculate their distance on the same network topology. We
called this “node vector distance”, a certain type of “network dis-
tance”. There are other ways one could interpret the term “network
distance”. I group them all in this chapter.
Specifically I talk about:
• Network similarity (Section 48.1): how to tell if two graphs G1 and
G2 have a similar topology;
• Network alignment (Section 48.2): finding nodes in G1 that are
similar to nodes in G2, so that we could couple them and consider
G1 and G2 as two layers of a multilayer network;
• Network fusion (Section 48.3): given multiple observations of
a network, combine them to create a summary that is the most
similar to all observations.
48.1
Network Similarity
By far, the most common and popular way to intend the term “net-
work distance” is as the opposite of the similarity between two
networks. The term “network similarity” is, unfortunately, rather
ambiguous, and you might find papers dealing with very different
problems but using the same terminology. For instance, one could
intend “network similarity” as a measure of how similar two nodes
are (see Section 15.2). Or one could be talking about “similarity net-
works”, which are ways to express the similarities between different
entities by connecting the ones that are the most similar to each other
– something you might do via bipartite projections (Chapter 26).

<!-- p.698 -->
698
the atlas for the aspiring network scientist
1 Neha Runwal, Richard M Low, and
Mark Stamp. Opcode graph similarity
and metamorphic detection. Journal in
computer virology, 8(1-2):37–52, 2012
2 Sébastien Sorlin and Christine Solnon.
Reactive tabu search for measuring
graph similarity. In International
Workshop on Graph-Based Representations
in Pattern Recognition, pages 172–182.
Springer, 2005
3 Michel Marie Deza and Elena Deza. En-
cyclopedia of distances. In Encyclopedia
of distances, pages 1–583. Springer, 2009
4 Gary Chartrand, Grzegorz Kubicki,
and Michelle Schultz. Graph similarity
and distance in graphs. Aequationes
Mathematicae, 55(1-2):129–145, 1998
5 Christian Borgs, Jennifer Chayes,
László Lovász, Vera T Sós, Balázs
Szegedy, and Katalin Vesztergombi.
Graph limits and parameter testing. In
Proceedings of the thirty-eighth annual
ACM symposium on Theory of computing,
pages 261–270, 2006
Here, we focus on a different problem. The idea here is simple:
we have two networks G1 and G2 and we want to know how similar
the two are. Namely, how easy it is to mistake G1 as G2 by looking
at their edges. There are many ways to do this, and I’ll try to give a
general overview.
Most of the applications of these techniques are in biology and
chemistry. The idea is to compare networks describing specific
pathways. However, there are also more peculiar applications, for
instance in malware detection1 and image recognition2. I am going
to include the approaches used mostly for practical problems in
computer science. However, there are many more distance measures
that have a more distinctively “mathy” flavor. The bible for this kind
of things is for sure the Encyclopedia of Distances3. Some examples
of distance measures you can find there are the Chartrand-Kubicki-
Schultz distance4, the rectangle distance5, and many more others.
At a practical level, all the methods that follow have one thing
in common. Comparing two networks using a handful of summary
statistics means to define a low-dimensional space in which every
network is a point. You can visualize that as a scatter plot: Figure
48.1 makes a super simple one where I decide to classify networks
by their number of nodes and edge density. However, networks are a
high-dimensional object, and the summary statistics commonly used
in network science are usually non orthogonal – differently from
what you’d get from, for instance, Principal Component Analysis
(Section 5.6) –: in my case, from Section 12.1 you know that the
number of nodes is usually negatively correlated with edge density.
# Nodes
Edge Density
Figure 48.1: On the left we have
four graphs, each identified by
the color of its nodes. On the
right, I make a two dimensional
projection by recording each
graph’s node count (y axis)
and edge density (x axis). The
similarity between two graphs
is the inverse of their distance
in this space.
The main issue is that we still don’t know which set of network
statistics is sufficient to cover the space of all possible networks.
Whatever dimensions you use to organize your networks will col-
lapse many – possibly dissimilar – networks into the same place in
your scatter plot. This happens in Figure 48.1, where a star (in red)
is confused with a set of unconnected cliques (in blue). This is not
necessarily a bad thing! If the summary statistics you chose are mean-
ingful to you in some fundamental way, this is a feature. However, if
you’re hunting for “universal” patterns, this approach could mislead

<!-- p.699 -->
topological distances
699
6 Geng Li, Murat Semerci, Bulent
Yener, and Mohammed J Zaki. Graph
classification via topological and label
attributes. In Proceedings of the 9th
international workshop on mining and
learning with graphs (MLG), San Diego,
USA, volume 2, 2011
you.
Global Property Comparison
The most basic way to tell whether two networks are similar is by
looking at their global properties6. If two networks have the same de-
gree distribution, the same average path length, the same clustering
coefficient, the same average degree, and so on... Well, doesn’t that
mean that these two networks are.... the same?
This is a seducing option because, as we’ll see, estimating the
similarity between two networks by looking at their topology is
computationally very hard. It is related to the graph isomorphism
problem, and we saw that graph isomorphism is a though nut to
crack in Section 41.3. On the other hand, estimating many global
properties is trivial and instantaneous in many cases, and well stud-
ied and optimized in others.
(a)
(b)
Figure 48.2: Two graphs of
which we want to estimate the
similarity.
Of course, you need to be extremely careful in considering two
things. First, what are the global properties you’re looking at? Sec-
ond, how do you aggregate the differences between these properties
to end up with a single measure of similarity? These are important
questions, because you might end up considering as similar two
networks that are very different. Consider Figures 48.2(a) and 48.2(b).
The two networks have a lot in common: same number of nodes and
edges (thus the average degree and density are the same as well).
They have almost identical degree distributions, approximated by a
Gaussian. They have the same diameter and a very similar average
path length (2.1 vs 2.4). Up until now, you’d consider them practi-
cally equivalent. And yet, they’re still relatively different, as they
were generated using two very different processes. Figure 48.2(a) is a
Gn,m random graph, while Figure 48.2(b) is a small-world graph. The
crucial factor I forgot to check is the clustering coefficient, which is
low for Gn,m graphs (0.17 in this instance) and high for small-world
networks (0.41 here).

<!-- p.700 -->
700
the atlas for the aspiring network scientist
7 Sergey Melnik, Hector Garcia-Molina,
and Erhard Rahm. Similarity flooding: A
versatile graph matching algorithm and
its application to schema matching. In
Proceedings 18th International Conference
on Data Engineering, pages 117–128.
IEEE, 2002
8 Laura A Zager and George C Verghese.
Graph similarity scoring and matching.
Applied mathematics letters, 21(1):86–94,
2008
Pairwise Node Similarity
A common approach is the estimation of all possible combinations
of node similarities. This is a relatively popular way to attack the
problem, which underlies many other techniques. The reason is that
it is a natural way to think about network similarity: two networks
are similar if they have the same nodes and these nodes connect to
the same neighbors. Estimating all the pairwise node similarities is
the first step to tell which nodes are the same. More often than not,
that is the end goal of estimating network similarity: we might be
less interested in how similar two networks are and more in which
nodes from one network are the same nodes in the other. This is
the problem of network alignment and we’ll see it more in depth in
Section 48.2.
We have seen dozens of ways to tell how similar two nodes are,
both in Section 15.2 and in Chapter 23. The general idea is to try and
estimate the structural equivalence of all nodes in the two graphs.
Then you can either average all the node-node similarities you cal-
culated, or find the best way to map nodes: for each u1 in G1 you
find the best corresponding u2 in G2 such that, when you mapped all
nodes, the average similarity is maximized.
1
2
3
(a)
b
a
c
(b)
Figure 48.3: Two graphs of
which we want to estimate the
similarity. Edge color represents
its type.
Just to get a better intuition on how this might work, consider
Figure 48.3. We can estimate the networks’ similarity by looking at
the structural equivalence of their nodes. Nodes 1 and a are very
similar: they both have outdegree of two and they point to the same
neighborhood – two nodes connected by a single green edge. The
only difference is in the label of one of their edges. Nodes 2 and c
are also of relatively high similarity, given their equal in- and out-
degree with again the sole difference of the edge color. Nodes 3 and
b are, on the other hand, almost structurally identical, with the sole
difference being not between them, but between their neighbors. We
can conclude, then, that the two graphs are extremely similar, since
we just made a node mapping among very similar nodes.
This is a simplification of real approaches7,8. The hard part is
defining an efficient technique to find such mappings.

<!-- p.701 -->
topological distances
701
9 Vladimir I Levenshtein. Binary
codes capable of correcting deletions,
insertions, and reversals. In Soviet physics
doklady, volume 10, pages 707–710, 1966
10 Xinbo Gao, Bing Xiao, Dacheng Tao,
and Xuelong Li. A survey of graph edit
distance. Pattern Analysis and applications,
13(1):113–129, 2010
11 Kaspar Riesen and Horst Bunke.
Approximate graph edit distance
computation by means of bipartite
graph matching. Image and Vision
computing, 27(7):950–959, 2009
Graph Edit Distance
The strictest possible criterion to establish the similarity between
two networks is by solving the graph isomorphism problem. If two
graphs are literally the same, their similarity is equal to one. Of
course, the graph isomorphism test is binary, thus it is too strict.
A single edge difference would net you a zero similarity. We can
transform this test into something more useful by counting the
number of edge differences between the two graphs. This is akin to
define a “graph edit distance”.
The edit distance between objects a and b is an estimation of
the number of edits you need to make on a in order to transform
it into b. Perhaps the most known and used edit distance is the
string edit distance, of which the most famous is the Levenshtein
distance9: this tells you how far apart two strings are. Variants of it
are widely used, for instance, by search engines and word processors:
when you mistype a word, the software will look up what are the
properly spelled words that are at the smallest edit distance from
what you typed, and it will suggest them to you. This works well
because, usually, you won’t make more than one or two mistakes
in typing something – unless you’re me and you’re trying to retype
“Levenshtein” from memory.
String and graph edit distances work with the same principles10,11.
In strings you are allowed to perform three operations: character
insertion, deletion, and replacement. In graphs you have the same
three operations, but you can apply them to either nodes or edges,
for a total of six operations. Your nodes and edges might have labels,
so you want to be able to flip the label values as well.
6
1
4
3
2
5
(a)
6
4
1
2
3
5
(b)
Figure 48.4: Two graphs of
which we want to estimate the
similarity. Node and edge color
represents their type.
Figure 48.4 can help you to visualize the process. Here, we want to
know how many operations we need to go from the graph in Figure
48.4(a) to the graph in Figure 48.4(b). Starting from node 1, we need
to change its label (from red to blue) and to add the edge connecting
it to node 6. Node 2 is fine, but node 3 needs to replace its edge to

<!-- p.702 -->
702
the atlas for the aspiring network scientist
12 Horst Bunke. On a relation between
graph edit distance and maximum
common subgraph. Pattern Recognition
Letters, 18(8):689–694, 1997
13 Richard Myers, RC Wison, and
Edwin R Hancock. Bayesian graph edit
distance. IEEE Transactions on Pattern
Analysis and Machine Intelligence, 22(6):
628–635, 2000
14 Davi de Castro Reis, Paulo Braz
Golgher, Altigran Soares Silva, and
AlbertoF Laender. Automatic web
news extraction using tree edit distance.
In Proceedings of the 13th international
conference on World Wide Web, pages
502–511, 2004
15 Mateusz Pawlik and Nikolaus Aug-
sten. Rted: a robust algorithm for
the tree edit distance. arXiv preprint
arXiv:1201.0230, 2011
16 Vladimír Baláž, Jaroslav Koˇca,
Vladimír Kvasniˇcka, and Milan Sekan-
ina. A metric for graphs. ˇCasopis pro
pˇestování matematiky, 111(4):431–433,
1986
17 John W Raymond, Eleanor J Gardiner,
and Peter Willett. Rascal: Calculation
of graph similarity using maximum
common edge subgraphs. The Computer
Journal, 45(6):631–644, 2002
18 Danai Koutra, Joshua T Vogelstein,
and Christos Faloutsos. Deltacon: A
principled massive-graph similarity
function. In Proceedings of the 2013 SIAM
International Conference on Data Mining,
pages 162–170. SIAM, 2013
19 Panagiotis Papadimitriou, Ali Dasdan,
and Hector Garcia-Molina. Web graph
similarity for anomaly detection. Journal
of Internet Services and Applications, 1(1):
19–30, 2010
node 5 with one labeled in green. There are no more edits we need to
do, so the distance between the two graphs is three.
Of course, the hard part of graph edit distance is finding the
minimum set of edits, so there are a bunch of ways to go about it,
ranging from Expectation Maximization to Self-Organizing Maps,
to subgraph isomorphism12. Special network types deserve special
approaches, for instance in the case of Bayesian networks13 (see
Section 6.4) and trees14,15.
The prototypical graph edit distance metric16 is relatively sim-
ple to understand. It is based on the maximum common subgraph.
Given two graphs G1 and G2, first you find the largest common sub-
graph Gs: the largest collection of nodes and edges that is isomorphic
in both graphs. Then, the distance between G1 and G2 is simply the
number of nodes and edges that remain outside Gs:
δG1,G2 = |E1 −Es| + |E2 −Es| + ||V1| −|V2||,
with Vx and Ex being the set of nodes and edges of graph Gx.
This is actually a metric, as it respects the triangle inequality. An
evolution of this approach tries to find the maximum common edge
subgraph17, which is found in the line graph representation of G.
The problem gets significantly easier when the networks are
aligned. Two networks are aligned if we have a known node corre-
spondence between the two. This means that we know that node u
in one network is the same as node v in the other. How to align two
networks is an interesting problem in and of itself, and we’re going
to look at it in Section 48.2. For now, we just take for granted that the
two networks we’re comparing are already aligned.
In this case, we don’t have to go looking for maximum subgraphs.
We can just iterate over all the nodes and edges in the two networks
and note down every time we find an inconsistency: a node or an
edge that is present in one network and absent in the other. Simply
counting won’t do much good, though, because some differences
should count more than others, if they are significantly affecting
the local or global properties of the network. Consider Figure 48.5:
both Figure 48.5(b) and Figure 48.5(c) are just one edge away from
Figure 48.5(a). However, since Figure 48.5(b) breaks down in multiple
connected components, its difference should be counted as higher.
There are a few strategies to estimate these differences. Delta-
con is based on some sort of node affinity estimation18. One could
also do vertex rank comparison19: if the most important nodes in
two networks are the same, then the networks must be similar, to
some extent. The same authors propose other ways to estimate net-
work similarity, for instance via shingling: reducing the networks
to sequences and then applying a sequence comparing algorithm.

<!-- p.703 -->
topological distances
703
(a)
(b)
(c)
Figure 48.5: Three graphs of
which we want to estimate the
similarity. Note how (b) misses
the edge connecting the cliques,
and (c) misses an edge inside
the top clique.
20 Xifeng Yan, Philip S Yu, and Jiawei
Han. Substructure similarity search
in graph databases. In Proceedings of
the 2005 ACM SIGMOD international
conference on Management of data, pages
766–777, 2005
21 Haichuan Shang, Xuemin Lin, Ying
Zhang, Jeffrey Xu Yu, and Wei Wang.
Connected substructure similarity
search. In Proceedings of the 2010 ACM
SIGMOD International Conference on
Management of data, pages 903–914, 2010
22 Thomas R Hagadone. Molecular
substructure similarity searching:
efficient retrieval in two-dimensional
structure databases. Journal of chemical
information and computer sciences, 32(5):
515–521, 1992
23 Liping Wang, Qing Li, Na Li, Guozhu
Dong, and Yu Yang. Substructure
similarity measurement in chinese
recipes. In Proceedings of the 17th
international conference on World Wide
Web, pages 979–988, 2008a
These latter approaches are specialized to find changes in the same
time-evolving network.
The big caveat for using graph edit distances is that they only
work for specific data generating processes. For instance, remember
the Gn,p uniform random graphs from Chapter 16? Two Gn,p graphs
with the same n and (low) p are similar, in the sense that they are re-
alizations of the same process. However, since edges are independent
and the graphs are sparse, they will have almost no edge in com-
mon. As a consequence, their edit distance is large! So what you’re
looking for when using edit distances is for a generating process that
has strong dependencies between edges: the fact that two nodes are
connected implies the presence/absence of other edges in their neigh-
borhood. You should discard graph edit distance measures as soon as
you think that the edges inside your networks are independent from
each other.
Substructure Comparison
Substructure comparison20,21 is similar to graph edit distance. In
this class of methods, you describe the network as a dictionary of
motifs and how they connect to each other. Usually, you’d find
the motifs by applying frequent subgraph mining (Chapter 41). In
practice, graph edit distance is equivalent to a simple substructure
comparison, where the only substructure you’re focusing on is the
edge. There is not much to say about this class, given its similarity
with the previous one: the same considerations and warnings that
applied there also apply here.
When it comes to applications of substructure similarity, the clas-
sical scenario is estimating compound similarities at the molecular
level in a biological database22. But there are more fun scenarios,
such as an analysis of Chinese recipes23.

<!-- p.704 -->
704
the atlas for the aspiring network scientist
24 Michele Berlingerio, Danai Koutra,
Tina Eliassi-Rad, and Christos Faloutsos.
Netsimile: A scalable approach to size-
independent network similarity. arXiv
preprint arXiv:1209.2684, 2012
25 Godfrey N Lance and William T
Williams. Computer programs for
hierarchical polythetic classification
(“similarity analyses”). The Computer
Journal, 9(1):60–64, 1966
26 Xiaohong Wang, Jun Huan, Aaron
Smalter, and Gerald H Lushington.
G-hash: towards fast kernel-based simi-
larity search in large graph databases. In
Graph Data Management: Techniques and
Applications, pages 176–213. IGI Global,
2012c
27 Michele Berlingerio, Danai Koutra,
Tina Eliassi-Rad, and Christos Faloutsos.
Network similarity via multiple social
theories. In Proceedings of the 2013
IEEE/ACM International Conference on
Advances in Social Networks Analysis and
Mining, pages 1439–1440, 2013b
28 Thomas Gärtner, Peter Flach, and
Stefan Wrobel. On graph kernels: Hard-
ness results and efficient alternatives.
In Learning theory and kernel machines,
pages 129–143. Springer, 2003
29 SVN Vishwanathan, Karsten M
Borgwardt, Nicol N Schraudolph, et al.
Fast computation of graph kernels. In
NIPS, volume 19, pages 131–138, 2006
30 U Kang, Hanghang Tong, and Jimeng
Sun. Fast random walk graph kernel. In
Proceedings of the 2012 SIAM international
conference on data mining, pages 828–838.
SIAM, 2012
Holistic Approaches
In the holistic category I group a series of approaches that are a
mixture of the four previous strategies. Meaning that they use parts
of all global properties, node similarities, and edit distance, to build
a more general similarity measure for networks. The idea is to build
a “signature vector”: a numerical vector that describes the relevant
aspects of the topology of G. Then, the similarity between two graphs
is simply the similarity between their signature vectors. In practice,
one could think this class to include a sort of “graph embeddings”
(Chapter 42).
(4, 0.5, ...)
(4, 0.5, ...)
(4, 0.33, ...)
(4, 0.66, ...)
(4, 0.66, ...)
Degree Average = 
Degree Median =
Degree StDev =
Degree Skewness =
Degree Kurtosis =
CluCoef Average =
CluCoef Median =
CluCoef StDev =
...
4
4
0.46
0
2.98
0.41
0.5
0.19
...
Figure 48.6: The workflow
of NetSimile. The rightmost
column of number is the begin-
ning of the graph’s signature
vector.
NetSimile24 is one of the many algorithms in this class. I represent
its workflow in Figure 48.6. First, NetSimile calculates seven features
for each node of the graph: degree, local clustering coefficient, aver-
age neighbor degree, average neighbor local clustering coefficient,
number of edges among neighbors, etc. Then, these features are
aggregated across nodes, i.e. NetSimile calculates their summary
statistics like average, standard deviation, etc. This is the signature
vector of the graph, which can now be used to compare G with any
other graph. Any distance measure discussed so far in the book –
cosine, Euclidean, ... – can be used to perform the comparison. The
authors focus specifically on the Camberra distance25.
Similar approaches are graph hashes26, designed for optimizing
graph similarity searches in a graph database possibly containing
thousands of graphs; and approaches that are more rooted in social
theories27. The latter case is an evolution of NetSimile. Rather than
including a laundry list of all the measures we think we can use to
compare graphs, we pick the ones that are theoretically motivated.
We define which are the criteria of similarity based on different
theories, and we discard the rest. The objective is to be able to better
interpret the similarity scores.
A close cousin of holistic approaches is the one of graph ker-
nels28,29,30. Just like in NetSimile and in graph embeddings, a graph

<!-- p.705 -->
topological distances
705
kernel is the reduction of a complex high-dimensional graph into
a vector of numbers. These vectors are then fed to a machine learn-
ing algorithm that is able to learn the shape of the space in which
these vectors live and thus the similarity between them. Just like with
many graph embeddings techniques, these kernel are usually created
by means of some sort of random walk process.
Information Theory
A radically different approach works directly with the adjacency
matrix of a graph. The idea here is to generalize the Kullback-Leibler
divergence (KL-divergence) so that it can be applied to determining
the distance between two graphs. The KL-divergence is a cornerstone
of information theory and linked with the concept of information
entropy – see Section 3.5 for a refresher.
The KL-divergence is also known as “relative entropy”. From
Section 3.5, you learned that the information entropy of a vector X is
the number of bits per element you need to encode it. Now, of course
when you try to encode a vector, you try to be as smart as possible.
You create a codebook that is specialized to encode that particular
vector. If there is an element that appears much more often than the
others, you will give it a short code: you will have to use it more
often and, if it is shorter, every time you use it you will save bits. This
is the strategy used by Infomap to solve community discovery – see
Section 35.2.
Now suppose you have another vector, Y. You want to know how
similar Y is to X. One thing you could do is to encode Y using the
code book you optimized to encode X. If X = Y, then the codebook
is as good encoding X as it is encoding Y: you need no extra bits. As
soon as there are differences between X and Y, you will start needing
extra bits to encode Y, because X’s codebook is not perfect for Y any
more. The KL-divergence boils down to the number of extra bits you
need to encode Y using X’s codebook.
X
X
= 0
= 10
= 11
0
0
0
10
10
11
9 bits
6 values
= 9 / 6
= 1.5 bits/value
(a)
Y
= 0
= 10
= 11
0
10
10
10
10
11
11 bits
6 values
= 11 / 6
= 1.83 bits/value
Y
(b)
Figure 48.7: An example of the
spirit of KL-divergence. The
code we use for X (a) requires
additional bits to encode Y (b).
Figure 48.7 presents a rough outline of the idea behind the KL-
divergence – simplified to help intuition. The X vector in Figure
48.7(a) requires 1.5 bits per element. Using its codebook to encode Y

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
