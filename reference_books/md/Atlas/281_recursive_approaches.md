# X Communities > Hierarchical Community Discovery > Recursive Approaches

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 532-537. Cite as [Atlas/281_recursive_approaches.md p.N].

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

<!-- p.533 -->
hierarchical community discovery
533
5 Vincent D Blondel, Jean-Loup Guil-
laume, Renaud Lambiotte, and Etienne
Lefebvre. Fast unfolding of communities
in large networks. Journal of statistical
mechanics: theory and experiment, 2008
(10):P10008, 2008
6 Marta Sales-Pardo, Roger Guimera,
André A Moreira, and Luís A Nunes
Amaral. Extracting the hierarchical
organization of complex systems.
Proceedings of the National Academy of
Sciences, 104(39):15224–15229, 2007
7 Tiago P Peixoto. Hierarchical block
structures and high-resolution model
selection in large networks. Physical
Review X, 4(1):011047, 2014c
approach that was built with this feature in mind from the begin-
ning, rather than adding it as an afterthought. There are two meta-
approaches for baking in hierarchies in your community discovery:
merging and splitting.
Merging
In the merging approach, you start from a condition where all your
nodes are isolated in their own community and you create a criterion
to merge communities. This is a bottom-up approach. It is similar
to the meta-algorithm from earlier, but it’s not really the same. Let’s
take a look at how it works, highlighting where the differences with
the meta-algorithm are.
The template I’m using to describe this approach is the Louvain
algorithm5. This is one of the many heuristics used to recursively
merge communities with the aim of maximizing modularity6,7,
which happens to be among the fastest and most popular.
The Louvain algorithm starts with each node in its own commu-
nity. It calculates, for each edge, the modularity gain one would get
if they were to merge the two nodes in the same community. Then
it merges all edges with a positive modularity gain. Now we have a
different network for which the expensive modularity gains need to
be recomputed. However, this network is smaller, because of all the
edge merges. You repeat the process until you have all nodes in the
same community. Figure 37.3 shows an example of this process.
High Gain
Low Gain
Figure 37.3: An example of the
first step of the Louvain algo-
rithm. All in-clique edges (like
the representative I highlight
in blue) are merged, while all
out-clique edges (like the repre-
sentative I point to with a gray
arrow) are ignored.
The Louvain algorithm is particularly smart and optimized to find
the best merges by minimizing the amount of computation needed.
Its first step is expensive, because for every edge you have to know
what’s the modularity gain of merging the nodes. However, once you
start merging, it’s fast because you only need to update the gains
of the nodes directly connected to the new partition. Finally, there
is no need to go all the way: we know that putting all nodes in the
same community has modularity zero, so at some point there are no

<!-- p.534 -->
534
the atlas for the aspiring network scientist
8 Aaron Clauset, Mark EJ Newman, and
Cristopher Moore. Finding community
structure in very large networks. Physical
review E, 70(6):066111, 2004
9 Michelle Girvan and Mark EJ New-
man. Community structure in social
and biological networks. Proceedings of
the national academy of sciences, 99(12):
7821–7826, 2002
10 Mark EJ Newman and Michelle
Girvan. Finding and evaluating
community structure in networks.
Physical review E, 69(2):026113, 2004
11 Filippo Radicchi, Claudio Castellano,
Federico Cecconi, Vittorio Loreto,
and Domenico Parisi. Defining and
identifying communities in networks.
Proceedings of the National Academy of
Sciences, 101(9):2658–2663, 2004
12 Santo Fortunato, Vito Latora, and
Massimo Marchiori. Method to
find community structures based on
information centrality. Physical review E,
70(5):056104, 2004
moves that can improve modularity, and we can stop. The algorithm
inspiring it8, for instance, only made one merge per modularity gain
and thus had to perform the expensive modularity gain calculation
more often for larger networks.
What the algorithm does, in practice, is building a dendogram of
communities from the bottom up. Each iteration brings you further
up in the hierarchy. We start with no partition: each node is in its
own community. And then we progressively make larger and larger
communities, until we have only one. Figure 37.4 shows an example
of this approach. This is the crucial difference between the merging
approach and what I discuss previously. In the meta algorithm, you
don’t perform all the merges, you make lots of them at once when
you run your step 1 to find the initial communities.
Iterations
Figure 37.4: The dendogram
building from the bottom up
typical of a “merging” ap-
proach in hierarchical commu-
nity discovery.
Splitting
In the splitting approach, you do the opposite of what I described
so far. You start with all nodes in the same community and you use
a criterion to split it up in different communities. For instance by
identifying edges to cut. This is a top-down approach.
Historically speaking, the first algorithm using this approach used
edge betweenness as its criterion to split communities9,10. That is
not to say there aren’t valid alternatives as your splitting criterion,
including – but not limiting to – edge clustering11 and information
centrality12. However, given its historical prominence, I’m going to
allow the edge betweenness Girvan-Newman algorithm to have its
place under the limelight.
The first step of the algorithm is to calculate the edge betweenness

