# X Communities > Overlapping Coverage > The Overlap Paradox

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 557-559. Cite as [Atlas/294_the_overlap_paradox.md p.N].

<!-- p.557 -->
overlapping coverage
557
(OSLOM). In reality, OSLOM is a bit of a Swiss army knife, in the
sense that it isn’t limited by finding overlapping communities: it can
deal with edge weights and directions, hierarchical and evolving
communities. Its basic philosophy is extremely similar to modularity:
it builds an expected number of edges in a community by means of a
configuration model.
Differently from modularity, OSLOM attempts to establish the
statistical significance of the partition. That is, it asks how likely it is
to observe the given community subgraphs in a configuration model.
The less likely a vertex is to be included in a community in a null
model, the more likely it is that we should add it to the community.
Thus, these p values can be used as a mean of ranking the next move,
a move being adding a node to a community.
One can see how OSLOM is also a hierarchical community discov-
ery method of the merge type: it assumes all nodes being on their
own community at the beginning, and then it progressively merges
them. Differently from classical hierarchical CD, a node is still a
merge candidate even after it has been added to a community, al-
lowing overlap. Moreover, OSLOM can be used as a post-processing
strategy, to refine the communities you already found using another
method. In fact, one could use OSLOM to transform a hard disjoint
partition into an overlapping coverage.
38.7
The Overlap Paradox
Let’s go back to the beginning of this chapter. Let’s reiterate the
definition of a community in a network:
Communities are groups of nodes densely connected to each other and
sparsely connected to nodes outside the community.
As we’ve been seeing, overlapping communities make a para-
dox arise in our definition of community. If we have no overlap
the “denser inside” and “sparser outside” assumption works well.
However, if we add overlap, we cannot have it both ways.
If there are nodes in between communities either of two things
will happen. The nodes in the overlap could connect with all nodes
in both communities but not to each other, to maintain the “external
sparsity” condition. But doing so contradicts the “internal density”
part, because the overlap nodes do no connect to each other even
though they belong to the same community. Figure 38.14 provides an
example for this scenario.
In Figure 38.14(a) we have a graph made by four 5-cliques and
four sets of four nodes overlapping between two neighboring cliques.
The overlap nodes don’t connect to each other. Figure 38.14(b) shows

<!-- p.558 -->
558
the atlas for the aspiring network scientist
(a)
(b)
Figure 38.14: A graph (a) and
its stochastic blockmodel (b).
37 Jaewon Yang and Jure Leskovec.
Community-affiliation graph model
for overlapping network community
detection. In 2012 IEEE 12th international
conference on data mining, pages 1170–
1175. IEEE, 2012
how a stochastic blockmodel would interpret such a structure. You
can clearly see that there are “holes” in the communities where the
overlap nodes should be. If the overlap nodes don’t connect to each
other, they have low connection probability, which contradicts the
fact that they are part of the same community.
(a)
(b)
Figure 38.15: (a) The same
graph as the one in Figure
38.14, but the added edges
are highlighted in blue. (b)
The corresponding stochastic
blockmodel.
If, on the other hand, we maintain the “internal density” condi-
tion, since these nodes share not one but two communities, then
they are more likely to connect to each other than nodes sharing
only one community. In doing so, we end up with the opposite prob-
lem: breaking external sparsity. The overlap, which by definition is
between the two communities, is denser than the community itself37!
In Figure 38.15(a) we have such a scenario, with a graph similar
to the one from Figure 38.14(a). But here all the overlap nodes are
connected to each other, and they are connected more strongly than
non-overlap nodes, given that they share more communities with
each other. The corresponding stochastic blockmodel (Figure 38.15(b))
now shows that the communities themselves look weaker than the
overlap.
This is another reason why our golden rule, the standard defi-
nition of communities in complex networks, isn’t as shiny as we
originally thought.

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
