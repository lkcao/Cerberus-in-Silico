# III Simple Properties > Density > Clustering Coefficient

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 181-186. Cite as [Atlas/093_clustering_coefficient.md p.N].

<!-- p.181 -->
density
181
 0
 200
 400
 600
 800
 1000
 1200
 1400
 5
 10
 15
 20
 25
 30
 35
 40
 45
 50
|E|
|V|
Potential Edges
Actual Edges
Figure 12.2: The red line shows
the number of possible edges
(|V|(|V| −
1)/2) in a network
with |V| nodes (x axis). The
blue line shows the number
of actual edges, assuming the
average degree being ¯k = 3.
denominator of the density formula grows quadratically. Each v you
add to V allows |V|(|V| −1) to grow pretty rapidly. Figure 12.2 shows
that as a red line. The numerator, instead, grows practically linearly
– the blue line in Figure 12.2. Each added node will bring only few
edges – three in Figure 12.2 –, as we know that the average degree of
real world networks is low.
12.2
Clustering Coefficient
Global Clustering
Density doesn’t solve all ambiguities you had in the case of the
average degree. Two networks can have the same density and the
same number of nodes, but end up looking quite different from each
other. That is why the ever industrious network scientists created
yet another measure to distinguish between different cases: the
clustering coefficient.
(a)
(b)
Figure 12.3: Both networks
have 13 nodes and 32 edges.
However, their topologies are
different: in the example to
the left the edges are more
“clustered” together.
Consider Figure 12.3: it contains two networks with the same
number of nodes and the same number of edges – thus the same
density. However, they look quite different. There’s more a sense of
“order” in Figure 12.3(a). That is because, in Figure 12.3(a), the edges
are more “clustered” together. That is what the clustering coefficient
aims at estimating quantitatively.
I can sum up the intuition behind the clustering coefficient as
the old adage “The friend of my friend is my friend”. If you have
two friends it’s overwhelmingly likely that they know each other,
because they have something in common: you. You might invite
them – even by accident – to the same event. This sort of dynamics

<!-- p.182 -->
182
the atlas for the aspiring network scientist
2 Paul W Holland and Samuel Lein-
hardt. Transitivity in structural models
of small groups. Comparative group
studies, 2(2):107–124, 1971
in network is called “triadic closure”. A set of three connected nodes
is a triad – Figure 12.4(a). If one member of the triad is connected to
the other two, more often than not the triad will “close”, meaning
that the other two nodes will connect to each other to form a triangle.
“Triangle” is the name we give to a specific network pattern: three
nodes that are all connected to each other, and I show one in Figure
12.4(b).
(a) Triad
(b) Triangle
Figure 12.4: The two possible
connected network patterns
involving three nodes.
A note for computer scientists: do not confuse the clustering
coefficient with the operation you know as “clustering”: the process
of grouping similar rows of a matrix. The latter is a process that in
network science is called community detection – or discovery – and
will be the subject of Part X. The clustering coefficient is simply a
number you return that describes quantitatively how “clustered”
a network looks. A way to dispel the confusion is to use the term
“transitivity”. This takes inspiration from the transitive property: if u
is connected to v and v is connected to z, then u is connected to z too.
To sum up, the clustering coefficient answers the question: how
often does a triad close down into a triangle? What’s the likelihood
that the “friend of my friend is my friend” rule holds in the network?
To answer this question we have to count the number of triads and
the number of triangles in the network. Then the global clustering
coefficient (CC) is simply2: CC = 3 × #Triangles/#Triads. Why do we
have to multiply the number of triangles by three?
Consider Figure 12.5(a). I highlighted a triangle in there. From the
perspective of the node highlighted in blue. The triad is closed by the
edge highlighted in blue. The same holds for the nodes highlighted
in green and purple. That single triangle is closing three triads, that
is the reason why we multiply the number of triangles in the network
by three.
Counting triads is a bit more confusing, but in the end it’s going
to be easy to remember, because it connects with something you
already know. I provide a representation of the process in Figure
12.5(b). In there, I count the number of triads centered on node v,
meaning that we only count the triads that have v connected to both
of its members. This makes it easier, because we only have to look

