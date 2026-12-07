# IV Centrality > Node Ranking > Closeness

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 207-209. Cite as [Atlas/108_closeness.md p.N].

<!-- p.207 -->
1 Alex Bavelas. A mathematical model
for group structures. Human organization,
7(3):16, 1948
14
Node Ranking
The most direct way to find the most important nodes in the network
is to look at the degree. The more friends a person has, the more
important she is. This way of measuring importance works well in
many cases, but can miss important information. What if there is a
person with only few friends, but placed in different communities –
just like in Figure 14.1? The removal of such person will create iso-
lated groups, which are now unable to talk to each other. Shouldn’t
this person be considered a key element in the social network, even
with her puny degree?
Figure 14.1: An example of a
social network in which the
degree does not necessarily con-
vey all the information about
node importance.
Many networks scientists agree that she should, and developed
different centrality measures accordingly. Here we focus on a few
examples.
14.1
Closeness
If we want to know the closeness centrality1 of a node v, first we
calculate all shortest paths starting from that node to every possible
destination in the network: P. Each of these paths Pvu has a length,
which is the number of edges you need to cross to get to your desti-
nation. Let’s call it |Pvu| – the length to go from v to u. We sum these
distances in a total distance measure: ∑u |Pvu|. We take the average
of this value by dividing it by the number of all possible destinations
u, which is the number of nodes in the network minus one (the ori-
gin): ∑u |Pvu|/(|V| −1). Then, since the measure is called closeness,

<!-- p.208 -->
208
the atlas for the aspiring network scientist
we don’t want to look at it directly. Closeness is the opposite of dis-
tance. So we actually want the opposite of what we just calculated,
or (|V| −1)/ ∑u |Pvu|. If this looks familiar, that’s because it is. The
closeness centrality of v is nothing more than its inverse average path
length (see Section 13.3), or 1/APLv.
0.53
0.53
0.5
0.8
0.66
0.66
0.53
0.72
0.57
Figure 14.2: A sample network.
Node labels represent the close-
ness centrality value for the
node.
Let’s look at an example – in Figure 14.2. Let’s consider the node
in the bottom left, labeled with 0.5. That is its closeness centrality.
How do we get to that value? First, we start with the nodes directly
connected to it. The shortest paths to get to them is to follow the
direct connections, thus only one edge is crossed. Both neighbors
contribute |Pvu| = 1. Moving on, the two neighbors allow our v node
to access to four mode nodes. These four nodes require to cross an
additional edge, thus they contribute |Pvu| = 2. We are left with two
more nodes that require a third edge to be reached: |Pvu| = 3. So to
recap, the total distance of this node is 1 + 1 (the two direct neighbors)
+2 + 2 + 2 + 2 (the four nodes at distance two) +3 + 3 (the final two
nodes at distance three) = 16. We then take the average (16/(9 −1))
and convert this into a closeness: (9 −1)/16 = 0.5.
The advantage of closeness centrality is that it has a spatial intu-
ition: the closer you are on average to anybody, the more central you
are. Exactly like standing in the middle of a room makes you closer
on average to each member of the crowd in a party than standing in a
corner. Empirically, in the vast majority of networks I analyzed, close-
ness centrality is distributed on a classical bell shape, i.e. normally. If
you use closeness centrality, most of your nodes will have an average
importance. This is not realistic for many networks: we know that
degree distributions are very skewed – the vast majority of nodes are
unimportant, while only a few selected superstars take all the glory.
Why does closeness centrality behave so differently from the de-
gree? How can two nodes with very low degree – for instance equal
to one – have different closeness centrality values so that they end up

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
