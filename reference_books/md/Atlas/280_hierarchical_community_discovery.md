# X Communities > Hierarchical Community Discovery

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 531-532. Cite as [Atlas/280_hierarchical_community_discovery.md p.N].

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

<!-- p.532 -->
532
the atlas for the aspiring network scientist
1 Spiros Papadimitriou, Jimeng Sun,
Christos Faloutsos, and S Yu Philip.
Hierarchical, parameter-free community
discovery. In Joint European Conference
on Machine Learning and Knowledge
Discovery in Databases, pages 170–187.
Springer, 2008
2 Jianbin Huang, Heli Sun, Jiawei
Han, Hongbo Deng, Yizhou Sun, and
Yaguang Liu. Shrink: a structural
clustering algorithm for detecting
hierarchical communities in networks. In
Proceedings of the 19th ACM international
conference on Information and knowledge
management, pages 219–228. ACM, 2010
3 Martin Rosvall and Carl T Bergstrom.
Multilevel compression of random
walks on networks reveals hierarchical
organization in large integrated systems.
PloS one, 6(4):e18209, 2011
4 Michele Coscia, Giulio Rossetti, Fosca
Giannotti, and Dino Pedreschi. Un-
covering hierarchical and overlapping
communities with a local-first ap-
proach. ACM Transactions on Knowledge
Discovery from Data (TKDD), 9(1):6, 2014
communities of communities of communities. And so on. This is
the “hierarchical” community discovery problem: how to create a
hierarchy of communities that best describes the structure of your
network.
I’m going to present some general approaches to hierarchical
community discovery. As usual, be aware that there are more than
I can cover here1,2. However, once you know them, it’s easy for you
to see that you can redefine many standard community discovery
algorithms to find hierarchical communities. For instance, the In-
fomap algorithm I described in the previous chapter has a natural
hierarchical version3.
37.1
Recursive Approaches
You can transform any community discovery algorithm into a hier-
archical community discovery algorithm by applying it recursively
to coarsened views of your network. The easiest way to do so is by
following this simple meta algorithm:
1. Apply your algorithm to G and find the optimal communities;
2. Condense your graph by collapsing all nodes belonging to com-
munity C into a meta-node C.;
3. Connect all Cs with each other, according to how many edges
there were between the nodes they include;
4. You now have a new graph G′, so you can go back to step 1.
(a)
(b)
(c)
(d)
Figure 37.2: (a) The optimal
node partition. (b) Collapsing
each community into a meta-
node. (c) Connecting meta-
nodes made by nodes which
were originally connected to
each other. (d) Finding the
second level partition.
Figure 37.2 shows a graphical example of this meta algorithm. You
can modify step 3 in case your algorithm was an overlapping algo-
rithm, which allows communities to share nodes. In that case, you
can count the number of shared nodes between the communities4,
rather than the number of edges connecting them.
However, such approach is just a hack on top of non-hierarchical
community discovery. In reality, we want to have a hierarchy-aware
