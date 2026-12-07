# XI Graph Mining > Frequent Subgraph Mining > Single Graph Mining

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 600-604. Cite as [Atlas/318_single_graph_mining.md p.N].

<!-- p.600 -->
600
the atlas for the aspiring network scientist
exploration with a DFS code: a sequence of quintuples (id of source
node, id of target node, label of source node, label of edge, label of
target node). Figure 41.12 shows the DFS codes for the three explo-
rations in Figure 41.11. Note that, every time we explore a node with
backward edges, we insert them in the code immediately, before
continuing with the DFS exploration.
Order
DFS1
DFS2
DFS3
0
(0, 1, a, a, b)
(0, 1, b, a, a)
(0, 1, a, a, a)
1
(1, 2, b, b, a)
(1, 2, a, a, a)
(1, 2, a, a, b)
2
(2, 0, a, a, a)
(2, 0, a, b, b)
(2, 0, b, b, a)
3
(2, 3, a, c, c)
(2, 3, a, c, c)
(2, 3, b, b, c)
4
(3, 1, c, b, b)
(3, 0, c, b, b)
(3, 0, c, c, a)
5
(1, 4, b, d, c)
(0, 4, b, d, c)
(2, 4, b, d, c)
Figure 41.12: The DFS codes for
the DFS explorations in Figure
41.11. DFS exploration edges in
blue. For backward edges (pur-
ple) the node id of the source is
higher than the node id of the
target.
Once you have all DFS codes for a graph, you can find the min-
imum DFS code, by simply sorting them alphanumerically. The
minimum DFS code – in our example the third one (DFS3 in Table
41.12) – is a canonical representation for a graph. Two graphs with
the same minimum DFS code are isomorphic, and if you encounter a
non-minimum DFS code in your search space you can safely ignore it.
It is necessary to remind you what I said in Section 41.3: DFS codes
provide an approximate solution to the graph isomorphism problem,
so you might get it wrong sometimes. However, it is an occurrence
rare enough not to impact you in practice most of the times.
We’re ok paying this price of approximation because DFS codes
allow you to reduce the graph mining problem to a frequent itemset
problem. What before I called items a1, a2, and a3 are now items like
(0, 1, a, a, a), (1, 2, a, a, b), and (2, 0, b, b, a). If you always find them
together with the additional (2, 3, b, b, c), you have built a graph
association rule! So, with this canonical graph representation, you
can solve the frequent subgraph mining problem with any frequent
itemset algorithm (like Apriori).
41.5
Single Graph Mining
Transactional graph mining is great because it’s a very similar prob-
lem to frequent itemset mining and has some interesting applications.
For instance, your graph database could contain thousands of differ-
ent chemical compounds, and you want to find the most common
substructures among all those molecules. However, there’s a great
deal of network data that doesn’t fit this mold.
For instance, if you want to mine all frequent patterns in a social
network, you typically have a single large graph. In those cases, you
cannot have as definition of support the “number of graphs in which

<!-- p.601 -->
frequent subgraph mining
601
the pattern appears” as in the transactional setting. That number is
always going to be either zero – the pattern doesn’t appear – or one.
What you want to do, instead, is to count the number of times the
patterns appear in the single network.
However, such naive support definition won’t work. To see why,
consider the example in Figure 41.13. It’s obvious that the red node
motif appears only once: there’s only one red node. However, naively,
we could say that motif m2 appears twice. This is unacceptable,
because it breaks the anti-monotonicity rule: a motif can only occur
at most as much as the least frequent of its sub-motifs. Since m2
contains m1, it cannot appear more often than m1.
Motifs 
Data
m1
m2
Figure 41.13: Two motifs (left)
and our graph data (right).
Motif m1 appears only once.
How many times does motif m2
appears?
If we were to accept it to have higher support than its submotifs,
we could not prune the search space using Apriori’s strategy, mean-
ing that we would have to explore an exponentially growing set of
possibilities. This would make single graph mining impractical in all
but trivial scenarios.
So the main quest for single graph mining is the one for an anti-
monotonic support definition that is sufficiently easy to compute
– otherwise we don’t gain much time – and that hopefully makes
intuitive sense. I’m going to show you three alternatives: using ego
networks (Section 30.1), harmful overlap, and the minimum image
support.
Ego Networks
One option is to bring back the problem into familiar territory. One
can split the single graph in many different subgraphs and then
apply any transactional graph mining technique. For example, one
could take the ego networks of all nodes in the network. The support
definition would then be the number of nodes seeing the pattern
around them in the network.
Harmful Overlap
Another option starts from recognizing that the entire problem of
non-monotonicity is due to the fact that motif m2 appears twice only
because we allow the re-use of parts of the data graph when counting