<!-- p.535 -->
hierarchical community discovery
535
of each edge in the network, that is the normalized number of short-
est paths passing through it (Section 14.2). The assumption is that
edges between assortative communities will have a systematically
higher edge betweenness value than edges inside the communities.
Figure 37.5 shows an example. All edges inside the communities
have a low value because there are many alternative paths you can
take, since all nodes are connected to everybody else in the com-
munity. On the other hand, if you want to go from one node in one
community to a node in another, there’s only one edge you can use.
As a result, its edge betweenness value skyrockets.
1 4
1 4
8 4
1 4
1 4
1 4
1 4
1 6
1 6
1 6
1 6
1 6
Figure 37.5: Two cliques con-
nected by an edge. I label links
with edge betweenness higher
than one with the number of
shortest paths passing through
them.
The second step of the algorithm is to cut the edge with the high-
est edge betweenness. The final aim is to break the network down
into multiple components. Each component of the network is a com-
munity.
Unfortunately, after each edge deletion you have to recalculate
the betwennesses. Every time you alter the topology of the network
you change the distribution of its shortest paths. This makes edge
betweenness extremely computationally heavy. Calculating the edge
betweenness for all edges takes an operation per node and per edge
(O(|V||E|)) and you have to repeat this for every edge you delete,
resulting in a crazy complexity of O(|V||E|2). You cannot apply this
naive algorithm to anything but trivially small networks.
You can now see the parallels with the Louvain method I de-
scribed earlier. The difference is that you are exploring the dendo-
gram of communities from the top down, rather than bottom up.
Each iteration brings you further down in the hierarchy. At the very
top you start with a network with a single connected component. As
you delete edges, you find different connected components. As you
continue, you end up with more and more. At the last iteration, each
node is now isolated.
Differently from the Louvain algorithm, in the Girvan-Newman
method you do not calculate modularity gains as you explore the

<!-- p.536 -->
536
the atlas for the aspiring network scientist
13 Ulrik Brandes and Daniel Fleischer.
Centrality measures based on current
flow. In Annual symposium on theoretical
aspects of computer science, pages 533–544.
Springer, 2005
dendogram. Thus, the algorithm will normally perform all the
possible splits and returns you the full structure, rather than the
cut that maximizes modularity. Thus you will have to calculate the
modularity of each split yourself, something similar to what you see
in Figure 37.6.
Iterations
Modularity
Figure 37.6: The dendogram
building from the top down
typical of a “splitting” approach
in hierarchical community dis-
covery. The left panel shows
the modularity values of each
possible cut.
Higher modularities are better partitions, thus better cuts. The
good cuts will appear as peaks in the modularity profile of the
dendogram. Thus they are the natural points for us to cut it and
get the best partition. Multiple peaks are a clue of a hierarchical
organization, because they identify good partitions with a very
different number of communities.
The aforementioned edge clustering and information centrality
variants use the same algorithm, changing the criterion to determine
which edge to cut. In edge clustering the assumption is that edges
with high clustering are embedded in communities, because all their
neighboring nodes are connected to each other. Note that in this case
we also modify the definition of local clustering coefficient so that it
applies to edges rather than nodes. The guiding principle is to cut
the edges with the lowest clustering first. This is computationally
more efficient than using edge betweenness, because when you cut
an edge you only change the clustering of the neighboring edges: in
edge betweenness all values need to be recomputed.
The information centrality variant has no such benefit, because it
simply uses a different definition of edge betweenness. Specifically it
uses the edge current flow centrality13. It is still more computation-
ally efficient, because it uses random walks rather than shortest paths,
which will treat your CPU with more respect.

<!-- p.537 -->
hierarchical community discovery
537
37.2
Hierarchical Random Graphs: Part 2
This section is a throwback to Section 23.5, where I introduced the
usage of Hierarchical Random Graphs to solve the problem of link
prediction. If you remember, the idea was to divide the graph into a
hierarchical organization, under the assumption that nodes part of
the same hierarchical branch are more likely to connect to each other.
If we start from this assumption, then the natural consequence is also
that these nodes already are densely connected. Thus they are proper
communities!
Note that, however, HRG is more flexible than that: it can also
uncover a disassortative community structure where nodes are less
likely to connect to their community mates.
In Section 23.5 I simply said that “we create a hierarchical rep-
resentation of the observed connections that fits the data,” which
is a rather mysterious non-explanation of how we actually group
nodes into communities. The way the algorithm works is by creating
a dendrogram to fit the data. In the dendrogram, the |V| leaf nodes
are the nodes of the network. The other nodes of the dendrogram are
so-called “internal nodes”, and we need |V| −1 of them to properly
build the full structure.
3 6
2 5
2 6
2 7
3 3
3 5
2 8
3 4
1 4
1 0
1 2
1 3
1 5
1 1
1 6
9
7
3
4
6
8
2
5
1
1 9
1 8
2 3
2 4
2 2
2 0
2 1
1 7
3 0
3 1
2 9
3 2
Figure 37.7: A graph with hi-
erarchical communities (node
color according to the commu-
nity partition at one level of the
hierarchy).
Figure 37.7 shows a network with a hierarchical community struc-
ture. Figure 37.8 is a possible HRG representation of Figure 37.7.
Each internal node i has an associated probability pi. This is the
probability of connecting two nodes u and v that are in the branch
attached to i. So our aim is to assign to all internal nodes the proper
pi probabilities and to shuffle the leaf nodes properly so that the
dendrogram we end up with is the one most likely to describe the
real data.
