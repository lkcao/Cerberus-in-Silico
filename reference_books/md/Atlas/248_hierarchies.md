# IX Mesoscale > Hierarchies

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 462-462. Cite as [Atlas/248_hierarchies.md p.N].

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
