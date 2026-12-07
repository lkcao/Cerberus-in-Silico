# IX Mesoscale > Core-Periphery

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 450-451. Cite as [Atlas/241_core_periphery.md p.N].

<!-- p.450 -->
1 Shi Zhou and Raúl J Mondragón. The
rich-club phenomenon in the internet
topology. IEEE Communications Letters, 8
(3):180–182, 2004
2 Petter Holme. Core-periphery orga-
nization of complex networks. Phys.
Rev. E, 72:046111, Oct 2005. doi:
10.1103/PhysRevE.72.046111
3 Peter Csermely, András London, Ling-
Yun Wu, and Brian Uzzi. Structure and
dynamics of core/periphery networks.
Journal of Complex Networks, 1(2):93–123,
2013b
4 Vittoria Colizza, Alessandro Flammini,
M Angeles Serrano, and Alessandro
Vespignani. Detecting rich-club ordering
in complex networks. Nature physics, 2
(2):110–115, 2006b
5 Ryan J Gallagher, Jean-Gabriel Young,
and Brooke Foucault Welles. A clarified
typology of core-periphery structure in
networks. arXiv preprint arXiv:2005.10191,
2020
32
Core-Periphery
When you obtain a new network dataset and you plot it for the
first time, in the vast majority of cases you will see a blobbed mess.
This is usually due to the fact that raw network data is usually a
hairball, and you need to backbone it, or perform other data cleaning
tasks, as I detailed in Part VIII. However, in some cases, there is an
unobjectionable truth. It might be that, deep down, your network
really is a hairball.
Many large scale networks have a common topology: a very
densely connected set of core nodes, and a bunch of casual nodes at-
taching only to few neighbors. This should not be surprising. If you
create a network with a configuration model and you have a broad
degree distribution, the high degree nodes have a high probability
of connecting to each other – see Section 18.1. The surprising part
is that the cores of some empirical networks are even denser than
what you’d anticipate by looking at the degree distribution of the
network1!
Since everything that departs from null expectation is interesting,
this phenomenon in real world networks has attracted the attention
of network scientists. They gave a couple of names to this special
meso-scale organization of networks: core-periphery2,3, with the core
sometimes dubbed as “rich club”4.
We already saw the concept of core and periphery when we dis-
cussed node roles and k-core centrality in Section 14.7. Such method
is not included here because it finds a fundamentally different type
of core-periphery structure, which is more similar to a hierarchi-
cal decomposition of the network estimating the centrality of the
nodes5. In this chapter I discuss ways in which you can detect a
core-periphery structure that is less hierarchical and more “hub-
and-spoke”, in which we want to determine which nodes are in
the core and which others are in the periphery. I also discuss the
tension between the ubiquity of core-periphery structures and the
equally common and (only apparently) contradictory presence of

<!-- p.451 -->
core-periphery
451
6 Stephen P Borgatti and Martin G
Everett. Models of core/periphery
structures. Social Networks, 21(4):
375 – 395, 2000. ISSN 0378-8733.
doi: https://doi.org/10.1016/S0378-
8733(99)00019-2
communities in complex networks. Finally, I’ll connect core-periphery
structures with a few real world dynamics that might be able to
generate them.
32.1
Models
There are many ways to extract core-periphery structures from
your networks. However, two methods dominate in the literature,
especially in sociology. These are the discrete and the continuous
model6.
Discrete
Core-periphery networks emerge when all nodes belong to a single
group. Some nodes are well connected while others, while still
being part of that group, are not. In a pure idealized core-periphery
network the nodes can be classified strictly into two classes. The
core nodes are the one with a high degree of interconnectedness.
The periphery nodes are the rest, the ones that are only sparsely
connected in the network.
C
p
p
Nothing
here
Figure 32.1: A toy example of
the Discrete Model for core-
periphery structures. This
adjacency matrix shows, high-
lighted in blue, a dense area of
the network with many connec-
tions. In green, a sparser area:
the periphery. Connections only
go to (or from) a core member,
meaning that in the main diago-
nal in the peripheral area there
are no entries larger than zero.
There can be only two types of connections: between core nodes
– which is the most common edge type, since the core is densely
connected – and between a core-periphery pair. Peripheral nodes do
not connect to each other. In the adjacency matrix, which I show in
Figure 32.1, there’s a big area with no connections. This is known
as the “Discrete Model”. It is a very strict one, and rarely real world
networks comply with this standard. A perfect discrete model in
which the core is composed by a single node is a star.
If you want to detect the core-periphery structure using the dis-
crete model, you have a simple quality measure you want to maxi-
mize. This is ∑
uv
Aij∆uv, with A being the adjacency matrix, and ∆a
matrix with a value per node pair. An entry in ∆is equal to one if
either of the two nodes is part of the core.
