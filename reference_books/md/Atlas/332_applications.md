# XI Graph Mining > Random Walk Embeddings > Applications

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 630-632. Cite as [Atlas/332_applications.md p.N].

<!-- p.630 -->
630
the atlas for the aspiring network scientist
Director
Camera
Knife
Cook
(a)
Director
Camera
Knife
Cook
-Cook
Knife - Cook
(b)
Director
Camera
Knife
Cook
+Director
Knife - Cook
(c)
Figure 43.8: (a) Some node
embeddings we learned from
a knowledge graph. (b-c) Ma-
nipulating node embeddings by
adding-subtracting their vector
representations can uncover
new knowledge.
18 Zhen Wang, Jianwen Zhang, Jianlin
Feng, and Zheng Chen. Knowledge
graph embedding by translating on
hyperplanes. In Twenty-Eighth AAAI
conference on artificial intelligence, 2014b
19 Yankai Lin, Zhiyuan Liu, Maosong
Sun, Yang Liu, and Xuan Zhu. Learning
entity and relation embeddings for
knowledge graph completion. In
Twenty-ninth AAAI conference on artificial
intelligence, 2015
20 Michael Schlichtkrull, Thomas N Kipf,
Peter Bloem, Rianne Van Den Berg, Ivan
Titov, and Max Welling. Modeling re-
lational data with graph convolutional
networks. In European Semantic Web
Conference, pages 593–607. Springer,
2018
21 Maximilian Nickel, Kevin Murphy,
Volker Tresp, and Evgeniy Gabrilovich.
A review of relational machine learning
for knowledge graphs. Proceedings of the
IEEE, 104(1):11–33, 2015
22 Quan Wang, Zhendong Mao, Bin
Wang, and Li Guo. Knowledge graph
embedding: A survey of approaches
and applications. IEEE Transactions on
Knowledge and Data Engineering, 29(12):
2724–2743, 2017a
23 Mingdong Ou, Peng Cui, Jian Pei,
Ziwei Zhang, and Wenwu Zhu. Asym-
metric transitivity preserving graph
embedding. In SIGKDD, pages 1105–
1114, 2016
connections, previously unknown relationships, in the knowledge
graph. Figure 43.8 shows an example.
In the figure, I create the new abstract concept of “knife minus
cook”. By adding “movie director” to such an abstract concept, I
discover the camera-director relationship as equivalent to knife-cook.
Thus the “knife minus cook” is a useful concept, which we might use
for all professions.
Such operations can be done directly from text using Natural
Language Process techniques. What makes this special, is that the
embeddings were created not by looking at natural text, but at the
structure of a knowledge graph. To do this, we need specialized
tools18,19,20. As usual, you can find more details on this problem in
dedicated survey papers21,22.
43.4
Applications
So, what can you do with node embeddings? To cut a story short:
practically everything. We already saw a couple of applications, in
this chapter and in others. Without repeating myself too much, I’ll
spend only a couple of words about the applications we’ve already
seen in the book:
• Community discovery (Part X): if you build embeddings encoding
the similarity of neighbordhoods of nodes (like in Figure 42.1),
then you can feed them into any data clustering algorithm such as
kMeans or DBSCAN and get communities;
• Structural equivalence (Section 15.2): if you build embeddings
encoding the structural similarity of nodes (like in Figure 42.4)
the same data clustering algorithms will identify structurally
equivalent nodes;
• Link prediction23 (Part VII): by comparing the embeddings of
edges that exist against those of edges that do not, you can figure
out which edges should exists, and be predicted;

<!-- p.631 -->
random walk embeddings
631
24 Laurens van der Maaten and Geoffrey
Hinton. Visualizing data using t-sne.
Journal of machine learning research, 9
(Nov):2579–2605, 2008
25 Leland McInnes, John Healy, and
James Melville. Umap: Uniform
manifold approximation and projection
for dimension reduction. arXiv preprint
arXiv:1802.03426, 2018
26 Jian Tang, Jingzhou Liu, Ming Zhang,
and Qiaozhu Mei. Visualizing large-
scale and high-dimensional data. In
WWW, pages 287–297, 2016
• Node role detection (Chapter 15): you can build embeddings to
conform to your expectation of specific roles in the networks, and
classify all nodes based on that.
Here I want to unpack the topic of network visualization, since I
teased it in Section 42.1. We’re going to do a deep dive on network
visualization in Part XIII, but hopefully Section 42.1 did a good job
to make you understand why embeddings are useful in this case.
One could reduce each node into two or three dimensions, and
then simply use them as the (x, y, z) coordinates to display them
spatially. After all, this is what is already being done with traditional
dimensionality reduction techniques: it is the whole selling point
of the quasi-magical t-distributed stochastic neighbor embedding24
(t-SNE) or UMAP25.
In fact, the standard approach includes two steps26. First, you
use your favorite graph embedding technique to reduce all nodes
to vectors of length d. Then, you apply a dimensionality reduction
technique to reduce those d dimensions to two and you plot the
result. Figure 43.9 shows what happens to a relatively simple LFR
benchmark with a high mixing parameter – i.e. communities which
tend to share lots of inter-community edges. In Figure 43.9(a) you
see what a classical network layout would do, while Figure 43.9(b)
shows you a combination of Node2Vec embeddings, reduced with
UMAP. In the latter case, the community structure is more evident.
Imagine what you could do if you could make a more advanced node
embedding, taking into account node attributes, edge weights, and
more!
Another natural application of node embeddings we haven’t seen
so far is graph summarization. We’re going to examine the problem
more in details in Chapter 46. For now, suffice to say that, if two
(a)
(b)
Figure 43.9: An LFR benchmark.
The node color represents
its community affiliation. (a)
Force directed layout (Section
51.1). (b) layout based on node
embeddings via random walks.

