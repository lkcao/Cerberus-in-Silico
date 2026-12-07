# X Communities > Bipartite Community Discovery > Via Projection

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 562-563. Cite as [Atlas/299_via_projection.md p.N].

<!-- p.562 -->
562
the atlas for the aspiring network scientist
4 Stephen J Beckett. Improved com-
munity detection in weighted bipartite
networks. Royal Society open science, 3(1):
140536, 2016
5 Martin G Everett and Stephen P
Borgatti. The dual-projection approach
for two-mode networks. Social Networks,
35(2):204–210, 2013
the configuration model connection probability was kukv
2|E| , here it is
instead kukv
|E| , with the added constraints that u and v needs to be
nodes of unlike type. The sum of modularity is made only across
pairs of nodes of unlike types, otherwise we would have negative
modularity contributions from nodes that cannot be connected,
which would make the modularity estimation incorrect.
To see why this is the case, suppose that we’re checking u and v
and they are of the same type. Since they are of the same type and
we’re in a bipartite network, they cannot connect to each other, so
Auv = 0. But they are both part of the network, thus ku̸ = 0 and
kv̸ = 0. Thus kukv
|E|
> 0, meaning that Auv −kukv
|E|
< 0. Negative
modularity contribution.
Once you have a proper bipartite modularity you can use any of
the modularity maximization algorithms to find modules in your
network, or even specialized ones4.
39.2
Via Projection
As we saw in previous sections, bipartite networks have nodes of
two different types, and edges are established exclusively between
nodes of different types. In Netflix, we have users watching movies.
It’s natural to want to find communities in these networks. You want
to know which movies are similar to each other so you can suggest
them to users that are similar to each other.
In this case there is an easy obvious strategy. You take the bipartite
network, you project it to unipartite using one of the techniques we
saw in Chapter 26 – simple or hyperbolic weighting, random walks,
etc – and then you apply a normal unipartite community discovery
to the result. Then you can project on the other set of nodes and find
the other communities.
There are a couple of issues with this strategy. The first is that
by projecting you’re losing information. You connect movies with
a weighted edge, which carries a quantitative information. But the
bipartite network had qualitative information: a structure of users
watching different things. That information is lost.
This is related to the second issue: once you project your network
on your two types of edges and find their communities, you have
movies grouped together because watched by the same users. But
you don’t know who those users are. Same with communities of
users: which are their common movies? You have to go back to
the bipartite network to know. A way to solve this issue is to use
the dual projection approach5. In dual projection, you project the

<!-- p.563 -->
bipartite community discovery
563
6 David Melamed. Community struc-
tures in bipartite networks: A dual-
projection approach. PloS one, 9(5):
e97823, 2014
bipartite networks into its two unipartite versions and then you
analyze them at the same time with specialized techniques. This dual
projection approach has been applied to community discovery6, with
encouraging results.
Figure 39.1: Examples showing
different bi-structures project-
ing to the same uni-structures.
Both a 1,4-clique (top) and six
1,2-cliques (bottom) project into
a 4-clique.
There is an additional, more subtle, issue with this strategy.
There are a number of different structures in bipartite networks
that projects into the same unipartite graphs. This means that a
proper bipartite community discovery algorithm and its hypothetical
unipartite version will return different results, even if someone runs
the mirror algorithm on the projection of the bipartite graph. Figure
39.1 shows two different bipartite networks that project to the same
result. As the figure shows, projecting always means losing informa-
tion. If we were to perform such projection we wouldn’t be able to
distinguish between the two cases Figure 39.1 shows, while a proper
bipartite community detection algorithm could.
39.3
Direct Bipartite Module Detection
Bi-Clique Percolation
The solution is to perform the community discovery directly on the
bipartite structure. Here, we use the concept of bi-clique we saw
earlier. Remember that a clique is a set of nodes in which all possible
edges are present. A bi-clique is the same thing, considering that
some edges in a bipartite network are not possible. For instance, a
5-clique in a unipartite network is a graph with five nodes and ten
edges. In a bipartite network, a 2,3-clique has two nodes of type 1,
three nodes of type 2, and all nodes of type 1 are connected to nodes
