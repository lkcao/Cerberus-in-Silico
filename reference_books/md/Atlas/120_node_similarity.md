# IV Centrality > Node Roles > Node Similarity

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 228-233. Cite as [Atlas/120_node_similarity.md p.N].

<!-- p.228 -->
228
the atlas for the aspiring network scientist
the roles I discussed so far – core, periphery, broker, gatekeeper.
Rolx works in the way you would expect from a standard machine
learning framework. The features are represented in a space where
redundancies are eliminated, for instance by running principal
component analysis (Section 5.6). This space is then fed to a classifier,
which tries to find the salient differences between different vector
prototypes. These classes are the different roles a node can play.
Figure 15.4: An example of Rolx
output. Node color encodes the
node’s role.
Figure 15.4 shows an example of Rolx’s output. The network
represents co-authorship in a scientific network. Nodes are scientists
connected if they collaborated on a paper. Rolx is able to find the
different roles played by different authors. Specifically, authors found
four roles of interest:
• Bridges (red): these are the hubs keeping the network together;
• Tightly knit (blue): these are the authors who have a reliable group
of co-authors, and are usually embedded in cliques;
• Pathy (green): authors who are part of long stretches;
• Mainstreram (purple): everything else.
Note that, with Rolx, you can also estimate how much each role
tends to connect with nodes in a similar role. For instance, by their
very nature, bridges tend to connect to nodes with different roles,
while tightly knit nodes band together. This is related to the concepts
of homophily and disassortativity, which we’ll explore in Chapter 30.
15.2
Node Similarity
Structural Equivalence
When two nodes have the same role in a network they are, in a sense,
similar to each other. Researchers have explored this observation

<!-- p.229 -->
node roles
229
4 Robert A Hanneman and Mark Riddle.
Introduction to social network methods.
2005
5 Gerard Salton. Automatic text process-
ing: The transformation, analysis, and
retrieval of. Reading: Addison-Wesley, 169,
1989
and derived measures of “node similarity”. We can also call this
“Structural Equivalence”, as two nodes with similar roles in similar
areas of the network are keeping the network together in the same
way. In fact, structural equivalence is the stricter test of node similarity,
which we can relax to obtain alternative measures.
In this part of the book we have assumed a structural view of
nodes, unless otherwise specified. What this means is that, for
betweenness centrality or the k-core algorithm, nodes don’t have
metadata, or internal statuses, or attributes. The only way to tell
the difference between one node and another is by looking at their
degrees and the nodes they connect to.
5
4
1
2
3
6
(a)
3
1
2
4
5
6
(b)
Figure 15.5: (a) An example
of two structurally equivalent
nodes (nodes 1 and 2). (b) Here,
nodes 1 and 2 are not struc-
turally equivalent, because
node 1 has a neighbor that
node 2 does not.
This is important to point out in this section, because it helps
understanding the definition of structural equivalence. For two nodes
to be structurally equivalent they have to be connected to the same
neighbors4. If they do, they are indistinguishable from one another,
therefore they cannot be any more similar. Consider Figure 15.5(a):
nodes 1 and 2 have the same neighbors and no other additional one.
If I were to flip their IDs, you would not be able to tell. There is
no extra information for you to do so, because all you have is their
neighbor set.
On the other hand, we can tell the difference between nodes 1
and 2 in Figure 15.5(b). That is because we know that node 1 also
connects to node 3, which node 2 does not. So the two nodes are not
structurally equivalent. You can use any vector similarity measure
to estimate structural equivalence. For instance, you can calculate
the number of common neighbors or the Jaccard similarity of the
neighbor sets between u and v. In Figure 15.5(b), nodes 1 and 2 have
three common neighbors out of four possible, thus their structural
equivalence is 0.75.
Alternatively, one could use cosine similarity5, Pearson correlation
coefficients, or inverse Euclidean distance. In all these cases, you
have to transform the neighbor set into a numerical vector. If you sort
the nodes consistently, each node can be represented as a vector of

