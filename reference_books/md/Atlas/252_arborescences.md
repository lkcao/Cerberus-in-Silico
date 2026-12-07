# IX Mesoscale > Hierarchies > Arborescences

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 468-470. Cite as [Atlas/252_arborescences.md p.N].

<!-- p.468 -->
468
the atlas for the aspiring network scientist
12 Michele Coscia. Using arborescences
to estimate hierarchicalness in directed
complex networks. PloS one, 13(1):
e0190825, 2018
degeneracy of cycle-based hierarchy measures. In both toy examples
from Figure 33.5, GRC is well behaved, returning values of 0.555 and
0.22, respectively.
Figure 33.6: A network we
could consider a perfect hierar-
chy, for which GRC fails to give
a perfect score.
However, GRC has a blind spot of its own. Since we’re averaging
the differences between the most central node against all others, we
know we will never get a perfect GRC score if there is more than one
node with non-zero local reach centrality. Consider Figure 33.6. I
don’t know about you, but to me it looks like a pretty darn perfect
hierarchy. Yet, we know that the two nodes connected by the root
don’t have a zero local reach centrality. In fact, the GRC for that
network is 0.89.
So, if cycle-based flow hierarchy is too lenient – every directed
acyclic graph is a perfect hierarchy –, GRC is too strict: even flawless
hierarchies might fail to get a 100% score. If for cycle-based flow
hierarchy the perfect hierarchy is a DAG, for GRC the only perfect
hierarchy is a star: a central node connected to everything else, and
no other connections in the network.
33.4
Arborescences
We introduced the concept of arborescence in Section 10.2, as a
stricter definition of a directed acyclic graph. To sum up: an arbores-
cence is a directed tree in which all nodes have in-degree of one,
except the root, which has in-degree of zero. For instance, Figure 33.6
is an arborescence. Given their properties, arborescences seem partic-
ularly well suited to inform us about hierarchies. Every arborescence
is a perfect hierarchy: all nodes have a single boss, there are no cycles,
and there is one node with no bosses – the CEO.
That is why I used them to create my own hierarchicalness score12.

<!-- p.469 -->
hierarchies
469
13 Can Lu, Jeffrey Xu Yu, Rong-Hua Li,
and Hao Wei. Exploring hierarchies in
online social networks. IEEE Transactions
on Knowledge and Data Engineering, 28(8):
2086–2100, 2016
14 Jiankai Sun, Deepak Ajwani, Patrick K
Nicholson, Alessandra Sala, and Srini-
vasan Parthasarathy. Breaking cycles
in noisy hierarchies. In Proceedings of
the 2017 ACM on Web Science Conference,
pages 151–160. ACM, 2017
I take an approach similar to the one developed from the cycle-based
flow hierarchy. In fact, the first step is almost identical: take your
directed graph and condense all its strongly connected components
into a single node. The only difference is that here we ignore edge
weights. This gives us a directed acyclic graph version of the original
network. Note that there are alternative methods to reduce a generic
directed network to a DAG13,14, which can preserve more edges.
To transform it in an arborescence, we need to remove all edges
going “against” the flow. We cannot allow any node to have an in-
degree larger than one. So all edges contributing to a larger-than-one
in-degree have to be removed. We cannot remove them at random:
we need to remove the ones pointing towards the root and keep the
ones pointing away from it. I use closeness centrality to determine
which edges to keep: the ones coming from the node with the lowest
closeness centrality. This is a bit counter-intuitive: the closer a node
is to the root, the lower its closeness centrality is. This is due to the
fact that these nodes have more possible paths originating from them,
and they tend to be longer because they can reach a larger portion of
the network.
Once all edges breaking the arborescence requirements are elim-
inated, we can count how many connections survived. This is also
equivalent to the final step of the cycle-based flow hierarchy. The
more edges we needed to remove to obtain an arborescence, the less
the original network was resembling a perfect hierarchy. In the exam-
ple from Figure 33.4, we would preserve nine edges out of 20, giving
us an arborescence score of 9/20 = 0.45. Differently from the cycle-
based measure, the arborescence score is not fooled by the examples
in Figure 33.5, returning a score of 0.5 and 0.33, respectively.
(a)
(b)
Figure 33.7: The additional
step to go from cycle-based
hierarchy to arborescence. (a) I
highlight in blue the two edges
going “against the flow”. (b)
The final result, reduced from
Figure 33.4(a): an arborescence
forest.
Note from Figure 33.7 that, technically speaking, this technique
reduces an arbitrary directed network into an arborescence forest,
not an arborescence. This is another difference with the cycle-based
method, as condensing a graph will never break it into multiple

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
