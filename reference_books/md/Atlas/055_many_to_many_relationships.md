# II Graph Representations > Extended Graphs > Many-to-Many Relationships

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 110-113. Cite as [Atlas/055_many_to_many_relationships.md p.N].

<!-- p.110 -->
110
the atlas for the aspiring network scientist
24 Michael Szell, Renaud Lambiotte,
and Stefan Thurner. Multirelational
organization of large-scale social
networks in an online world. Proceedings
of the National Academy of Sciences, 107
(31):13636–13641, 2010
25 Vitaly Ivanovich Voloshin. Introduction
to graph and hypergraph theory. Nova
Science Publishers Hauppauge, 2009
26 Alain Bretto. Hypergraph theory: An
introduction. Mathematical Engineering.
Cham: Springer, 2013
or “I don’t trust this person”. For instance, in an online game, you
can have multiple positive relationships like being friend or trading
together; and multiple reasons to have a negative relationship, like
fighting each other, or putting a bounty on each other heads.
A key concept in signed networks is the one of structural balance.
Since this is mostly related to the link prediction problem, I expand
on this in Section 24.1.
Positive and negative relationships have different dynamics. For
instance, in a seminal study looking at interactions between players
in a massively multiplayer online game24, the authors studied the dif-
ferent degree distributions (Section 9.2) for each type of relationship.
They uncovered that positive relationships have a marked exponen-
tial cutoff, while negative relationships don’t. You’ll become more
accustomed to what a degree distribution is and all the lingo related
to it in Chapter 9. For now, the meaning of what I just said is: there is
a limit to the number of people you can be friends with, but there is
no limit to the number of people that can be mad at you.
7.3
Many-to-Many Relationships
Hypergraphs
In the classical definition, an edge connects two nodes – the gray
lines in Figure 7.7(a). Your friendship relation involves you and your
friend. If you have a second friend, that is a different relationship.
There are some cases in which connections bind together multiple
people at the same time. For instance, consider team building: when
you do your final project with some of your classmates, the same
relationship connects you with all of them. When we allow the
same edge to connect more than two nodes we call it a hyperedge –
the gray area in Figure 7.7(b). A collection of hyperedges makes a
hypergraph25,26.
(a)
 
 
(b)
Figure 7.7: (a) Classical Graph.
(b) Hypergraph.
To make them more manageable, we can put constraints to hy-
peredges. We could force them to always contain the same number
of nodes. In a soccer tournament, the hyperedge representing a
team can only have eleven members: not one more nor one less, be-

<!-- p.111 -->
extended graphs
111
27 Shenglong Hu and Liqun Qi. Alge-
braic connectivity of an even uniform
hypergraph. Journal of Combinatorial
Optimization, 24(4):564–579, 2012
28 Source: I tried once.
cause that’s the number of players in the team. In this case, we call
the resulting structure a “uniform hypergraph”, and have all sorts
of interesting properties27. In general, when simply talking about
hypergraphs we have no such constraint.
It is difficult to work with hypergraphs28. Specialized algorithms
to analyze them exist, but they become complicated very soon. In
the vast majority of cases, we will transform hyperedges into simpler
network forms and then apply the corresponding simpler algorithms.
There are two main strategies to simplify hypergraphs. The first is
to transform the hyperedge into the simple edges it stands for. If the
hyperedge connects three nodes, we can change it into a unipartite
network in which all three nodes are connected to each other. In the
project team example, the new edges simply represent the fact that
the two people are part of the same team. The advantage is a gain
in simplicity, the disadvantage is that we lose the ability to know the
full team composition by looking at its corresponding hyperedge: we
need to explore the newly created structures.
The second strategy is to turn the hypergraph into a bipartite
network. Each hyperedge is converted into a node of type 1, and the
hypergraph nodes are converted into nodes of type 2. If nodes are
connected by the same hyperedge, they all connect to the correspond-
ing node of type 1. In the project team example, the nodes of type
1 represent the teams, and the nodes of type 2 the students. This is
an advantageous representation: it is simpler than the hypergraph,
but it preserves some of its abilities, for instance being able to re-
construct teams by looking at the neighbors of the nodes of type 1.
However, the disadvantage with respect to the previous strategy is
that there are fewer algorithms working for bipartite networks than
with unipartite networks.
Figure 7.8 provides a simple example on how to perform these two
Figure 7.8: The two ways to con-
vert a hyperedge into simpler
forms. A hyperedge connecting
three nodes can become a tri-
angle (top right), or a bipartite
network (bottom right).

