# IX Mesoscale > Quantitative Assortativity > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 449-450. Cite as [Atlas/240_exercises.md p.N].

<!-- p.449 -->
quantitative assortativity
449
income, or tax fraud – will get its own paradox for free.
31.4
Summary
1. Assortativity works not only on qualitative, but also on quanti-
tative attributes. The most studied case is degree assortativity:
the tendency of high degree nodes to connect to other high de-
gree nodes (degree assortative) or to low degree nodes (degree
disassortative).
2. You can calculate degree assortativity – or any quantitative assorta-
tivity – by correlating the attribute values at the endpoints of each
edge. Alternatively, you can correlate a node’s attribute value with
the average of their neighbors.
3. Graph generators usually are unable to provide degree assortative
networks, but there are postprocessing techniques that can induce
either degree assortativity or degree disassortativity.
4. By a cruel mathematical property of degree distributions, social
systems are affected by the friendship paradox: the average person
has fewer friends than their friends on average.
5. Even crueler, since in social system happiness is usually correlated
with the number of friends a person has, the friendship paradox
also implies than the average person is less happy than their
friends on average. So it’s not just you.
31.5
Exercises
1. Draw the degree assortativity plots of the network at http://
www.networkatlas.eu/exercises/31/1/data.txt using the first
(edge-centric) and the second (node-centric) strategies explained
in Section 31.1. For best results, use logarithmic axes and color the
points proportionally to the logarithmic count of the observations
with the same values.
2. Calculate the degree assortativity of the network from the previ-
ous question using the first (edge-centric Pearson correlation) and
the second (node-centric power fit) strategies explained in Section
31.1.
3. Prove whether the network from the previous questions is affected
or not by the friendship paradox.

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
