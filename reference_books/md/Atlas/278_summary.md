# X Communities > Community Evaluation > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 528-529. Cite as [Atlas/278_summary.md p.N].

<!-- p.528 -->
528
the atlas for the aspiring network scientist
Column 1
Column 2
Column 3
Figure 36.13: A network with a
community structure made by
conflicting attributes. One node
attribute is the color, while the
other is its horizontal position-
ing. Nodes connect most likely
with nodes of the same color
and in the same “column”.
51 Leto Peel, Daniel B Larremore, and
Aaron Clauset. The ground truth about
metadata and community detection in
networks. Science advances, 3(5):e1602548,
2017
There’s another problem with ground truth and community
discovery, a more theoretical one. As many other facets of life, in
community discovery there is no free lunch51. This means that com-
munity discovery is a large problem with many different network
types and valid community definitions. There is no single algorithm
who is going to work reliably better than average in all these scenar-
ios.
We are going to see yet more ways in which the classical definition
of communities break. But this is a good moment to have a brief
pause and collect our thoughts. The real definition of community
depends on what the network represents: if you’re looking at a so-
cial network some definitions of communities make sense, but if
you’re looking at an infrastructure network they do not. Commu-
nities depend on what you’re looking for: whether you’re trying to
approximate a real world property or compress your network. And
they also depend on what’s your criterion of success: nobody says
you cannot use modularity, or NMI, or anything else, as long as it is a
motivated choice.
I want you to learn a lesson, my dear reader. You didn’t have to go
and look for a definition of community: the real definition was inside
you all along.
36.5
Summary
1. The most common function used to evaluate community parti-
tions is modularity. Modularity compares the number of edges
inside the communities you detected with the expected number
of edges in a configuration model which has, by definition, no
communities.

<!-- p.529 -->
community evaluation
529
2. You can also use modularity for something more than evaluating
the communities you found: it can be an optimization target. Your
algorithm will operate on your communities until it cannot find
any additional move that would increase modularity.
3. Standard modularity is defined for undirected and unweighted
graphs. There are extensions of the measure to deal with directed
and/or weighted graphs, however such extensions are not unique:
there are multiple competing versions.
4. Modularity has been extensively studied and we know it has sev-
eral issues. The main one is resolution limit, where communities
have to be of similar size. There is also degeneracy: many parti-
tions are close to optimal, even if they are very different from each
other.
5. Many other quality functions have been defined. Conductance
aims at minimizing edges flowing out of a community. Internal
density aims at maximizing the edges inside the community.
6. One could use communities as the basis of link prediction, since
nodes in the same community are expected to connect to each
other. Thus a better partition is one that would be more accurate in
predicting new links.
7. Normalized mutual information is another way to evaluate your
partition when you have metadata about your nodes – if you
assume that communities should be used to recover latent node
attributes. Be aware, though, that not always nodes with similar
attributes connect to each other.
36.6
Exercises
1. Detect communities of the network at http://www.networkatlas.
eu/exercises/36/1/data.txt using the asynchronous and the
semi-synchronous label propagation algorithms. Which one does
return the highest modularity?
2. Find the communities of the network at http://www.networkatlas.
eu/exercises/36/2/data.txt using label propagation and calcu-
late the modularity. Then manually create a new partition by
moving nodes 25, 26, 27, 31 into their own partition. Recalculate
modularity for this new partition. Did this move increase modular-
ity?
3. Repeat exercise 1, but now evaluate the difference in performance
of the two community discovery algorithms by means of conduc-
tance, cut size, and normalized cut size.
