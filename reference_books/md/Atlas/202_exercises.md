# VIII The Hairball > Bipartite Projections > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 380-381. Cite as [Atlas/202_exercises.md p.N].

<!-- p.380 -->
380
the atlas for the aspiring network scientist
statistical significance.
3. Real world bipartite networks have broadly distributed degrees
which might make your projection close to a fully connected
clique. Then you need a smart weighting scheme to aid you in
removing weak connections.
4. You could use standard vector distances (cosine, euclidean, cor-
relation) but we have specialized network-aware techniques. For
instance, considering nodes as allocating resources to their neigh-
bors, inversely proportional to the number of neighbors they have
(hyperbolic).
5. In resource allocation, you also have nodes sending resources, but
you take two steps instead of one: you’re not discounting only for
the degree of nodes of type one, but also for the degree of nodes of
type two.
6. Finally, you can also do resource allocation with infinite length
random walks by looking at the stationary distribution. The
resulting edge weights from all these techniques can create very
different network topologies.
26.8
Exercises
1. Perform a network projection of the bipartite network at http:
//www.networkatlas.eu/exercises/26/1/data.txt using simple
weights. The unipartite projection should only contain nodes of
type 1 (|V1| = 248). How dense is the projection?
2. Perform a network projection of the previously used bipartite
network using cosine and Pearson weights. What is the Pearson
correlation of these weights compared with the ones from the
previous question?
3. Perform a network projection of the previously used bipartite
network using hyperbolic weights. Draw a scatter plot comparing
hyperbolic and simple weights.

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
