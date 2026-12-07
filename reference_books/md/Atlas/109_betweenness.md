# IV Centrality > Node Ranking > Betweenness

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 209-211. Cite as [Atlas/109_betweenness.md p.N].

<!-- p.209 -->
node ranking
209
Figure 14.3: The closeness cen-
trality lottery. The blue and
green nodes are new to the net-
work and only have one edge
to attach. The green node is
lucky, and connects to a central
hub. The blue node is unlucky
and connects to a peripheral
node. Thus nodes with the very
same low degree end up with
radically different closeness
centrality values.
2 Jac M Anthonisse. The rush in a
directed graph. Stichting Mathematisch
Centrum. Mathematische Besliskunde, (BN
9/71), 1971
3 Linton C Freeman, Douglas Roeder,
and Robert R Mulholland. Centrality in
social networks: Ii. experimental results.
Social networks, 2(2):119–141, 1979
distributing normally instead of on a skewed arrangement? One pos-
sible explanation is that edge creation is a lottery. The many nodes
with degree equal to one that you have in broad degree distributions
can get lucky with their choice of neighbor. Sometimes, like in the
case of the green node in Figure 14.3, the neighbor is a hub. The
green node’s closeness centrality will then be high, because it is just
one extra hop away from the hub itself – which is very central. Some-
times the new node will attach itself to the periphery – like the blue
node in Figure 14.3 –, and thus have a very low closeness centrality.
14.2
Betweenness
Network scientists developed betweenness centrality2,3 to fix some of
the issues of closeness centrality. Differently from closeness, with be-
tweenness we are not counting distances, but paths. We still calculate
all shortest paths between all possible pairs of origins and destina-
tions. Then, if we want to know the betweenness of node v, we count
the number of paths passing through v – but of which v is neither an
origin nor a destination. In other words, the number of times v is in
between an origin and a destination. If there is an alternative way of
equal distance to get from the origin to the destination that does not
use v, we discount the contribution of the path passing through v to
v’s betweenness centrality. I provide an example in Figure 14.4.
The total number of paths that can pass through a node – ex-
cluding the ones for which it is the origin or the destination – are
(|V| −1)(|V| −2) in a directed network, and (|V| −1)(|V| −2)/2 in
an undirected one.
One intuitive way to think about betweenness centrality is asking
yourself: how many paths would become longer if node v would
disappear from the network? How much is the network structure
dependent on v’s presence? Since real world networks have hubs
which are closer to most nodes, the shortest paths will use them
often. As a result, betweenness centrality distributes over many

<!-- p.210 -->
210
the atlas for the aspiring network scientist
Figure 14.4: An example on
how to calculate the between-
ness centrality of the node
marked with the gray arrow.
The shortest paths passing
through it – in green – con-
tribute to its betweenness
centrality. If there are n alterna-
tive paths not passing through
the node, then the path con-
tributes only 1/n to the node’s
centrality – I show an example
in blue.
orders of magnitude, just like the degree. Unlike the degree, it takes
into account more complex information than simply the number of
connections.
The concept underlying betweenness centrality can be extended to
go beyond nodes. You can use it to gauge the structural importance
of edges. The definition is the same: the betweenness of an edge is
the (normalized) count of shortest paths using the edge. If applied to
connections, we call this measure “edge betweenness”. This is a key
concept especially for the field of community discovery, as we will
find out in Part X.
Figure 14.5: In this network the
edge thickness is proportional
to its edge betweenness value.
The node size is proportional to
the node betweenness.
Figure 14.5 shows an example of edge betweenness centrality.
The intuition here is the same: the edge betweenness is the number
of paths that would get longer if the edge were to disappear. Note,
though, that if we remove the edge from the network, almost all of
the edge betwenness centralities will have to be recalculated. It is
very hard to figure out the second order effects of the edge disappear-
ance on the shortest paths of the network. The edge betweenness of
some edges might increase by one, but it is not easy to understand
which ones.
In some cases – and actually this might be very likely – the net-
work will be broken up into multiple components, meaning that
no edge will increase its betweenness and, instead, many will lose
part of their centrality. That is because now there will be many node
pairs that cannot reach each other any more. Consider again Figure
14.5: once we remove one of the two most central edges, no node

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