<!-- p.602 -->
602
the atlas for the aspiring network scientist
39 Michihiro Kuramochi and George
Karypis. Finding frequent patterns in
a large sparse graph. Data mining and
knowledge discovery, 11(3):243–271, 2005
40 Mathias Fiedler and Christian Borgelt.
Support computation for mining
frequent subgraphs in a single graph. In
MLG, 2007
the motif’s occurrences. In Figure 41.13, we use the red node in the
data graph twice to count the support of m2. In practice, the two
patterns supporting m2 overlap: they have the single red node in
common. We could forbid such overlap: we don’t allow the re-use
of nodes when counting a motif’s occurrences. With such a rule, m2
would appear only once in the data graph. If we applied the rule,
we would have an anti-monotone support definition39: larger motifs
would only appear fewer times or as many times as the smaller
motifs they contain.
Motif 
Data
A
D
B
C
Simple
Overlap
Harmful
Overlap
4
2
3
7
6
9
5
8
1
B
C
D
A
D
C
B
A
Figure 41.14: From left to right:
a pattern, the graph dataset,
and its corresponding simple
and harmful overlap graphs.
I label each occurrence of the
motif with a letter, which also
labels the corresponding node
in the overlap graph.
To see how, consider Figure 41.14. The motif appears four times,
but each of these four occurrences share at least one node. We can
create an “overlap graph” in which each node is an occurrence in
the data graph, and we connect occurrences if they share at least
one node. If we forbid overlaps, we only want to count “complete”
and non-overlapping occurrences. This is equivalent of solving the
maximum independent set problem (see Section 12.3) on the overlap
graph: finding the largest set of nodes which are not connected to
any other member of the set. In this case, we have four independent
sets all including a single node – because the overlap graph is a
clique – and thus the pattern occurs only once.
This is the simple overlap rule and it is usually too strict. There
are some overlaps between the occurrences that do not “harm” the
anti-monotonicity requirement for the support definition40. To find
harmful overlaps you need to do two things. First, you look at which
nodes are in common between two occurrences. For instance, in
Figure 41.14, A ∩B = {1, 8}, A and B share nodes 1 and 8. Second,
you need to make sure that these nodes that are in common between
the two occurrences are not required to map the same nodes at the
same time. In the case of A and B they are, because the only way to
map the top red node in the motif is to use node 8 for A and 1 for B.
This is a harmful overlap.
The non-harmful overlaps are the ones in which this doesn’t

<!-- p.603 -->
frequent subgraph mining
603
41 Björn Bringmann and Siegfried
Nijssen. What is frequent in a single
graph? In Pacific-Asia Conference on
Knowledge Discovery and Data Mining,
pages 858–863. Springer, 2008
happen. For instance A and C are not overlapping harmfully: the
only node in common between A and C is node 1. However, we
do not need node 1 to map the same node in the motif in A and C:
when we use node 1 in A we use node 9 in C, when we use node 1
in C we use node 8 in A. Node 1 is also the only node in common
between A and D, but in this case the overlap is harmful, because we
use it to map the same node in the motif: the bottom red node.
The simple and harmful overlap build different overlap graphs,
but then they count occurrences in the same way, using the maxi-
mum independent set problem. In the example from Figure 41.14 this
leads to different support values: for the harmful support, the motif
occurs twice in the network – you have two independent sets of size
two (A, C and B, D).
Minimum Image Support
The problem of simple and harmful overlap is that they have to solve
the maximum independent set problem for every motif we search in
a possibly very large overlap graph, which is a hard problem. Thus,
researchers proposed a new definition which skips this computation:
the minimum image support41. In this definition, what matters is
that we do not re-use the same node in the network to play the same
role in the motif.
(a)
A B C D Count
8
1 1
9
3
5
3 3
7
3
2
6 6
4
3
1
8 9
1
3
(b)
Figure 41.15: (a) The motif (b)
The image table for the mini-
mum image support definition,
with the motif’s nodes as rows
and all the occurrences of the
motif as columns. Each cell
records the node id we use for
the mapping.
In practice, we look at which node in the network we use to map
each node in the motif. To do so, we build an “image” table. Figure
41.15 shows the image table for the example in Figure 41.14. In the
table, we record the node in the network playing the role of a specific
node in the motif. Thus, the support of the motif is the minimum
number of distinct row values – two identical values in a row stand
for an incompatible pair of occurrences.

<!-- p.604 -->
604
the atlas for the aspiring network scientist
42 Manlio De Domenico, Mason A
Porter, and Alex Arenas. Muxviz: a tool
for multilayer analysis and visualization
of networks. Journal of Complex Networks,
3(2):159–176, 2015c
The aforementioned Moss method is able to deal with multigraphs,
thus it can be used for some multilayer graph mining as well – as-
suming your multilayer network can be represented as a multigraph.
Otherwise, Muxviz42 allows for multilayer motif counting, but em-
ploys a naive support definition and thus cannot be used for graph
mining, due to the break of the anti-monotonicity requirement.
41.6
Summary
1. Machine learning can give you powerful insights about your net-
works, but first you need to find a way to transform the complex
structure of a network into numerical values that can be handled
by machine learning algorithms. One way to do so is to count
network motifs.
2. Network motifs are small simple graphs that you can use to
describe the topology of a larger network. For instance, you can
count the number of times a triangle or a square appears in your
network.
3. To do so, you need to solve the problem of “graph isomorphism”,
which is the task of determining whether two graphs have the ex-
act same topology. Graph isomorphism is a computationally heavy
problem to solve, which can be tackled quickly in an approximate
way, or slowly in an exact way.
4. Frequent subgraph mining is the graph equivalent of frequent
itemset mining: to efficiently find all the graph motifs that appear
in your network, avoiding to perform the expensive graph isomor-
phism problem for patterns that you already discovered not being
frequent.
5. Frequent subgraph mining comes in two flavors. Transactional
mining analyzes many small networks and counts the number
of networks containing the motif we’re counting. Single graph
mining analyzes a single large graph and counts the number of
times the motif appears.
6. Unfortunately, simply counting motif appearances in a single
graph cannot support an efficient exploration of the search space,
because larger motifs might appear more often than smaller motifs,
i.e. the counting function is not-monotonic.
7. We have different ways of counting the frequency of a motif in a
single graph that are anti-monotonic. They are all based on the
concept that we should not count twice patterns that are overlap-
ping, for different definitions of what “overlapping” means.
