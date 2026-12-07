# XI Graph Mining > Random Walk Embeddings > Heterogeneous Graph Embeddings

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 628-630. Cite as [Atlas/331_heterogeneous_graph_embeddings.md p.N].

<!-- p.628 -->
628
the atlas for the aspiring network scientist
13 Shiyu Chang, Wei Han, Jiliang Tang,
Guo-Jun Qi, Charu C Aggarwal, and
Thomas S Huang. Heterogeneous net-
work embedding via deep architectures.
In SIGKDD, pages 119–128, 2015
– although some edges are allowed to have a weight of zero and
so appear non-existent, I explain later why that is the case. The
embeddings are built using DeepWalk on G′ rather than G.
1
2
3
4
5
6
(a)
5
4
3
2
1
6
6
5
4
3
2
1
6
5
4
3
2
1
Layer 1
Layer 2
Layer 3
(b)
Figure 43.6: (a) The original
graph. (b) The multilayer net-
work Struct2Vec builds. I only
show one set of interlayer cou-
plings, in green, for node 1. The
line thickness is proportional
to the edge’s (and coupling’s)
weight.
You might think: what’s the point of doing random walks on a giant
clique? Well, it all comes down to the weights of those edges, which
guide the random walker to explore structurally similar nodes. A u, v
edge in layer i has a weight proportional to the structural similarity
of u and v at distance i. In practice, you take the set of all nodes
at i distance to u and you compare it with the set of all nodes at i
distance to v. Struct2vec compares them using the degrees of these
nodes, enforcing a structural similarity function that says that two
nodes are i-structurally similar if the nodes at distance i from them
have similar degree sequences. Note that, in Figure 43.6, some nodes
appear disconnected: they are actually connected with an edge
weight of zero, because of their low structural similarity.
G′ is more useful than G because, when the random walk transi-
tions to any layer that is not the first, it can explore nodes that are far
apart more easily. Once the random walker reaches the last layer k, in
one step it can transition between the two farthest apart nodes in G –
because that layer represents the diameter.
The random walker can transition to a different layer via inter
layer couplings – in Figure 43.6 I show only two of them, in green.
These couplings connect node u to itself in the neighboring layers –
so u in layer i connects to itself in layers i + 1 and i −1. The strength
of the coupling is proportional to u’s average similarity to all other
nodes in layer i. If u is similar to all layer i nodes, then it’s more
informative to go up one layer to i + 1.
43.3
Heterogeneous Graph Embeddings
Graph embedding techniques, regardless of their chosen approach,
need to be adapted to be able to handle heterogeneous13 and mul-
tilayer networks, networks where nodes and/or edges can be of

<!-- p.629 -->
random walk embeddings
629
14 Yuxiao Dong, Nitesh V Chawla, and
Ananthram Swami. metapath2vec:
Scalable representation learning for
heterogeneous networks. In SIGKDD,
pages 135–144, 2017
15 Yu Shi, Qi Zhu, Fang Guo, Chao
Zhang, and Jiawei Han. Easing em-
bedding learning by comprehensive
transcription of heterogeneous informa-
tion networks. In Proceedings of the 24th
ACM SIGKDD International Conference
on Knowledge Discovery & Data Mining,
pages 2190–2199, 2018
16 Maximilian Nickel, Volker Tresp,
and Hans-Peter Kriegel. A three-way
model for collective learning on multi-
relational data. In Icml, volume 11, pages
809–816, 2011
17 Jens Lehmann, Robert Isele, Max
Jakob, Anja Jentzsch, Dimitris Kon-
tokostas, Pablo N Mendes, Sebastian
Hellmann, Mohamed Morsey, Patrick
Van Kleef, Sören Auer, et al. Dbpedia–a
large-scale, multilingual knowledge
base extracted from wikipedia. Semantic
Web, 6(2):167–195, 2015
multiple different types. For instance, one could adopt the metapath
approach14 we saw in Section 24.2 when talking about link prediction
in multilayer networks. The problem with heterogeneous networks
is that there are some node types that are more dominant – i.e. con-
nected – than others. Their representations would then be extremely
noisy. In metapath2vec, the problem is solved by switching one’s
attention from nodes to metapaths.
H
Figure 43.7: A troubling set
of connections in an heteroge-
neous network: a paper with
hundreds of co-authors.
Figure 43.7 shows a stylized depiction of the issue. The paper
reporting the discovery of the Higgs boson has 5, 154 co-authors.
Every pair of co-authors is a valid path in the co-authorship network.
As a result, the embedding of the node representing the paper is
extremely noisy, as it could be visited by 107 walks of length 2, not
even counting the ones that could lead you back to your origin node.
But by instead focusing on each of the metapaths (Section 24.2), we
will have a much cleaner signal.
Another way to deal with heterogeneous networks is to infer
different embeddings for different edge types15. Let’s say you have
two nodes of different types: a conference venue c and a topic t. They
are connected to the same node a, an author, who published in that
conference and in that topic, but not at the same time. Thus, c and
t are not connected and not similar to each other. Then a will be
equidistant from them. However, when we focus on the “author-
topic” edge type, a will be closer to t, and when we focus on the
“author-conference” edge type, a will be closer to c.
Knowledge Graph Embedding16 is particularly popular and
well-suited for these techniques and that’s why I dedicate some
space to it. This is the application of graph embedding techniques
on knowledge graphs. Knowledge graphs are graphs of entities
related to each other by a certain semantic. De facto, these are special
heterogeneous networks. Examples of knowledge graphs are, for
instance, DBPedia17, Wikidata, and more. What makes them special
is their massive size and the rich semantics behind the connections.
In such cases, graph embedding techniques acquire a special mean-
ing. We are now establishing relations between concepts, building a
way to determine that, for instance, knives are to cooks what cameras
are to movie directors. This allows us to create automatically new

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
