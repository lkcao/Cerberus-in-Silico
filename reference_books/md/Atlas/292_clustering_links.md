# X Communities > Overlapping Coverage > Clustering Links

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 553-556. Cite as [Atlas/292_clustering_links.md p.N].

<!-- p.553 -->
overlapping coverage
553
2
8
3
7
4
5
6
1
1 1
1 0
1 2
9
1 3
(a)
2
3
4
5
1
1 3
1 2
1 1
1 0
9
8
7
6
(b)
Figure 38.9: (a) A graph with
overlapping communities indi-
cated by the colored outlines.
(b) Its corresponding com-
munity affiliation graph. The
community latent nodes are
triangular and their color cor-
responds to the color used in
(a).
32 TS Evans and Renaud Lambiotte. Line
graphs, link partitions, and overlapping
communities. Physical Review E, 80(1):
016105, 2009
38.5
Clustering Links
An alternative approach is to look at edges. Why looking at edges?
Because people can be in multiple communities, as we saw: work
mates, school mates, etc. However, a link usually is created for one
single reason: you met that person in one situation and that’s the
defining characteristic of your relationship. You originally met u as
a work colleague, and v as a school mate. So one can cluster links
with a non-overlapping method and say that a person is part of all
the communities to which their edges belong.
There can be many similarity measures and link communities
can be found by adapting and optimizing such functions to the link
community case.
Line Graphs
To cluster the edges rather than the nodes we can transform the
network into its corresponding line graph32. In a line graph, as we
saw in Section 6.1, the edges become nodes and they are connected
if they’re incident on the same node. A way to do so is to generate a
weighted line graph.
2
4
3
5
1
(a)
5
4
1
2-3
1-3
1-2
1-4
4-5
3
2
1-5
(b)
Figure 38.10: (a) A simple
graph. (b) A bipartite version of
(a) connecting each node to its
edges.
To create a line graph you first transform the network into bi-
partite connecting the nodes to the edges they are connected to, as
Figure 38.10 shows. Then you project this network over the edges.
The most important thing to define is how to weight the edges in

<!-- p.554 -->
554
the atlas for the aspiring network scientist
33 Xiaoheng Deng, Genghao Li, and
Mianxiong Dong. Finding overlapping
communities with random walks on
line graph and attraction intensity.
In International Conference on Wireless
Algorithms, Systems, and Applications,
pages 94–103. Springer, 2015
34 Yong-Yeol Ahn, James P Bagrow, and
Sune Lehmann. Link communities reveal
multiscale complexity in networks.
nature, 466(7307):761, 2010
the line graph. Different weight profiles will steer the community
discovery on the line graph in different directions.
You could use any of the weighting schemes I discussed in Chap-
ter 26, but the researchers proposing this method also have their
suggestions. The reason you might need a special projection is be-
cause you want nodes that are part of an overlap to give their edges
lower weights, because their connections are spread out in different
communities.
1-3
1-2
4-5
2-3
1-4
1-5
(a)
2
4
3
5
1
(b)
Figure 38.11: (a) The blue cir-
cles are disjoint communities
in the line graph. (b) The red
circles are the corresponding
overlapping communities in the
original graph.
At that point, a disjoint community discovery will downplay
the weak edges and find communities with strong edge weights,
as Figure 38.11(a) shows. Once we bring back the communities to
the other side of the projection, as I do in Figure 38.11(b), we have
overlapping ones.
Other approaches in this class exist, including random walks on
line graphs33.
Hierarchical Link Clustering
In Hierarchical Link Clustering34 (HLC), the first step is to calculate
a measure of similarity between two edges. We only calculate it for
edges sharing one node: edges (u, k) and (v, k) share node k. If two
edges share no node, their similarity is zero. If the edges share a
node, their similarity is the Jaccard coefficient of the neighborhoods
of the two non-shared nodes:
S(u,k),(v,k) = |Nu ∩Nv|
|Nu ∪Nv|.
The edges with the highest S value are merged in the same com-
munity. For instance, in Figure 38.12, edges (1, 2) and (1, 3) have a
high S value: the neighborhoods of nodes 2 and 3 are identical, thus
S(1,2),(1,3) = 1. On the other hand, edges (4, 7) and (7, 8) only have
one node in the numerator, thus: S(4,7),(7,8) = 1/6.
Then, the merging happens recursively for lower and lower S
values, building a full dendrogram, as we saw in Chapter 37 for
hierarchical community discovery. We then need a criterion to cut
the dendrogram. We cannot use modularity, because these are link
communities, not node communities.

<!-- p.555 -->
overlapping coverage
555
3
5
8
1
7
4
9
2
6
Figure 38.12: A graph and its
best link communities. The
color of the edge represents its
community. Nodes are part of
all communities of their links.
For instance, node 4 belongs to
three communities: red, blue,
and purple.
35 Michele Coscia, Giulio Rossetti, Fosca
Giannotti, and Dino Pedreschi. Demon:
a local-first discovery method for
overlapping communities. In Proceedings
of the 18th ACM SIGKDD international
conference on Knowledge discovery and
data mining, pages 615–623. ACM, 2012
The original authors develop a new quality measure called “parti-
tion density”. For each link community c, we have |Ec| as the number
of edges it contains, and |Vc| as the number of nodes connected to
those edges. Its density Dc is
Dc =
|Ec| −(|Vc| −1)
|Vc|(|Vc| −1)/2 −(|Vc| −1),
which is the number of links in c, normalized by the maximum
number of links possible between those nodes (|Vc|(|Vc| −1)/2), and
its minimum |Vc| −1, since we assume that the subgraph induced by
c is connected. Note that, if |Vc| = 2, we simply take Dc = 0. All Dc
scores for all cs in your link partition are aggregated to find the final
partition density, which is the average of Dc weighted by how many
links are in c: D = 1
|E| ∑
c |Ec|Dc.
Ego Networks
Assuming that links exists for one primary reason works usually
well, but it is a problematic assumption. Let’s look back at the case
of work and school communities. What would happen if you were to
end up working in the same company and play in the same team of a
former schoolmate? Is it still fair to say that the link between the two
of you exists for only one predominant reason?
Modeling truly overlapping communities can get rid of this prob-
lem. There are many ways to do it, but we’ll focus on one that is
easy to understand. The starting observation is that networks have
large and messy overlaps. However, just like in the assumption of
clustering links, here we realize that the neighbors of a node usually
are easier to analyze. It is easy for a node to look at a neighbor and
say: “I know this other node for this reason (or set of reasons)”.
The procedure35 works as follows, and I use Figure 38.13 to guide
you. First, we extract the ego network of a node, removing the ego
itself. This creates a simpler network to analyze. In the figure, I
start by looking at node 1 on the top right. This is a graph with two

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
