# XII Holistic Network Analysis > Graph Summarization

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 668-670. Cite as [Atlas/352_graph_summarization.md p.N].

<!-- p.668 -->
1 Yike Liu, Tara Safavi, Abhilash Dighe,
and Danai Koutra. Graph summa-
rization methods and applications: A
survey. ACM Computing Surveys (CSUR),
51(3):1–34, 2018b
2 Tomás Feder and Rajeev Motwani.
Clique partitions, graph compression
and speeding-up algorithms. Journal
of Computer and System Sciences, 51(2):
261–272, 1995
46
Graph Summarization
Graph summarization is a data mining class of algorithms that take
an input graph and reduce its size – summarizing it – returning a
smaller graph as an output. The output graph should respect the
salient characteristics of the input graph, so that analyses performed
on the output return results that can be used to reconstruct what the
whole input graph would return1.
There are many reasons why one would want to perform graph
summarization. The main ones are four:
• Algorithmic speedup: this is the classic motivation2. If your orig-
inal graph has, like Facebook, ∼109 nodes, even the most ele-
mentary algorithms will take a long time to run. This might be
a problem if, for instance, you want to perform online analysis
and return results in real time. If you manage to reduce the size of
your network to ∼106 nodes, this would buy you a lot of time and
reactivity.
• Storage facilitation: hard disks might be cheap nowadays, but
they ain’t free. Again using the Facebook example, it might not
be a problem storing ∼109 nodes, but if all those nodes perform
several activities per day, you might start to get into trouble. More-
over, you will have to hit some physical limits: even if you can
create a system with several petabytes of storage capability, if you
want to use those petabytes of data you have to move them around,
and all of a sudden the speed of light seems so slow.
• Noise reduction: noise creeps up inside your data at every twist
and turn. Storing and using your full network as it is measured
might not be a good idea. Graph summarization can help you
to smooth out the noise using information theoretic techniques,
reconstructing the underlying signal.
• Visualization: as we will see in Chapter 51, plotting a network is
hard and takes a lot of time. No one will ever visualize directly

<!-- p.669 -->
graph summarization
669
3 Marc Najork, Sreenivas Gollapudi, and
Rina Panigrahy. Less is more: sampling
the neighborhood graph makes salsa
better and faster. In Proceedings of the
Second ACM International Conference
on Web Search and Data Mining, pages
242–251, 2009
4 Jihoon Ko, Yunbum Kook, and Kijung
Shin. Incremental lossless graph
summarization. In Proceedings of the 26th
ACM SIGKDD International Conference
on Knowledge Discovery & Data Mining,
pages 317–327, 2020
5 Jimeng Sun, Yinglian Xie, Hui Zhang,
and Christos Faloutsos. Less is more:
Compact matrix decomposition for
large sparse graphs. In Proceedings of
the 2007 SIAM International Conference
on Data Mining, pages 366–377. SIAM,
2007b
a ∼109 node network. If you summarize it so that all its visual
features are respected, you might then be able to have something
meaningful to show.
Before going on the specific methods, I need to clarify what this
chapter is about and what it isn’t about. This chapter focuses on four
main approaches to summarize graphs:
• Aggregation (Section 46.1): collapsing nodes – and the edges
connecting them – into super nodes;
• Compression (Section 46.2): finding a set of rules enabling you to
encode your network by using fewer bits than its adjacency matrix;
• Simplification (Section 46.3): tossing “unimportant” nodes and
edges;
• Influence-based (Section 46.4): finding the smallest possible graph
which is still able to describe propagation events in the same way
as the original one.
They all have one thing in common: they attempt to reduce a
graph by lowering the number of nodes and edges such that the
output is another – smaller – graph which represents the entire
structure, only simplified.
In this sense, graph summarization is not network sampling, and I
will also not use space in this chapter for other similar methods such
as low-rank approximations.
Graph summarization is fundamentally distinct from network
sampling (Chapter 29) even if both branches start from the same
point: networks are too large and we cannot take them all in at once.
However, in network sampling, you explore a part of the network
and you operate on the observed structure directly. Neither is true
in graph summarization. In summarization you want to analyze
and understand the whole structure, and you do so indirectly by
manipulating it. There are methods that attempt summarization-by-
sampling3,4, but I’m not going to cover them.
Conversely, low-rank approximations seek to reduce the data
size with low reconstruction error5. This is practically a Principal
Component Analysis technique that is specialized to work on the
adjacency matrices of a large sparse graph, rather than on generic
attribute tables. Thus one could consider this more akin to matrix
factorization techniques, for which I invite you to refer to Section 5.6.
Finally, a word about how to evaluate your graph summary. Many
methods come with their own quality measure that they are trying
to optimize. Thus you could use one of these measures to decide

<!-- p.670 -->
670
the atlas for the aspiring network scientist
6 Hiroshi Ishikawa. Higher-order clique
reduction in binary graph cut. In 2009
IEEE Conference on Computer Vision and
Pattern Recognition, pages 2993–3000.
IEEE, 2009
whether you have obtained a good summary or not. For instance, in
the compression class we’re trying to minimize the number of bits
needed to describe the graph.
However, Part X of this book – on community discovery – should
have drilled something in your head: the real quality criterion you
want to run is dependent on what you want to do with your graph
summary. Thus the ideal test should be something as closely related
to your final analysis task as possible. For instance, you might want
to preserve some properties of interest – e.g. the clustering coefficient.
The more you depart from the original value, the more poorly your
method is performing.
46.1
Aggregation
In the aggregation approach, the idea is to take the original structure
and start aggregating nodes – or edges – into superstructures that
stand in for the observed ones. This process is normally guided by
some function that determines the quality loss of each aggregation
operation. The function must be designed with some application in
mind (e.g. community discovery, link prediction, or others).
(a)
(b)
(c)
Figure 46.1: (a) An input graph
with highlighted cliques. (b)
Aggregation step: we consider
each clique as a “supernode”
(in blue). (c) The summarized
graph.
We already saw a flavor of this approach when we discussed
hierarchical community discovery in Section 37.1. Figure 46.1 is
a reprise of Figure 37.2 and is a great example of the aggregation
approach. In it, we use a community discovery technique to highlight
densely connected modules, and we then collapse each into a “super
node”.
Another example from the past comes from Section 33.2, where we
discussed graph condensation, another summarization technique. In
the case of condensation, it involves neither communities nor cliques
– clique-reduction6 is another aggregation method –, but strongly
connected components in directed networks.
There’s also an approach from a future section of this book. When
visualizing networks, one thing you need to decide is the positioning
of the nodes onto a 2D plane. This is the problem of finding a good
layout for your graph, and I’ll talk in depth about this in Chapter
