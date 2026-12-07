# IX Mesoscale > Hierarchies > Types of Hierarchies

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 462-465. Cite as [Atlas/249_types_of_hierarchies.md p.N].

<!-- p.462 -->
1 Aaron Clauset, Samuel Arbesman,
and Daniel B Larremore. Systematic
inequality and hierarchy in faculty
hiring networks. Science advances, 1(1):
e1400005, 2015
2 Erzsébet Ravasz, Anna Lisa Somera,
Dale A Mongru, Zoltán N Oltvai, and
A-L Barabási. Hierarchical organization
of modularity in metabolic networks.
science, 297(5586):1551–1555, 2002
3 Erzsébet Ravasz and Albert-László
Barabási. Hierarchical organization in
complex networks. Physical review E, 67
(2):026112, 2003
4 Haiyuan Yu and Mark Gerstein.
Genomic analysis of the hierarchical
structure of regulatory networks.
Proceedings of the National Academy of
Sciences, 103(40):14724–14731, 2006
5 A Vazquez, R Dobrin, D Sergi, J-
P Eckmann, ZN Oltvai, and A-L
Barabási. The topological relationship
between the large-scale attributes and
local interaction patterns of complex
networks. Proceedings of the National
Academy of Sciences, 101(52):17940–17945,
2004
6 Peter Csermely, Tamás Korcsmáros,
Huba JM Kiss, Gabor London, and Ruth
Nussinov. Structure and dynamics of
molecular networks: a novel paradigm
of drug discovery: a comprehensive
review. Pharmacology & therapeutics, 138
(3):333–408, 2013a
7 Samuel Johnson and Nick S Jones.
Looplessness in networks is linked to
trophic coherence. Proceedings of the
National Academy of Sciences, 114(22):
5618–5623, 2017
33
Hierarchies
We usually represent organizations with networks. Each person in
the company is a node. Directed edges connect nodes. They usually
flow from the superior to the subordinate, from the coordinator to
its team. These networks have a particular structure. In an ideal
organization, there is a single head. If this were a corporation, that
would be the CEO. The head commands a small group, its top level
executives. They, in turn, have their own team of managers. The
managers command their own groups, and so on and so forth, until
we get to the foot soldiers.
Hierarchical networks arise not only in social systems1, but also –
and especially – in biological ones2,3,4,5,6,7.
This is some sort of core-periphery structure (Chapter 32), with a
few distinctions.
First, in core-periphery there’s still some degree of horizontal con-
nections. People at the same level are able to connect to each other.
In a perfect hierarchy that is not the case: horizontal connections are
banned. You can assign each worker to a level, and workers can only
connect to lower level – and being connected by higher levels.
Second, usually hierarchical networks are directed, while core-
periphery normally doesn’t care all that much about the direction of
the edges.
We can then consider hierarchies as some sort of special case of
core-periphery structures. In this chapter we’ll explore the concept
of hierarchical networks, as it can be interpreted in multiple ways.
We’re then going to introduce key concepts – and the main methods
using such concepts – to estimate the “hierarchicalness” of a directed
network.
33.1
Types of Hierarchies
When talking about “hierarchies” in complex networks, researchers
mainly refer to three related but distinct concepts. We can classify

<!-- p.463 -->
hierarchies
463
8 Enys Mones, Lilla Vicsek, and Tamás
Vicsek. Hierarchy measure for complex
networks. PloS one, 7(3):e33799, 2012
9 Caterina De Bacco, Daniel B Lar-
remore, and Cristopher Moore. A
physical model for efficient ranking in
networks. Science advances, 4(7):eaar8260,
2018
them in three categories: order, nested, and flow hierarchy8. I’ll
present the three of them in this section, noting how this chapter will
then only focus on flow hierarchy. Order and nested hierarchies are
covered elsewhere in this book with different names.
Order
In an order hierarchy, the objective is to determine the order in which
to sort nodes. We want to place each node to its corresponding level,
according to the topology of its connections. Usually, this is achieved
by calculating some sort of centrality score. The most central nodes
are placed on top and the least central on the bottom.
5
7
6
4
1
2
8
3
9
(a)
6
5
4
1
8
2
7
3
9
(b)
Figure 33.1: (a) A toy network.
(b) Its order hierarchy. I place
nodes in descending order of
betweenness centrality from top
to bottom.
Figure 33.1 provides an example of detecting an order hierarchy in
a toy network, using betweenness centrality as the guiding principle.
Node 5 has the highest betweenness centrality, followed by node
3 and then node 9. All other nodes have the same betweenness
centrality – equal to zero.
Perhaps, the most famous example in this class is SpringRank9.
SpringRank only works for directed networks. It sees an u ←v edge
as a sign that node u is above v in the hierarchy. SpringRank tries
to put all nodes in a specific height – hu and hv for nodes u and v
respectively. As the name suggests, it sees each edge as a spring.
Therefore, for any positioning hu and hv of the nodes, it can calculate
the energy in the spring, which is Huv = 1
2(hu −hv −1)2 – this is
the literal amount of energy in a literal spring of that literal size, it’s
a purely physical approach. Once you have the energy for a pair of
nodes, you can calculate the energy for the entire network, which is
the sum of the energies of all edges that exist or, mathematically:
HG = ∑
u,v∈V
AuvHuv = 1
2 ∑
u,v∈V
Auv(hu −hv −1)2,
the Auv term is the adjacency matrix and will cancel to zero the