<!-- p.183 -->
density
183
(a)
v
(b)
Figure 12.5: (a) Counting the
number of triads closed by a
triangle. From each node’s
perspective, a different triad is
closed by the same triangle. (b)
Counting the number of triads
in the network.
3 Jukka-Pekka Onnela, Jari Saramäki,
János Kertész, and Kimmo Kaski.
Intensity and coherence of motifs in
weighted complex networks. Physical
Review E, 71(6):065103, 2005
4 Jari Saramäki, Mikko Kivelä, Jukka-
Pekka Onnela, Kimmo Kaski, and
Janos Kertesz. Generalizations of
the clustering coefficient to weighted
complex networks. Physical Review E, 75
(2):027105, 2007
5 Giorgio Fagiolo. Clustering in complex
directed networks. Physical Review E, 76
(2):026107, 2007
at v’s neighbors. I start by selecting its first neighbor, with the blue
arrow. How many triads do v and the blue neighbor generate? Well,
one for each of the remaining neighbors of v, so I add a blue dot to
each of the neighbors. When I move to the neighbor highlighted by
the green arrow, I perform the same operation adding the green dot.
I don’t have to add one to the neighbor with the blue arrow, because
I already counted that triad.
Sounds familiar? That is because this is the very same process
you apply when you have to count the number of possible edges of
a graph. The number of triads centered on node v is nothing more
that the number of possible edges among kv nodes, with kv being v’s
degree. So, if we want to know the number of triads in a graph, we
simply need to add kv(kv −1)/2 for every v in the graph.
Note that, as you might expect, the clustering coefficient takes
different values for weighted3,4 and directed5 graphs.
I primed you to expect that many statistical properties can be
derived via matrix operations. This is true also for the clustering coef-
ficient. It is done via the powers of the binary adjacency matrix – see
Section 10.1. Triangles are closed paths of length 3, while triads are
paths of length 2. The number of closed walks of length 3 centered
on u is A3
uu, while the number of walks of length 2 passing through u
is A2
uv, with u̸ = v, which results in the formula:
CC =
∑
u A3
uu
∑
u̸=v
A2uv
.
So, let’s calculate the global clustering coefficient for the graph
in Figure 12.6(a). We know how many triads there are in the graph.
How many triangles are there? Here I made my life easier, because it
is rather trivial to count the number of triangles in a planar graph –
a graph you can draw on a 2D plane without intersecting any edges.
There are eight triangles and 48 triads in the network. Thus the

<!-- p.184 -->
184
the atlas for the aspiring network scientist
1
1 5
3
6
1 0
6
3
1
3
1
2
3
4
5
6
7
8
(a)
1
2
3
4
5
(b)
Figure 12.6: (a) Estimating the
global clustering coefficient of
a graph. Each node is labeled
with the number of triads cen-
tered on it, and the numbers
among the edges count the tri-
angles. (b) Estimating the local
clustering coefficient of a node,
counting the triangles to which
it belongs.
global clustering coefficient of the network is CC = 3 × 8/48 = 0.5.
Half of the triads in the network close to form a triangle.
Local & Average Clustering
The fact that the previous subsection was called “global” clustering
should tip you off about the existence of a “local” clustering coef-
ficient. Its definition is rather similar, but it is focused on a single
node. It is the number of triangles to which the node belongs over
the number of triads centered on it. We do not multiply by three the
numerator, because we’re focusing exclusively on the triads of v, that
can then be closed only in one way.
Looking at Figure 12.6(b), let’s try to calculate the local clustering
coefficient of the node highlighted by the arrow. Again, we use
our planar graph to have an easy time counting triangles: there
are five that include node v. We already counted the number of
triples before: it was 15. Thus, the local clustering coefficient of v is
CCv = 5/15 = 0.¯3.
And, hopefully, that’s it. Oh, who am I kidding. Of course there’s
more. Once you have a local clustering coefficient, one might get
curious and desire to calculate the average local clustering coefficient
of the network. This is simply CCavg =
1
|V| ∑
v∈V
CCv. You would
hope that CCavg = CC. No such luck. For the network in Figure
12.7, we know that CC = 0.5. Unfortunately, if you average the CCv
values I used to label each node, you’ll find out that CCavg = 0.648.
So you have to remember that the global and the average clustering
coefficient are two different things, and not to report one as the other.
I closed the previous section with a mantra – “real world networks
are sparse” –, so I want to do it again. However, there’s a surprise
here. If average degrees are low and networks are sparse, wouldn’t
you expect real world networks to have a low clustering too? Instead,
the opposite holds: real world networks are clustered. The power

