# IX Mesoscale > Hierarchies > Agony

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 470-471. Cite as [Atlas/253_agony.md p.N].

<!-- p.470 -->
470
the atlas for the aspiring network scientist
15 Mangesh Gupte, Pravin Shankar, Jing
Li, Shanmugauelayut Muthukrishnan,
and Liviu Iftode. Finding hierarchy
in directed online social networks.
In Proceedings of the 20th international
conference on World wide web, pages
557–566. ACM, 2011
16 Nikolaj Tatti. Hierarchies in directed
networks. In 2015 IEEE international
conference on data mining, pages 991–996.
IEEE, 2015
weakly connected components. Arborescence is a very punitive
measure, much more than cycle-based flow hierarchy, but less so than
GRC.
33.5
Agony
In the agony measure we start from the assumption that we can
partially order nodes into levels. The CEO lives at the top of the hi-
erarchy (level 1), its immediate executive are at level 2, the managers
beneath them are at level 3, and so on. Let’s say that lv tells us the
level of node v. In this scenario, a perfect hierarchy only has edges
going from a node in a lower (more important) level to a node in a
higher level. If lu < lv then a u →v edge is ordinary and expected.
On the other hand, a u ←v edge will cause “agony”: something isn’t
as it is supposed to be.
How much agony does it cause? Well, this is proportional to the
level difference between the nodes. You won’t be shocked if the
CEO accepts orders from another top executive, but you’ll go to the
madhouse if she does what the most recently hired intern says. In the
original paper15, the authors define the agony of the u ←v edge as:
lv −lu + 1. The +1 is necessary because, if we were to exclude it, we
could put all nodes in the same level and obtain zero agony, which
would defeat the purpose of the measure.
Ultimately, this reduces to calculating the result of:
A(G, l) = ∑
(u,v)∈E
max(lv −lu + 1, 0).
Every time lu < lv, we contribute zero to the sum. Note that agony
requires you to specify the lu value for all nodes in the network. This
is not usually something you know beforehand. So the problem is to
find the lu values that will minimize the agony measure. There are
efficient algorithms to estimate the agony of a directed graph16.
Consider Figure 33.8. In both cases, we have only one edge going
against the flow. Agony, however, ranks these two structures differ-
ently. In Figure 33.8(a), the difference in rank is only of one, thus the
total agony is 2. In Figure 33.8(b), the difference in rank is 3, resulting
in a higher agony. Also a cycle-based flow hierarchy measure takes
different values, as Figure 33.8(b) involves more edges in a cycle (four
edges, versus just two in Figure 33.8(a)).
Ultimately, the resting assumption of agony is the same of the
cycle-based flow hierarchy. Agony considers any directed acyclic
graph as a perfect hierarchy. Thus it will give perfect scores to the
imperfect hierarchies from Figure 33.5.

<!-- p.471 -->
hierarchies
471
(a)
(b)
Figure 33.8: Two hierarchies
with different values of agony.
The vertical positioning of each
node determines its level, from
top (lu = 1) to bottom (lu = 4).
33.6
Drawing Hierarchies
To wrap up this chapter, note that all these methods have a various
degree of graphical flavor to them. Meaning that you can use them to
create a picture of your hierarchy, which might help you to navigate
the structure. The most rudimentary method is the cycle-based flow
hierarchy, because it just reduces the graph to a DAG, which doesn’t
help you much.
(a)
(b)
(c)
Figure 33.9: (a) A directed
graph. (b) The graph from (a),
layout according to local reach
centrality – with the most cen-
tral nodes on top and the least
central on the bottom. (c) The
graph from (a) layered accord-
ing to its arborescence scheme
or its agony levels – the two are
equivalent.
Global reach centrality is better, as you can place nodes on a ver-
tical level according to their local reach centrality value. In Figure
33.9(b) I apply a reach centrality informed layout to the directed
graph from Figure 33.9(a). The reach centrality layout is quite rudi-
mentary, as the resulting picture looks more akin to an order hierar-
chy than a flow hierarchy. In the figure, I had to do a bit of manual
work to make it look more like a flow hierarchy, which you might not
be able to do for larger graphs. Since the method allows you to find
flow hierarchies, this mismatch could be confusing. However, at least
it allows you to find out the root of the hierarchy, the node(s) with
the highest reach centrality, which the previous method could not do.
