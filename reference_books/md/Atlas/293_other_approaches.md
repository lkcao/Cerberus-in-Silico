# X Communities > Overlapping Coverage > Other Approaches

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 556-557. Cite as [Atlas/293_other_approaches.md p.N].

<!-- p.556 -->
556
the atlas for the aspiring network scientist
Node 1’s ego network
Apply CD
Repeat for all nodes
{2,3}
{1,2}
{1,3}
{4,5}
{1,5}
{1,4}
Merge similar
Merge similar
{1,2,3}
{1,4,5}
2
4
3
5
1
2
3
4
5
2
1
3
1
Figure 38.13: The process of
community discovery via the
breaking down of the network
into ego networks.
36 Andrea Lancichinetti, Filippo Radic-
chi, José J Ramasco, and Santo Fortu-
nato. Finding statistically significant
communities in networks. PloS one, 6(4):
e18961, 2011
connected components: one connecting nodes 2 and 3, the other
connecting nodes 4 and 5.
Then, we apply a disjoint community discovery algorithm to the
ego network. The ego network is easier to analyze and often has
easily distinguishable communities. In the example, these are the
blue and red outlines, which find two trivial communities. We repeat
the process for all nodes in the network, extracting all ego networks:
in the figure I show the ego networks of nodes 2 and 3, with the
communities I find in those cases, the green and purple outlines,
respectively. Note that I omit the ego networks for nodes 4 and 5, but
you can hopefully see where this is going.
Once we’re done, we have a set of communities, and we can
merge them according to some criterion. In the case of the figure,
we merge communities if they share at least one node that is not
part of too many communities. So we merge {2, 3} to {1, 2} and
{1, 3} on the basis of them sharing nodes 2 and 3. Same reasoning
for merging {4, 5} to {1, 4} and {1, 5}. We don’t merge {1, 2, 3} and
{1, 4, 5}, because the only node they have in common is 1, which is in
common with all communities in the network.
The original paper uses label propagation as the community
discovery algorithm to apply to each network, but this needs not
to be the case. We can instead apply a naive overlap algorithm.
This move allows us to solve the problem of the assumption we
mentioned before: we’re allowing the links to have multiple origins,
thus we don’t necessarily force each link to be present for exclusively
one reason.
38.6
Other Approaches
An interesting and more general approach to overlapping commu-
nity discovery is the Order Statistics Local Optimization Method 36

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
