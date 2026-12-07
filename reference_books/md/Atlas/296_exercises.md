# X Communities > Overlapping Coverage > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 559-561. Cite as [Atlas/296_exercises.md p.N].

<!-- p.559 -->
overlapping coverage
559
38.8
Summary
1. In real world networks, communities can overlap, meaning that
nodes can be part of multiple communities at the same time. For
instance, you’re part of both the community of your high school
friends, and of your university colleagues.
2. Many quality measures like modularity or mutual information
cannot deal with overlapping communities. Thus we have several
extensions that allow them to take into account node-sharing
communities.
3. Disjoint community discovery algorithms can be adapted to
find overlapping communities, for instance by means of fuzzy
clustering: each node is given a “belonging coefficient” for each
community, and can have multiple coefficients larger than zero.
4. Explicit structural approaches define the structure of an over-
lapping community and attempt to find it in the network. For
instance, by percolating cliques, or splitting nodes so that each of
their copies can belong to different communities.
5. Alternatively, one can divide edges into communities rather than
nodes. In such approaches, the nodes belong to all communities to
which their connections belong.
6. Overlapping communities put our classical community definition
in crisis: if it is true that the more communities two nodes share
the more likely they are connected, then the overlap of multiple
communities is denser than the communities themselves, i.e. there
are more links going outside communities than inside.
38.9
Exercises
1. Use the k-clique algorithm to find overlapping communities in the
network at http://www.networkatlas.eu/exercises/38/1/data.
txt. Test how many nodes are part of no community for k equal to
3, 4, and 5.
2. Compare the k-clique results with the coverage in http://www.
networkatlas.eu/exercises/38/2/comms.txt, by using any varia-
tion of overlapping NMI from https://github.com/aaronmcdaid/
Overlapping-NMI. For which value of k do you get the best perfor-
mance?
3. Implement the ego network algorithm: for each node, extract its
ego minus ego network and apply the label propagation algorithm,

<!-- p.560 -->
560
the atlas for the aspiring network scientist
then merge communities with a node Jaccard coefficient higher
than 0.1 (ignoring singletons: communities of a single node). Does
this method return a better NMI than k-clique percolation for
k = 3?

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
