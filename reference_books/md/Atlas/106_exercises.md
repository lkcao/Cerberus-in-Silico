# IV Centrality > Shortest Paths > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 206-207. Cite as [Atlas/106_exercises.md p.N].

<!-- p.206 -->
206
the atlas for the aspiring network scientist
13.7
Exercises
1. Label the nodes of the graph in Figure 13.12(a) in the order of
exploration of a BFS. Start from the node in the bottom right
corner.
2. Label the nodes of the graph in Figure 13.12(a) in the order of
exploration of a DFS. Start from the node in the bottom right
corner.
3. Calculate all shortest paths for the graph in Figure 13.12(a).
4. What’s the diameter of the graph in Figure 13.12(a)? What’s its
average path length?

<!-- p.207 -->
1 Alex Bavelas. A mathematical model
for group structures. Human organization,
7(3):16, 1948
14
Node Ranking
The most direct way to find the most important nodes in the network
is to look at the degree. The more friends a person has, the more
important she is. This way of measuring importance works well in
many cases, but can miss important information. What if there is a
person with only few friends, but placed in different communities –
just like in Figure 14.1? The removal of such person will create iso-
lated groups, which are now unable to talk to each other. Shouldn’t
this person be considered a key element in the social network, even
with her puny degree?
Figure 14.1: An example of a
social network in which the
degree does not necessarily con-
vey all the information about
node importance.
Many networks scientists agree that she should, and developed
different centrality measures accordingly. Here we focus on a few
examples.
14.1
Closeness
If we want to know the closeness centrality1 of a node v, first we
calculate all shortest paths starting from that node to every possible
destination in the network: P. Each of these paths Pvu has a length,
which is the number of edges you need to cross to get to your desti-
nation. Let’s call it |Pvu| – the length to go from v to u. We sum these
distances in a total distance measure: ∑u |Pvu|. We take the average
of this value by dividing it by the number of all possible destinations
u, which is the number of nodes in the network minus one (the ori-
gin): ∑u |Pvu|/(|V| −1). Then, since the measure is called closeness,
