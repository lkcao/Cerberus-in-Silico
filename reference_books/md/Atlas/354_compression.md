# XII Holistic Network Analysis > Graph Summarization > Compression

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 672-674. Cite as [Atlas/354_compression.md p.N].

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

<!-- p.673 -->
graph summarization
673
13 Saket Navlakha, Rajeev Rastogi,
and Nisheeth Shrivastava. Graph
summarization with bounded error. In
Proceedings of the 2008 ACM SIGMOD
international conference on Management of
data, pages 419–432, 2008
14 Paolo Boldi and Sebastiano Vigna. The
webgraph framework i: compression
techniques. In Proceedings of the 13th
international conference on World Wide
Web, pages 595–602, 2004
15 Sebastian E Ahnert. Power graph
compression reveals dominant relation-
ships in genetic transcription networks.
Molecular BioSystems, 9(11):2681–2685,
2013
16 Danai Koutra, U Kang, Jilles Vreeken,
and Christos Faloutsos. Vog: Summariz-
ing and understanding large graphs. In
Proceedings of the 2014 SIAM international
conference on data mining, pages 91–99.
SIAM, 2014
17 Neil Shah, Danai Koutra, Tianmin
Zou, Brian Gallagher, and Christos
Faloutsos. Timecrunch: Interpretable
dynamic graph summarization. In
Proceedings of the 21th ACM SIGKDD
International Conference on Knowledge
Discovery and Data Mining, pages
1055–1064, 2015
times the character “h” follows specific other characters and so on.
In practice, you’re modeling your text with a model M. Encoding M
takes some bits, but it saves many more. This is following the same
philosophy as the Infomap community discovery approach we saw in
Section 35.2.
Translating this into graph-speak, you want to construct a model
M of your graph G so that the length L describing both is minimal,
or: min L(G, M) = L(M) + L(G|M). An example13 creates M using a
two-step code: (i) each super node in the summary is connected, in
the original graph, to all nodes in all super nodes adjacent to it in the
summary; and (ii) we correct every edge mistake with an additional
instruction.
1
5
7
4
2
6
8
3
(a)
1
7,8
2,3
4,5,6
+ (1,5)
- (4,8)
(b)
Figure 46.4: (a) An input graph.
(b) Its summarization via mini-
mization of description length.
I label each super node with the
list of nodes it contains. On the
bottom, the additional rules we
need to reconstruct (a).
Figure 46.4 shows the approach. The original graph in Figure
46.4(a) can be compressed in the graph in Figure 46.4(b). However,
the summary is not perfect. It assumes the existence of an edge that
does not really exist, and it misses another edge that exists. We add
these two rules to the model M and now the summary is a perfect
reconstruction of Figure 46.4(a). In Figure 46.4(b) we say that nodes 7
and 8 are connected to nodes 4, 5, and 6. This is mostly accurate, but
not completely correct: we need the additional rule that nodes 4 and
8 do not connect to each other.
The objective now is to find the best combination of summary
and additional rules that uses as little information as possible, given
or take a margin of error you can set as parameter. There are many
information-theoretic approaches in this category14,15,16.
A natural domain of application for compression-based summa-
rization is in the description of evolving networks. In practice, one
has many snapshots of the same network and they are trying to re-
construct what the whole network looks like17. The idea is to find the
model that is able to best represent all the snapshots you collected.
You might feel like aggregation and compression are basically
the same category. After all, if you look at Figure 46.4, what you’re
seeing is basically an aggregation strategy. The fundamental differ-
ence between the two categories is the existence of the model M. In
aggregation, there is no M: we simply brute force our way through

<!-- p.674 -->
674
the atlas for the aspiring network scientist
18 Zeqian Shen, Kwan-Liu Ma, and
Tina Eliassi-Rad. Visual analysis of
large heterogeneous social networks
by semantic and structural abstraction.
IEEE transactions on visualization and
computer graphics, 12(6):1427–1439, 2006
19 Cheng-Te Li and Shou-De Lin. Ego-
centric information abstraction for
heterogeneous social networks. In 2009
International Conference on Advances
in Social Network Analysis and Mining,
pages 255–260. IEEE, 2009
the graph to save every node or edge we can, regardless whether
we’re uncovering common patterns or not. The existence of M in the
compression category, instead, forces us only to perform an aggrega-
tion if it results in a leaner and more elegant M. As a consequence,
M itself is an important result of the procedure, because it contains
information about the common patterns you can find in your original
structure.
46.3
Simplification
In this class we group solutions that are the lovechildren of network
sampling (Chapter 29) and backboning (Chapter 27). The idea here is
not to create “super nodes” like in the previous two classes. Here, we
look at the original structure. However, we simplify it by removing
nodes and edges that we consider “unimportant”. Sampling and
backboning techniques can be considered simplification strategies
that are purely structural: they only use information coming from the
graph’s topology.
Daniel Craig
Tim Burton
Johnny Depp
Eva Green
Bernardo Bertolucci
Helena Bonham 
Carter 
Timur Bekmambetov
(a)
Helena Bonham 
Carter 
Johnny Depp
Eva Green
(b)
Figure 46.5: (a) An input graph:
directors (in blue) and actors
(in red) connected if they collab-
orated with each other. (b) Its
simplification via the selection
of only actor-type nodes di-
rectly connected to Tim Burton.
Those are not the only valid approaches. If the graph also has
metadata attached to nodes – or edges – we can exploit them. For
instance, Ontovis18 allows the simplification of the graph via the
specification of a set of attribute values we’re interested in studying.
For instance, the graph in Figure 46.5(a) can be simplified into the
one in Figure 46.5(b), if we’re only interested in knowing the rela-
tionships between actors (node type value) working with Tim Burton
(topology attribute).
Ontovis finds the best way to simplify the graph, primarily fo-
cusing on its visual characteristics when plotted in 2D: it is first
and foremost a visualization-aiding tool. Ontovis focuses on node
attributes, but one could also switch their focus to edges19.
Note, also, that another difference with sampling is that, in graph
simplification, we are not really interested in preserving any spe-
cific property of the original graph. This is, instead, a core focus of
