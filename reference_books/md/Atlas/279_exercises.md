# X Communities > Community Evaluation > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 529-531. Cite as [Atlas/279_exercises.md p.N].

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

<!-- p.530 -->
530
the atlas for the aspiring network scientist
4. Assume that http://www.networkatlas.eu/exercises/36/4/
nodes.txt contains the “true” community partition of the nodes
from the network at http://www.networkatlas.eu/exercises/
36/1/data.txt. Determine which algorithm between the asyn-
chronous and the semi-synchronous label propagation achieves
higher Normalized Mutual Information with such gold standard.

<!-- p.531 -->
37
Hierarchical Community Discovery
When talking about the issues of modularity as a quality measure
for network partitions, we touched on an important subject which
deserves to be explored more deeply. When doing community dis-
covery, you might have a situation where the network can be divided
in different ways and they’re all valid partitions. For instance, in Fig-
ure 37.1, the obvious assortative partition (blue outlines) will divide
scientists into their fields, and laymen into their own communities.
However, it is also reasonable to enlarge the definition of a field and
say that there is a scientific community, which incorporates all of its
subfields (purple outline), and a non-scientific community, which
incorporates all non-scientific subcommunities (green outline).
 
 
Figure 37.1: Two possible valid
partitions of this network. Gray
lines are the edges. The blue
outlines identify strong, nar-
row communities. The purple
line outlines the scientific com-
munity, opposed to the green
outline: the laymen community.
To generalize the issue, once you find tightly knit communities,
you might realize that some communities are more related to each
other than others. And so there is a second level on the partition you
can impose on the network. This means that, after finding commu-
nities of nodes, you want to find communities of communities. And