<!-- p.185 -->
density
185
1/3
1
1/2
1/2
2/3
2/3
1/2
1
2/3
Figure 12.7: I label each node
in the network with its local
clustering coefficient CCv value.
6 Ronald S Burt. Structural holes: The so-
cial structure of competition. University
of Illinois at Urbana-Champaign’s Academy
for Entrepreneurial Leadership Historical
Research Reference in Entrepreneurship,
1992
7 Stephen P Borgatti. Structural holes:
Unpacking burt’s redundancy measures.
Connections, 20(1):35–38, 1997
grid example I used before? It has a CC of 0.1032, which is 150 times
higher than you would expect if its edges were distributed randomly.
The scientific paper citations? It has CC = 0.318, more than 200 times
higher than expected.
This means that these systems might have few connections per
node, but these connections tend to be clustered in the same neigh-
borhood. Nodes tend to close triangles. This is especially true for
social systems. In fact, the protein-protein network I used in Chapter
9 has a clustering of 0.0236, which is still higher than expected. But
in this biological case, we only have a factor of 16, a far cry from the
factor of 200 in the social paper citation system.
Structural Holes & Redundancy
High global or local clustering coefficients in social networks imply
that we expect triangles to close. It follows that, when they don’t, we
consider that weird. Every time there are common neighbors of a
node v that do not connect with each other we call that a structural
hole6. Figure 12.8 shows a network with several structural holes. In
practice, if CCv < 1 then we know there are structural holes around
v. A high CCv means there are a lot of ways to get around node v, so
information can spread freely even if v were to disappear. A low CCv
means that v is fundamental to spread information, since its common
neighbors are hardly connected to each other.
Redundancy7 is a measure that is relatively similar to the local
3
4
5
1
2
Figure 12.8: A network with
several structural holes, for
instance between nodes: 2 and
4, 2 and 5, and 4 and 5.

<!-- p.186 -->
186
the atlas for the aspiring network scientist
clustering coefficient and can measure the presence of structural
holes around a node. The redundancy of node v is the average num-
ber of edges from a neighbor of v to the other neighbors of v. Con-
sidering again Figure 12.8, one can calculate the redundancy of node
1. It has 4 neighbors, so that’s the denominator. Nodes 2 and 4 are
connected with only one of node 1’s neighbors. Node 3 is connected
with two neighbors of node 1. Finally, node 5’s degree with node 1’s
neighbors is zero. Putting everything together: (1 + 1 + 2 + 0)/4 = 1.
De facto, local clustering is a normalized redundancy. If Rv is the
redundancy, then CCv = Rv/(kv −1) – redundancy can be at most
kv −1 because a neighbor of v can only connect to that many other
neighbors of v, it cannot connect with itself, hence the minus one.
12.3
Cliques
When it comes to clustering and density, you cannot do any better
than having all possible edges among the nodes in your network.
A network will contain many subsets of nodes for which this is
true: you pick k nodes in the network and all possible connections
among them are present. This happens often in social networks:
these complete graphs – as we call them – represent tightly knit
groups of friends. They also get a special name: cliques.
(a) 2-clique.
(b) 3-clique.
(c) 4-clique.
(d) 3,2-clique.
Figure 12.9: The clique zoo.
Formally, the definition of a clique is a subgraph of k nodes and
k(k −1)/2 edges – assuming we’re in the usual case of undirected
unipartite networks. The most general way to refer to a clique of
size k is by calling it a k-clique. So an edge, which is a clique of size
two, is a 2-clique (Figure 12.9(a)). A clique with three nodes is a 3-
clique (Figure 12.9(b)), with four nodes we have a 4-clique (Figure
12.9(c)) and, hopefully, you can generalize from that. A few cliques
get special names too, given to their popularity. We already named
the 3-clique in the previous section as a triangle.
The case of bipartite networks is a peculiar one worth mentioning.
As we know from Section 7.1, in bipartite graphs we’re not allowed
to connect nodes of the same type. So, when we define a clique as
a subset of nodes where “all possible connections among them are
present”, we mean something radically different in a bipartite net-
work. Here, we simply mean that all nodes of V1 type are connected