<!-- p.230 -->
230
the atlas for the aspiring network scientist
3
1
2
4
5
6
(a)
Node 1
Node 2
0
0
0
0
1
0
1
1
1
1
1
1
(b)
Figure 15.6: (a) A simple graph.
(b) The adjacency vector repre-
sentations of node 1 and node
2.
zeros and ones. Zeros correspond to nodes not connected to u, while
ones are u’s neighbors. These are the rows in the adjacency matrix
corresponding to the nodes, as Figure 15.6 shows. You can input the
vectors corresponding to u and v to any of the mentioned measures
and obtain their structural equivalence. For instance, the Pearson
correlation coefficient of nodes 1 and 2 in Figure 15.6 is around 0.7.
Automorphic Equivalence
Automorphic equivalence is a more relaxed version of structural equiv-
alence. To understand it, we need to introduce the concepts of iso-
morphism and automorphism. We call two graphs “isomorphic” if they
have the same topology: the graph in Figures 15.5(a) and 15.5(b)
would be isomorphic if you were to add an edge in Figure 15.5(b)
between nodes 2 and 3. As a mnemonic trick: “iso” = same, and
“morph” = “shape” – two isomorphic graphs have the same shape.
We’ll see how to determine whether two graphs are isomorphic in
Section 41.3.
A graph is “automorphic” if it is isomorphic with itself. This
means that you can shuffle all node IDs of your graph such that you
preserve the neighborhoods of all nodes – of course we care about
non-trivial automorphisms, you can always find an automorphism
by not swapping anything. If node 1 was connected only to nodes
2 and 3 in G, you can only swap its ID with another node that only
has two connections and those connections lead to nodes that have
swapped their IDs with nodes 2 and 3. The graph in Figure 15.7(a) is
automorphic because we can swap around labels respecting this rule
– as I do in Figure 15.7(b).
So, for automorphic equivalence, two nodes are equivalent if you
can perform this re-labeling. To understand what this means con-
sider nodes 1 and 2 in Figure 15.6(a). They are NOT automorphically
equivalent because, if we swap their labels, there is no further relabel-
ing we can do to render the graph isomorphic. We’re not allowed to

<!-- p.231 -->
node roles
231
5
2
4
1
3
6
(a)
2
1
4
5
6
3
(b)
Figure 15.7: An example of rela-
beling of the graph to highlight
the automorphic equivalence
between nodes 1 and 2.
swap nodes 3 and 6, because they have a different number of neigh-
bors. In Figure 15.7(a), instead, nodes 1 and 2 are automorphically
equivalent. We can swap their labels, which forces us to swap node 3
and 6’s labels too. The resulting graph, in Figure 15.7(b), is identical
to the original.
In this case, nodes 1 and 2 are not structurally equivalent, because
they both have neighbors that the other node doesn’t have, but
they are automorphically equivalent, because you can perform
the re-labeling. Every structurally equivalent pair of nodes is also
automorphically equivalent, but two automorphically equivalent
nodes might not be structurally equivalent.
In an automorphic graph, there must be pairs of automorphic
equivalent nodes by definition. In non-automorphic graphs, some
nodes can still be automorphic equivalent if you can perform a
local relabeling. You could imagine Figure 15.7(a) to be embedded
in a larger non-automorphic graph, but that would not affect the
automorphism between nodes 1 and 2.
While structural equivalence focused on nodes that had literally
the same neighbors in the network, automorphic equivalence focuses
on nodes that belong to the same local structure type, even if they
don’t have the exact same set of neighbors.
Regular Equivalence
The most relaxed variant of node similarity is regular equivalence. In
regular equivalence, nodes can be equivalent to each other if they
have connections to equivalent nodes. This is most easily understood
in hierarchies. Consider Figure 15.8. In the figure, we can find three
equivalence classes containing, respectively: {1}, {2, 3}, and {4, 5, 6}.
The third class is defined by those nodes connected to nodes of class
two but without connections to class one. Class two connects to both
class one and class three, even if the number of connections to the
members of class three can vary. Class one is the mirror of class three:

<!-- p.232 -->
232
the atlas for the aspiring network scientist
5
2
3
1
4
6
Figure 15.8: A graph with three
regularly equivalent classes of
nodes.
6 Glen Jeh and Jennifer Widom. Sim-
rank: a measure of structural-context
similarity. KDD ’02, New York, NY, USA,
2002. ACM. ISBN 158113567X. doi:
10.1145/775047.775126. URL https:
//doi.org/10.1145/775047.775126
7 Vincent D Blondel, Anahí Gajardo,
Maureen Heymans, Pierre Senellart,
and Paul Van Dooren. A measure
of similarity between graph vertices:
Applications to synonym extraction
and web searching. SIAM review, 46(4):
647–666, 2004
it connects to nodes in class two, but to no node in class three.
How can you quantify regular equivalence? One way is to realize
this is a recursive problem: similar nodes connect to similar nodes6,7.
So, if we say our similarity score is σ, a matrix with a value per
node pair, then we can say that two nodes u and v are similar if their
neighbors are similar. In mathematical form:
σuv = α∑
ij
AuiAvjσij,
so you are iterating over all pairs of u’s neighbors (i) and v’s
neighbors (j) and using their similarity (σij) to estimate u and v’s
similarity. If you write this in matrix form, you get that σ = αAσA,
which looks like an eigenvector problem – and, in fact, it is. To get
the real similarity, you need to apply this formula many times, say l
times. That is why you need an α in front: by applying this formula
l times you are using paths of length l to estimate the similarity,
but you care more about nodes that are closer to u and v and not
those that are l hops away. If α < 1, the αl < αl−1 and you get
smaller contributions from nodes that are father away. This should
be familiar to you, because that’s the same logic as Katz centrality we
just saw in Section 14.4.
If you want to boost the similarity of a node with itself, you can
always use the identity matrix: σ = αAσA + I. However, you should
be careful because this measure as written here reduces to something
similar to structural equivalence. If you run this formula on the net-
work in Figure 15.8 you get that nodes 1 , 4, 5 and 6 are all similar –
in intuitive terms, you’d get that CEOs are similar to interns because
they both connect to middle managers. Figure 15.9 shows you the
similarity matrix you’d get, and you can see node 1 is as similar to
node 4 as nodes 2 and 3 are to each other. So you need to ensure that
your initial classes are respected somehow.
To sum up the difference between structural, automorphic, and
regular equivalence, consider familial bonds. Two women with the
same husband and the same children are structurally equivalent: they

<!-- p.233 -->
node roles
233
Figure 15.9: The regular equiv-
alence of the nodes from the
network in Figure 15.8. The
rows and columns of the matrix
are sorted according to the
numerical id of the node.
8 Jie Zhou, Ganqu Cui, Zhengyan
Zhang, Cheng Yang, Zhiyuan Liu, and
Maosong Sun. Graph neural networks:
A review of methods and applications.
arXiv preprint arXiv:1812.08434, 2018
9 Zonghan Wu, Shirui Pan, Fengwen
Chen, Guodong Long, Chengqi Zhang,
and Philip S Yu. A comprehensive
survey on graph neural networks. arXiv
preprint arXiv:1901.00596, 2019
have the same relationships with the same people (in fact, they would
be the same person – although this is not a necessary requirement
for structural equivalence). Two women can be automorphically
equivalent if they have the same number of husbands and the same
number of children. Finally, to be regularly equivalent to a married
woman with children you have to be a married woman with children,
even if you have a different number of relations – the woman with
fewer husbands will definitely lead a less frustrating life.
There are many other measures of node similarity. Researchers
usually define new ones to better solve a problem called “link predic-
tion”, under the assumption that two similar nodes are more likely
to connect to each other. We will see more node similarity measures
than you want to know in Chapter 23. Node similarity can be used to
estimate network similarity, which is the topic of Chapter 48.
15.3
Node Embeddings
So far we’ve been pretty rigid in the way we wanted to classify nodes
into roles. Either we explicitly defined the roles with strict rules, or
we adopted the similarity approach, finding which node plays a
similar structural role to which other node. This is a sort of “zero-
dimensional” approach, where everything collapses in a single label.
One could use instead node embeddings, which determine the role
of a node with a vector of numbers and then classifies the node with
it. Recently, the most common way to discover such roles has become
the use of graph neural networks. I will explain more in detail how
they work much later in the book – if you think what follows is a
bunch of gobbledygook, you should check out Part XI. Here I will
just show the general shape of the problem they are solving and how
it can be used to infer node roles.
When it comes to detect node roles, graph neural networks use
machine learning techniques (Chapter 4) to learn a function classify-
ing nodes8,9. Figure 15.10 shows a general schema for graph neural
networks. We start from some training data. This could be the graph
itself with some nodes labeled and some not, or a graph or a collec-
tion of graphs with labeled nodes. We pass this graph as the input to
the hidden layers. The role of the hidden layers is to learn a function