<!-- p.632 -->
632
the atlas for the aspiring network scientist
27 Namyong Park, Andrey Kan,
Xin Luna Dong, Tong Zhao, and
Christos Faloutsos. Estimating node
importance in knowledge graphs using
graph neural networks. In Proceedings
of the 25th ACM SIGKDD International
Conference on Knowledge Discovery &
Data Mining, pages 596–606, 2019
28 Elias Khalil, Hanjun Dai, Yuyu Zhang,
Bistra Dilkina, and Le Song. Learning
combinatorial optimization algorithms
over graphs. In Advances in Neural
Information Processing Systems, pages
6348–6358, 2017
29 Mark Heimann, Haoming Shen,
Tara Safavi, and Danai Koutra. Regal:
Representation learning-based graph
alignment. In Proceedings of the 27th
ACM International Conference on Informa-
tion and Knowledge Management, pages
117–126, 2018
30 Zhouhan Lin, Minwei Feng, Cicero
Nogueira dos Santos, Mo Yu, Bing
Xiang, Bowen Zhou, and Yoshua
Bengio. A structured self-attentive
sentence embedding. arXiv preprint
arXiv:1703.03130, 2017
31 Sijie Yan, Yuanjun Xiong, and Dahua
Lin. Spatial temporal graph convo-
lutional networks for skeleton-based
action recognition. In Thirty-Second
AAAI Conference on Artificial Intelligence,
2018
32 Marinka Zitnik, Monica Agrawal, and
Jure Leskovec. Modeling polypharmacy
side effects with graph convolutional
networks. Bioinformatics, 34(13):i457–i466,
2018
nodes have very similar embeddings, we could just collapse them
into the same node. The benefit would be to have a smaller structure
to analyze – less memory and time consumption for your algorithm
– while still preserving the general properties of the network as a
whole.
One common way is to do the following. First, take your graph
and calculate its node embeddings. These, as we saw, are spatial
representations in d dimensions. Then, calculate the pairwise dis-
tance between all these points. You can use the Euclidean distance
or whatever floats your boat. At this point, you can establish a cer-
tain distance k. Nodes that are closer than k get connected together,
otherwise they remain disconnected. This is a graph reconstructed
from the embeddings. You can compare the reconstructed graph with
the original one. The more similar they are, the better the embedding
worked. Figure 43.10 shows an example of this procedure.
You can consider closer points as the same node and summarize
your graph this way. For instance, nodes 7, 8, 9 have the same embed-
ding and thus they could be considered to be the same node, just like
nodes 1, 2, 3.
Other classical applications of graph embeddings are node rank-
ing27, solving classical combinatorial problems like the traveling
salesman problem28, and network alignment29, the problem of fig-
uring out which nodes from two distinct networks might refer to
the same real world entity. This is still limited to the realm of net-
work analysis for network analysis’ sake, but we know we can use
networks – and, therefore, graph embeddings – to solve many more
problems. Some include natural language processing30, computer
vision31, and bioinformatics32, to cite a few pointers.
43.5
Limitations
The classical node embeddings approaches had a lot of issues: they
didn’t capture structural similarity, they ignored node and edge
attributes, etc. These issues were fixed with various new methods,
3
7
8
5
9
2
4
6
1
(a)
7,8,9
6
5
4
1,2,3
(b)
5
6
2
8
9
3
7
4
1
(c)
Figure 43.10: (a) An example
graph. (b) One of the possible
embeddings of (a). The dashed
circles encapsulate the radius
inside which we consider the
nodes as connected together.
(c) The version of graph (a)
reconstructed through its two
dimensional embedding.
