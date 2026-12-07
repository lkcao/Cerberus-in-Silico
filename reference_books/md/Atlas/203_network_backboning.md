# VIII The Hairball > Network Backboning

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 381-382. Cite as [Atlas/203_network_backboning.md p.N].

<!-- p.381 -->
1 Daniel A Spielman and Shang-Hua
Teng. Nearly-linear time algorithms
for graph partitioning, graph sparsifi-
cation, and solving linear systems. In
Proceedings of the thirty-sixth annual ACM
symposium on Theory of computing, pages
81–90, 2004
2 Venu Satuluri, Srinivasan
Parthasarathy, and Yiye Ruan. Lo-
cal graph sparsification for scalable
clustering. In Proceedings of the 2011
ACM SIGMOD International Conference
on Management of data, pages 721–732,
2011
3 Daniel Damir Harabor, Alban Grastien,
et al. Online graph pruning for pathfind-
ing on grid maps. In AAAI, pages
1114–1119, 2011
4 Zhuang Liu, Mingjie Sun, Tinghui
Zhou, Gao Huang, and Trevor Darrell.
Rethinking the value of network
pruning. arXiv preprint arXiv:1810.05270,
2018c
27
Network Backboning
Network backboning is the problem of taking a network that is
too dense and removing the connections that are likely to be not
significant – or “strong enough”. If you ever found yourself in a
situation thinking “there are too many edges in this network, I’m
going to filter some out”, then you performed network backboning.
Even if it is rarely explicitly labeled like that, network backboning is
one of the most common tasks performed in network analysis.
There are many reasons why you would want to backbone your
network. First, this is a book part about hairballs. If your network
is a hairball, meaning that the tangle of connections is too dense
to reach any meaningful conclusion, you might want to sparsify
your network. Graph sparsification1,2 – sometimes called “pruning”
in combinatorics3 and neural networks4 – could be an alternative
name for backboning, but it is often used in a more narrow context,
namely the second application field of backboning: your network
simply has too many connections to be computationally tractable
and so you need to filter out the ones that are unlikely to affect
your computation. Finally, a third scenario might be the presence of
noise: you don’t know whether the edges you’re observing are real
connections and you need a statistical test to determine that. This
overlaps with the notion of measurement error – which is the topic
of Chapter 28 –, but it is slightly different. The techniques presented
in this chapter aim to remove connections that are likely to be noisy,
while in Chapter 28 we will see how to deal with such connections
without removing them, mainly via the use of probabilistic networks.
When wearing its “graph sparsification” hat, network backboning
could be confused with graph summarization: the task of taking a
large complex network and reducing its size so that we can describe
it better. However, there is a crucial difference between the two tasks:
one of the central objectives of graph summarization is to reduce
the number of nodes of the network as much as possible, often even
merging them into “meta nodes”. This is exactly the opposite of what

<!-- p.382 -->
382
the atlas for the aspiring network scientist
5 Michele Tumminello, Salvatore
Micciche, Fabrizio Lillo, Jyrki Piilo,
and Rosario N Mantegna. Statistically
validated networks in bipartite complex
systems. PloS one, 6(3):e17994, 2011
6 Riccardo Marcaccioli and Giacomo
Livan. A pólya urn approach to
information filtering in complex
networks. Nature Communications, 10(1):
745, 2019
7 Filippo Radicchi, José J Ramasco, and
Santo Fortunato. Information filtering
in complex weighted networks. Physical
Review E, 83(4):046101, 2011
backboning wants to do: in network backboning you do not merge
nodes and you want to keep as many as possible in your network.
The reason is that you want to let the strong connections emerge,
but you want to preserve all the entities in your data. If you remove
nodes from your network, you cannot describe them directly any
more in your analysis. In a nutshell, network backboning wants to
allow you to perform node- and global-level analyses, while graph
summarization only focuses on empowering meso-level analysis
(Part IX) where you lose sight of the single individual nodes. For this
reason, graph summarization has its own chapter (Chapter 46) in a
totally different part of this book.
There are several network backboning methods which aim to
tackle this problem. I’ll look at a few techniques divided in two
macro categories: structural approaches (naive thresholding, Doubly
Stochastic, High Salience Skeleton, convex network reduction), and
statistical ones (Disparity Filter, Noise Corrected). These are, to the
best of my knowledge, the most used and are the ones that I’m the
most familiar with. There are other backboning methods, many of
which are based on the same “urn extraction” procedure we’ll see in
depth when we talk about the noise-corrected backbone: for bipartite
networks5, using Polya urns6, and more. Another common approach
is to create a null version of the observed network and testing the
edge weights against such expectation7, in line with the disparity
filter we’ll see.
Note that finding the maximum spanning tree, planar maximally
filtered graphs, and the triangulated maximally filtered graphs could
also be considered a way to perform structural network backboning,
and they were covered in Section 13.4.
The vast majority of methods in this area of research work on
weighted networks. You could, in principle, apply some of them to
unweighted networks as well, but you might fall off the use cases
that were taken in consideration when developing such algorithms.
27.1
Naive
The reason not many network researchers mention the backboning
problem is because they usually apply a limited set of naive strate-
gies and do not recognize it as a problem in itself. In fact, there is
an easy naive solution that most researchers apply without a second
thought. If we have a weighted network and we want to keep the
“strongest connections”, we sort them in decreasing order of intensity.
We decide a threshold, a minimum strength we accept in the network.
Everything not meeting the threshold is discarded.
Figure 27.1 provides a vignette of this procedure. There are two