<!-- p.112 -->
112
the atlas for the aspiring network scientist
29 Vsevolod Salnikov, Daniele Cassese,
and Renaud Lambiotte. Simplicial
complexes and complex systems.
European Journal of Physics, 40(1):014001,
2018
30 Jakob Jonsson. Simplicial complexes of
graphs, volume 3. Springer, 2008
31 Ginestra Bianconi. Higher-order
networks. Cambridge University Press,
2021
conversion strategies on a simple hyperedge connecting three nodes.
When it comes to notation, the network is still represented by the
classical node and edge sets: G = (V, E). However, the E set now
is special: its elements are not forced to be tuples any more. They
can be triples, quartuplets, and so on. For instance, (u, v, z) is a legal
element that can be in E, with u, v, z ∈V.
Simplicial Complexes
Simplicial complexes29,30,31 are related to hypergraphs. A simplicial
complex is a graph containing simplices. Simplicial complexes are
like hyperedges in that they connect multiple nodes, but they have
a strong emphasis on geometry. Graphically, we normally represent
simplicial complexes as fills in between the sides that compose the
simplex – as I show in Figure 7.9.
1
2
3
4
5
6
7
8
Figure 7.9: An example of
simplicial complex. The blue
shades represent the two sim-
plices in the complex.
You can think of simplices as hyperedges on steroids. While
a hyperedge including, say, four nodes is “just” a group of four
nodes all interacting with each other, a simplex of four logically also
contains all lower-level simplices, which are taken into account in the
analysis. Notation-wise, a node is a 0-simplex, an edge is a 1-simplex,
then a 2-simplex connects three nodes, and you can see where this is
going. A simplex connecting n + 1 nodes is a n-simplex. Figure 7.10
shows you the first entries of the simplicial complex zoo.
(a)
(b)
(c)
(d)
Figure 7.10: The smallest sim-
plices a simplicial complex
can have. (a) 0-simplex, (b)
1-simplex, (c) 2-simplex, (d)
3-simplex.
What does it mean for a simplicial to contain all its lower level
versions? Consider the 3-simplex in Figure 7.10(d). That simplex
contains four 0-simplices – the nodes –, six 1-simplices – the edges
–, and four 2-simplices. These are called the faces of the simplex –
think of them as the faces of a solid in geometry, because that’s

<!-- p.113 -->
extended graphs
113
32 Soon-Hyung Yook, Hawoong Jeong,
A-L Barabási, and Yuhai Tu. Weighted
evolving networks. Physical review letters,
86(25):5835, 2001
33 Alain Barrat, Marc Barthélemy, and
Alessandro Vespignani. Weighted
evolving networks: coupling topology
and weight dynamics. Physical review
letters, 92(22):228701, 2004b
34 Petter Holme and Jari Saramäki.
Temporal networks. Physics reports, 519
(3):97–125, 2012
35 Vincenzo Nicosia, John Tang, Cecilia
Mascolo, Mirco Musolesi, Giovanni
Russo, and Vito Latora. Graph metrics
for temporal networks. In Temporal
networks, pages 15–40. Springer, 2013
36 Naoki Masuda and Renaud Lam-
biotte. A Guidance to Temporal Networks.
World Scientific, 2016
what they are. On the other hand, a hyperedge with four nodes
only contains those four nodes, it does not logically contain any
three-node hyperedge – unless that specific three-node hyperedge is
explicitly coded as part of the data, but it is a wholly separate entity.
In the paper writing example, four people writing a paper make a
four-node hyperedge, but only a different paper with three of those
authors will generate a hyperedge contained in it – while a 3-simplex
will naturally contain all 2-simplices with no extra paper.
A simplicial complex – a network with simplices – has a di-
mension: the largest dimension of the simplices it contains. The
simplicial complex in Figure 7.9 has dimension 3. A facet of a sim-
plicial complex is a simplex that is not a face of any other larger
simplex. The facets in the simplicial complex of Figure 7.9 are:
[{1, 2}, {1, 3}, {2, 3, 4}, {4, 5}, {4, 6, 7, 8}]. The sequence of facets of
a simplicial complex fully distinguishes it from any other simplicial
complex. Just like with uniform hypergraphs, we can also have pure
simplicial complexes, which are complexes that contain only facets
of the same dimension. Figure 7.9 is not pure because it has facets of
dimension three, two and one. Figure 7.10(d) is a 3-pure simplicial
complex, because it only contains a simplex of dimension three. If
you were to ignore all simplices and analyze the network without
them, you’d be working with the skeleton of the simplicial complex.
In practice, any network is a skeleton of one or more simplicial com-
plexes.
Simplicial complexes are one of the main ways to analyze high-
order interactions in networks, and so we’re going to look at them
extensively in Chapter 34.
7.4
Dynamic Graphs
Most networks are not crystallized in time. Relationships evolve: they
are created, destroyed, modified over time by all parties involved.
Every time we use a network without temporal information on its
edges, we are looking at a particular slice of it, that may or may not
exist any longer.
For many tasks, this is ok. For others, the temporal information is
a key element. Imagine that your network represents a road graph.
Nodes are intersections, and edges are stretches of the street con-
necting them. Roadworks might cut off a segment for a few days. If
your network model cannot take this into account, you would end up
telling drivers to use a road that is blocked, creating traffic jams and
a lot of discomfort. That is why you need dynamic – or temporal –
networks32,33,34,35,36.
Consider Figures 7.11(a) to (d) as an example. Here, we have a
