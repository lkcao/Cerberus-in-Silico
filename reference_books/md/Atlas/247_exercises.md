# IX Mesoscale > Core-Periphery > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 461-462. Cite as [Atlas/247_exercises.md p.N].

<!-- p.461 -->
core-periphery
461
ery).
2. The discrete model allows to detect such structures by penalizing
periphery-periphery connections. Other approaches, such as the
continuous model, are more flexible and allow for varying degrees
of “coreness”.
3. Core-periphery structures are ubiquitous just as community
structures are, yet a pure core-periphery structure is incompatible
with the general notion of community. In reality, these two meso-
scale organizations of complex networks co-exist on a spectrum.
4. Many real world dynamics may be at the basis of a core-periphery
structure. For instance, geographical agglomeration – i.e. the
creation of a localized core – makes sense when combining skills
to provide complex services in an economy.
5. Nestedness in ecology and economics is another classical core-
periphery structure for bipartite networks. In an archipelago,
islands with the most species have all species, while islands with
few species only have the species that are present in all islands.
32.6
Exercises
1. Install the cpalgorithm library (sudo pip install cpalgorithm)
and use it to find the core of the network using the discrete model
(cpa.BE) and Rombach’s model (cpa.Rombach) on the network
at http://www.networkatlas.eu/exercises/32/1/data.txt. Use
the default parameter values. (Warning, Rombach’s method will
take a while) Assume that Rombach’s method puts in the core all
nodes with a score higher than 0.75. What is the Jaccard coefficient
between the cores extracted with the two methods?
2. The network at http://www.networkatlas.eu/exercises/32/
2/data.txt has multiple cores/communities. Use the Divisive
algorithm from cpalgorithm to find the multiple cores in the
network.
3. http://www.networkatlas.eu/exercises/32/3/data.txt contains
a nested bipartite network. Draw its adjacency matrix, sorting
rows and columns by their degree.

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
