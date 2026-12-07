# IV Centrality > Node Ranking > Reach

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 211-212. Cite as [Atlas/110_reach.md p.N].

<!-- p.211 -->
node ranking
211
4 Mark EJ Newman. A measure
of betweenness centrality based on
random walks. Social networks, 27(1):
39–54, 2005a
5 Ulrik Brandes and Daniel Fleischer.
Centrality measures based on current
flow. In Annual symposium on theoretical
aspects of computer science, pages 533–544.
Springer, 2005
6 Santo Fortunato, Vito Latora, and
Massimo Marchiori. Method to
find community structures based on
information centrality. Physical review E,
70(5):056104, 2004
7 Vito Latora and Massimo Marchiori.
Vulnerability and protection of infras-
tructure networks. Physical Review E, 71
(1):015103, 2005
8 Enys Mones, Lilla Vicsek, and Tamás
Vicsek. Hierarchy measure for complex
networks. PloS one, 7(3):e33799, 2012
in one clique can reach the nodes in the other one. All those paths
passing through the removed edge are lost forever. The surviving
edge between the two most central ones will have a much reduced
edge betweenness centrality: it cannot be used to move between
cliques any more. This consideration holds true not only for the edge
betweenness, but also for the node betweenness.
A relaxed version of betweenness centrality does not use shortest
paths, but random walks (Chapter 11). This simulates the spreading
of information into the network. The definition is similar: this “flow”
centrality is the number of random walker passing through the node
during the information spread event4,5. Just like with the regular
betweenness centrality, also in this case you can take an edge-centric
approach, and count the number of random walks going through a
specific edge. This has been used, for instance, to solve the problem
of community discovery6,7.
14.3
Reach
Reach centrality is only defined for directed networks. The local
reach centrality of a node v is the fraction of nodes in a network that
you can reach starting from v8. From this definition, one can see why
it doesn’t make much sense for undirected networks. If your network
has a single connected component, then all nodes have the same
reach centrality, which is equal to one. That is also the case if your
directed network has only one strongly connected component. In a
strongly connected component there are no “sinks” where paths get
trapped, thus every node can reach any other node.
Figure 14.6: A wheel graph
with a flipped edge. The central
node has the maximum reach
centrality.
However, when you have multiple (or no) strongly connected
components, reach centrality tells you how much you can command
in your network if you’re node v. Consider Figure 14.6. There is a
clear boss in this figure: the central node. Following its edges, you
can reach the entirety of the network. Thus its reach centrality is
equal to one. On the other hand, the node on the top right has an
out-degree of zero. You cannot reach anything from it, thus its reach

<!-- p.212 -->
212
the atlas for the aspiring network scientist
9 John R Seeley. The net of recipro-
cal influence. a problem in treating
sociometric data. Canadian Journal of
Experimental Psychology, 3:234, 1949
10 Mark EJ Newman. Mathematics of
networks. The new Palgrave dictionary of
economics, pages 1–8, 2016b
11 Lawrence Page, Sergey Brin, Rajeev
Motwani, and Terry Winograd. The
pagerank citation ranking: Bringing
order to the web. Technical report,
Stanford InfoLab, 1999
centrality is zero. Reach centralities progressively increase if you
follow the wheel clockwise, as more and more of the network gets
reachable from the nodes’ perspective.
Calculating the reach centrality is trivial. You start from node v
and you explore the graph with a BFS strategy. Once you cannot ex-
plore any more, you stop. The number of nodes you touched divided
by the number of nodes in the network is your reach centrality. This
is linear in the number of edges in the graph.
Reach centrality is a key concept we use to detect the hierarchical
structure of networks, as we will see in Chapter 33.
14.4
Eigenvector
Betweenness centrality shares with closeness a drawback: compu-
tational complexity. Both measures require to calculate all shortest
paths in the network. For large structures, this becomes unfeasible.
The reason fully lies in the shortest paths calculation, which is very
computationally expensive. One could approximate the node’s impor-
tance for connectivity by looking not at shortest paths, but at random
walks.
This is different from the flow centrality I explained at the end of
Section 14.2 because, in this case, we’re not simulating a spreading
event. Instead, we’re looking at infinite length random walks and
we’re not bounded by origin-destination pairs of spreading events.
Here, we are interested in knowing the expected probability of end-
ing up in a node when we perform a random walk in the network.
That is, we start from a random node and we keep choosing to tra-
verse random edges. What’s the likelihood of ending up in node
v?
Calculating all shortest paths takes |V|3 operations. By using
clever linear algebra, running infinite length random walks could
take only |V|2. In fact, we already saw how to calculate the probabil-
ity of ending in a node after an infinite length random walk: it is the
stationary distribution, as I discussed in Section 11.1. By replacing
the expensive step at the basis of betweenness centrality with simple
random walks, you can obtain phenomenal speedups.
We call methods based on this technique “Eigenvector Centrali-
ties”, as the stationary distribution is the leading left eigenvector of
the stochastic adjacency matrix. If you take the straight up stationary
distribution, you obtain what we call the eigenvector centrality9,10.
PageRank
By far, the most famous approach in this category is PageRank11: the