<!-- p.464 -->
464
the atlas for the aspiring network scientist
energies of edges that don’t exists, because in that case Auv = 0. Then
SpringRank finds a few clever ways to minimize this quantity, which
involve the pseudoinverse of the Laplacian we discussed in Section
11.4.
In general, solutions to the order hierarchy result in a continuous
value of each node in the network that puts it on the y axis on a line.
This is quite literally equivalent to finding a ranking of nodes in the
network. One can easily see that we already covered this sense of
hierarchical organization of complex networks. The order hierarchy is
nothing more than a different point of view of node centrality. Thus,
I refer to Chapter 14 for a deeper discussion on the topic.
Nested
Nested hierarchy is about finding higher-order structures that fully
contain lower order structures, at different levels ultimately ending
in nodes. In the corporation example, the largest group is the cor-
poration itself, encompassing all workers. We can first subdivide
the corporation into branches, if it is a multinational, they could
be regional offices. Each office can be broken down into different
departments, which have teams and, finally, the workers in each
team.
5
7
6
4
1
2
8
3
9
(a)
1
6
7
4
5
3
2
8
9
(b)
Figure 33.2: (a) A toy network.
Colored circles delineate nested
substructures. (b) Its nested
hierarchy, according to the
highlighted substructures. Each
node and substructure is con-
nected to the substructure it
belongs to.
Figure 33.2 provides an example of detecting a nested hierarchy in
a toy network. This is usually done by detecting smaller and smaller
densely connected units in the network. Note how, in this case, the
hierarchy does not place nodes on levels, but organizes the detected
substructures.
This is equivalent to performing hierarchical community discovery
on complex networks. Thus, I refer to Chapter 37 for further reading.
Flow
In a flow hierarchy, nodes in a higher level connect to nodes at the
level directly beneath it, and can be seen as managers spreading infor-

<!-- p.465 -->
hierarchies
465
mation or messages to the lower levels. We call it a “flow” hierarchy
because you can see the highest level node as the origin of a flow,
which hits first the nodes at the level directly beneath it, and so on
until it reaches the leaves of the network: the nodes at the bottom
layer.
5
7
6
4
1
2
8
3
9
(a)
8
6
5
7
4
3
2
1
9
(b)
Figure 33.3: (a) A toy network.
(b) Its flow hierarchy.
Figure 33.3 provides an example of detecting a flow hierarchy in a
toy network. Note how it tends to have high centrality nodes on top,
like the order hierarchy, but it creates a substantially different orga-
nization. Nodes directly connected to a given level tend to belong to
the level immediately beneath it, no matter their different centrality
values. One could think that the order hierarchy is a special case of
flow hierarchy, but that is incorrect: in a flow hierarchy all nodes
belonging to a level need to connect to the level directly below and
above, while that’s not the case for the order hierarchy. Moreover,
the order hierarchy is just something we add on top of a node-level
measure (centrality), while the flow hierarchy is a meso-level analysis:
it describes how groups of nodes – the ones at different hierarchical
levels – relate to each other.
Since this concept is not covered elsewhere in this book, I focus
on flow hierarchies for the rest of this chapter. There are four main
approaches to detect hierarchies and quantify the hierarchicalness of
real world directed networks. They are: cycle-based Flow Centrality,
Global Reach Centrality (GRC), Agony, and Arborescence.
From now on, we always assume that the network we’re analyzing
is directed.
33.2
Cycles
I introduced the concept of cycles in Section 10.2: special paths
that start and end in the same node. Cycles are natural enemies of
hierarchies. There is no way to have a perfect hierarchy if you have
a cycle in your network. In a perfect hierarchy, you can always tell
who’s your boss. Your boss will never take orders from you, nor from
