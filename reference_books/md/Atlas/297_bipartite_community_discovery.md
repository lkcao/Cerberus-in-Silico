# X Communities > Bipartite Community Discovery

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 561-561. Cite as [Atlas/297_bipartite_community_discovery.md p.N].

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
