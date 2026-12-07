# XII Holistic Network Analysis > Graph Summarization > Aggregation

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 670-672. Cite as [Atlas/353_aggregation.md p.N].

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

<!-- p.671 -->
graph summarization
671
7 Emden R Gansner and Yifan Hu.
Efficient node overlap removal using a
proximity stress model. In International
Symposium on Graph Drawing, pages
206–217. Springer, 2008
8 Emden R Gansner, Yifan Hu, Stephen
North, and Carlos Scheidegger. Multi-
level agglomerative edge bundling for
visualizing large graphs. In 2011 IEEE
Pacific Visualization Symposium, pages
187–194. IEEE, 2011
9 Kristen LeFevre and Evimaria Terzi.
Grass: Graph structure summarization.
In Proceedings of the 2010 SIAM Interna-
tional Conference on Data Mining, pages
454–465. SIAM, 2010
10 Matteo Riondato, David García-
Soriano, and Francesco Bonchi. Graph
summarization with quality guarantees.
Data mining and knowledge discovery, 31
(2):314–349, 2017
11 Hannu Toivonen, Fang Zhou, Aleksi
Hartikainen, and Atte Hinkka. Compres-
sion of weighted graphs. In Proceedings
of the 17th ACM SIGKDD international
conference on Knowledge discovery and
data mining, pages 965–973, 2011
51. In that chapter, you’ll see that one of the biggest problems is
that nodes sometimes snuggle together a bit too closely, overlapping
with each other. One could identify such nodes that tend to occupy
the same position in space and simply aggregate them into a super
node7, and use this information to bundle up edges as well8 – edge
bundling is a classic visualization improvement I’ll discuss in Section
51.3.
Of course, community discovery, graph condensation, or visual-
ization were not originally developed with summarization in mind.
Thus it is possible to design node aggregation methods that are
specialized for summarization, even if inspired by other related
approaches. One is Grass9,10. In Grass one performs the node ag-
gregation in such a way that the errors in reconstructing the original
adjacency matrix are minimized.
Suppose you condensed the graph in Figure 46.2(a) into the graph
in Figure 46.2(b). Now all you have is Figure 46.2(b), but you might
want to know what is the probability that nodes 1 and 4 are con-
nected. You can reconstruct Figure 46.2(a)’s adjacency matrix via
Figure 46.2(b)’s – and keeping track of the original number of edges
inside and between each super node.
3
5
2
4
1
(a)
2
2
1
1,2,3
4,5
(b)
1
2
3
4
5
1
0
2/3
2/3
1/3
1/3
2
2/3
0
2/3
1/3
1/3
3
2/3
2/3
0
1/3
1/3
4
1/3
1/3
1/3
0
1
5
1/3
1/3
1/3
1
0
(c)
Figure 46.2: (a) An input graph.
(b) Aggregation of (a). Node la-
bels report the nodes collapsed
into the super node. Edge la-
bels record the number of edges
inside or between super nodes.
(c) The adjacency matrix of (a)
as reconstructed via (b).
For instance, if two nodes u and v are in the same super node a,
then their expected connection probability is |Ea|/(|Va|(|Va| −1)),
namely the number of edges collapsed inside a over all edges a could
contain. Vice versa, if u and v are in different super nodes a and b,
then their connection probability is |Eab|/(|Va||Vb|), again: number
of edges between a and b over all the possible edges that there could
be. Thus, the reconstructed adjacency matrix of the original graph is
the one in Figure 46.2(c). The quality function guiding this process is
mutual information: the higher the mutual information between the
original and the reconstructed matrix, the better the aggregation is.
Other approaches compress structurally equivalent nodes11 – see
Section 15.2 for a refresher on structural equivalence.
Respecting the adjacency of nodes is not necessarily the only

<!-- p.672 -->
672
the atlas for the aspiring network scientist
12 Cody Dunne and Ben Shneiderman.
Motif simplification: improving network
visualization readability with fan,
connector, and clique glyphs. In
Proceedings of the SIGCHI Conference on
Human Factors in Computing Systems,
pages 3247–3256, 2013
reasonable guiding principle for your aggregation. As I mentioned
previously, one might want to perform summarization to aid visual-
ization. In this case, one might want to just simplify complex motifs
that would tangle up your visualization12.
Since we’re shifting perspectives, we might as well keep shifting
them. So far, we have assumed that aggregation involves the collapse
of nodes into super nodes. However, we could very well collapse
edges instead. In this case, the edge is aggregated into what we call
a “compressor”, or virtual node. The idea is that high degree nodes,
especially those embedded in very dense parts of the network, are at
the center of a lot of redundant information.
(a)
(b)
Figure 46.3: (a) An input graph.
Nodes in red have low degree,
nodes in blue have high degree.
(b) Its summarization via edge
aggregation into a compressor
(in green).
Take Figure 46.3(a) as an example: its structure can be summarized
with a very simple formula – all red nodes connect to all blue nodes.
We can compress this information in a node that represent all red-
blue connections. The resulting graph – in Figure 46.3(b) – describes
exactly the same structure, but does so with nine edges instead of
18, at the price of adding a single node. This looks a bit like the com-
munity affiliation graph we saw in Section 38.4, and in fact I’ll have
you notice that – in this case – we’re practically just compressing a
6,3-clique.
46.2
Compression
If you’re familiar with zipped archives and programs like WinRAR,
you already know what the guiding principle of this branch of graph
summarization is. The idea here is to compress the original structure
so that we minimize the number of bits we need to encode it. Sup-
pose you’re compressing a text in ASCII format. Each letter will cost
you seven bits. However, by looking at the text, you realize that many
ASCII characters never appear. Thus you can re-encode all characters
using shorter codes: if you only use 40 distinct characters, you only
need a bit more than five bits per character, reducing a 1MB text
into ∼760kB. You can do better than that, realizing that most of the
