# X Communities > Bipartite Community Discovery > Evaluating Bipartite Communities

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 561-562. Cite as [Atlas/298_evaluating_bipartite_communities.md p.N].

<!-- p.561 -->
1 Taher Alzahrani and Kathy J Horadam.
Community detection in bipartite
networks: Algorithms and case studies.
In Complex systems and networks, pages
25–50. Springer, 2016
2 Michael J Barber. Modularity and
community detection in bipartite
networks. Physical Review E, 76(6):066102,
2007
3 Roger Guimerà, Marta Sales-Pardo,
and Luís A Nunes Amaral. Module
identification in bipartite and directed
networks. Physical Review E, 76(3):036102,
2007
39
Bipartite Community Discovery
So far we have extended the community discovery problem by
adding or discussing features of the output: do we want communities
to share nodes or not? Do we want to have some sort of hierarchi-
cal optimization? In this and in the next chapter we instead discuss
advancements on the other direction: what if our input is special?
Here we deal with the case of bipartite networks, leaving multilayer
networks for the next chapter.
We start by briefly amending modularity to the bipartite case.
The bulk of the chapter is dedicated to alternative and more special-
ized ways to find bipartite communities. As usual, you can find a
specialized survey of bipartite community detection methods1.
39.1
Evaluating Bipartite Communities
Since it has been a looming presence across this entire book part, let’s
start again with modularity, the elephant in the room of community
discovery. Network scientists in the community detection business
love modularity. If there is a scenario in which modularity doesn’t
work, they panic and start amending it to hell, until it works again.
We’ve seen this with directed and overlapping community discovery,
and we’re seeing it again.
There are a couple of alternatives when it comes to define a modu-
larity that works for bipartite networks. If you remember the original
version of the modularity, it hinges on the fact that we want the parti-
tion to divide the network in communities that are denser than what
we would expect given a null model – the configuration model. Thus,
extending modularity means to find the right formulation of a null
model for bipartite networks2,3.
This is not that difficult, the only thing to keep in mind is that
the expected number of edges in a bipartite network is different
than in a regular network. So, while in the traditional modularity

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
