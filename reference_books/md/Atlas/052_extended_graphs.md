# II Graph Representations > Extended Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 103-103. Cite as [Atlas/052_extended_graphs.md p.N].

<!-- p.103 -->
7
Extended Graphs
The world of simple graphs is... well... simple. The only thing com-
plicating it a bit so far was adding some information on the edges:
whether they are asymmetric – meaning (u, v)̸ = (v, u) – and whether
they are strong or weak. Unfortunately, that’s not enough to deal
with everything reality can throw your way. In this chapter, I present
even more graph models, which go beyond the simple addition of
edge information.
7.1
Bipartite Graphs
So far we have talked about networks in which relations run between
peers: nodes are all the same to us. But nodes might belong to two
distinct classes. And connections can only be established between
members of different classes. Figure 7.1 provides an example. In
a social network without node attributes nor types, anybody can
be friend with anybody else and there isn’t much to distinguish
two nodes. But if we want to connect cops with the thieves they
catch, then we are establishing additional connecting rules. Thieves
don’t catch each other. And, hopefully, cops aren’t thieves. Another
example could be connecting workers to the buildings hosting their
offices.
Stripping down the model to a minimum, bipartite networks are
(a)
(b)
Figure 7.1: (a) A simple graph
representing a social network
with no additional constraints.
(b) A cop-thief bipartite net-
work: nodes can be either a cop
or a thief, and cops can only
catch (connect to) thieves.
