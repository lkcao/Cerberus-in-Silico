# X Communities > Hierarchical Community Discovery > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 541-543. Cite as [Atlas/286_exercises.md p.N].

<!-- p.541 -->
hierarchical community discovery
541
Iterations
Modularity
Density
(a)
Iterations
Modularity
Density
(b)
Iterations
Modularity
Density
(c)
Iterations
Modularity
Density
(d)
Figure 37.11: The contrast be-
tween modularity and density
at different cuts in the hierarchi-
cal community organization: (a)
every node in the same commu-
nity; (b) sub-optimal high-level
partition; (c) optimal low-level
partition; (d) maximal density
but low modularity partition.
3. In the top-down or splitting approach, you start with the network
encapsulated in a single community and you recursively split it
following some guiding principle, e.g. removing the edges with
the highest betweenness.
4. The third alternative is to model your network as a hierarchical
system, and then find the hierarchical organization that is the most
likely explanation of your observed data.
5. Not all communities at all levels of the hierarchy maximize the
internal density and/or the external sparsity of your communities.
Thus, even if totally valid, hierarchical communities defy our
classical definition of communities based on edge density.
37.6
Exercises
1. Use the edge betweenness algorithm to find hierarchical commu-
nities in the network at http://www.networkatlas.eu/exercises/
37/1/data.txt. Since the algorithm has high time complexity,
perform only the first 10 splits. What is the split with the highest
modularity?

<!-- p.542 -->
542
the atlas for the aspiring network scientist
2. Change the splitting criterion of the algorithm, using the inverse
edge weight rather than edge betweenness. Since this is much
faster, you can perform the first 20 splits. Do you get higher or
lower modularity relative to the result from exercise 1?
3. Use the maximum edge weight pointing to a community as a
guiding principle to merge nodes into communities using the
bottom-up approach. (An easy way is to just condense the graph
by merging the two nodes with the maximum edge weight, for
every edge in the network)
4. Using the algorithm you made for exercise 3, answer these ques-
tions: What is the latest step for which you have the average
internal community edge density equal to 1? What is the modu-
larity at that step? What is the highest modularity you can obtain?
What is the average internal community edge density at that step?

<!-- p.543 -->
38
Overlapping Coverage
Let’s go back for a moment to the classical definition of communities
in networks:
Communities are groups of nodes densely connected to each other and
sparsely connected to nodes outside the community.
?
Figure 38.1: A social network
with an individual having an
equal number of relationships
distributed among two commu-
nities.
This seems to imply that communities are a clear cut case. Nodes
have a majority of connections to other nodes in their community.
However real world networks do not have to conform to this expecta-
tion, and in fact often they don’t. There are numerous cases in which
nodes belong to multiple communities: to which community does the
center person in Figure 38.1 belong? The red or the blue one?
The classical community definition forces us to make a choice.
Regardless of the choice we make – red or blue – it wouldn’t be a
satisfying solution. The more reasonable answer is “she belongs to
both”. For instance, a person can very well be part of one community
because it is composed by the people they went to school with. And
she can be part of a work community too, of people she works with.
Some of these people could be the same, but usually they are not.
