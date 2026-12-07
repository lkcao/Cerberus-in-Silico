# XI Graph Mining > Frequent Subgraph Mining > Graph Isomorphism

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 591-595. Cite as [Atlas/316_graph_isomorphism.md p.N].

<!-- p.591 -->
frequent subgraph mining
591
12 Leo Torres, Pablo Suárez-Serrato, and
Tina Eliassi-Rad. Non-backtracking
cycles: length spectrum theory and
graph mining applications. Applied
Network Science, 4(1):41, 2019
13 Brendan D McKay et al. Practical
graph isomorphism. Department of Com-
puter Science, Vanderbilt University
Tennessee, USA, 1981
14 Scott Aaronson. P=?np. Electronic
Colloquium on Computational Complexity
(ECCC), 24:4, 2017. URL https://eccc.
weizmann.ac.il/report/2017/004
15 László Babai. Graph isomorphism in
quasipolynomial time. In Proceedings of
the forty-eighth annual ACM symposium
on Theory of Computing, pages 684–697.
ACM, 2016
16 Boris Weisfeiler and Andrei Leman.
The reduction of a graph to canonical
form and the algebra which appears
therein. nti, Series, 2(9):12–16, 1968
41.3
Graph Isomorphism
General Idea
Colloquially speaking, we can state the graph isomorphism problem
as follows: given two graphs, decide whether they are the same
graph. Two graphs are the “same” if they have the same topology.
More formally, graph isomorphism is the search of a function which
maps each node of a graph to each node of the other graph, such that
they have the same neighbors – identically mapped nodes13.
Are the graphs in Figure 41.3(a-b) isomorphic? Table 41.3(c) at-
tempts to answer positively: it relabels nodes from Figure 41.3(a)
into nodes from Figure 41.3(b). Since all nodes are connected to
their identically labeled neighbors, the answer is yes, the graphs are
isomorphic – in fact they’re both 4-cliques.
4
3
2
1
(a)
d
a
c
b
(b)
G1
G2
1
c
2
a
3
d
4
b
(c)
Figure 41.3: (a, b) Two graphs,
with their nodes labeled with
their ids. (c) A function connect-
ing the node ids from graph (a)
to the node ids of graph (b).
This example is simple enough, but the problem gets very ugly
very soon when we start considering non-trivial graphs. Subgraph
isomorphism is an NP-complete problem14: a type of problem where
a correct solution requires you to try all possible combinations of
labeling. This grows exponentially and requires a time longer than
the age of the universe even for simple graphs of a few hundreds
nodes.
That is why we’re looking for efficient algorithms to solve graph
isomorphism. Recently, a claim of a quasi-polinomial algorithm
shook the world15 – well, parts of it. However, this is more of a
theoretical find, which cannot be used in practice. Given how hard
the problem is, we can either try to solve it quickly by paying the
price of getting it wrong sometimes, or more slowly but having an
exact solution. I’ll give an example for both strategies, since they are
both quite important for the rest of this book part.
Approximate Solutions
One of the most well-known ways to approximate a solution to graph
isomorphism is to use the Weisfeiler-Lehman algorithm16. Part of the

<!-- p.592 -->
592
the atlas for the aspiring network scientist
reason why Weisfeiler-Lehman is popular comes from the fact that
it approximates the behavior of message-passing neural networks –
which we’ll see in Chapter 44 –, providing a nice connection between
isomorphism and deep learning on graphs. The Weisfeiler-Lehman
approach is intuitively simple, and I show an example in Figure 41.4.
12
13
14
15
11
12
13
14
15
11
6
7
8
9
10
6
7
8
9
10
3
4
5
1
2
3
4
5
1
2
Figure 41.4: The Weisfeiler-
Lehman algorithm. The node
colors represent the node’s
classes, based on the degree. In
the first step (top) red means
degree 3 and blue means de-
gree 2 for all networks. In the
second step each color changes
according to a consistent rule
within a given network. Finally,
we have the histogram of node
colors.
We start by giving a color to a node – classically, each node with
the same degree will get the same color. Then, each node will get a
new color by combining its color with the colors of all its neighbors.
For instance, in the second step of Figure 41.4, the left and middle
networks encode three new colors. Green means “I’m red and I’m
connected with two blue nodes and one red node”, purple means
“I’m blue and I’m connected with two red nodes”, and orange means
“I’m blue and I’m connected with one red and one blue node”. The
network on the right is different, because it is not isomorphic with
the other two, so its colors are determined with different rules –
which I’m sure you can figure out.
In technical computer science terms, these sentences I used to de-
termine the new colors are called a “hash function”. A hash function
gives a unique output to each different input, that is to say we end
up with a new color that is uniquely determined by all the colors that
went in. At some point, there are no more changes, the graph reaches
stability and there is no point in continuing. Note that, for the net-
work on the right in Figure 41.4 that actually happened at step one,
so step two wasn’t necessary – I included it for aesthetic purposes.
At this point a network can be described by a the color histogram
of its nodes, which is the number of nodes with a given color – the

<!-- p.593 -->
frequent subgraph mining
593
17 László Babai and Ludik Kucera.
Canonical labelling of graphs in linear
average time. In 20th annual symposium
on foundations of computer science (sfcs
1979), pages 39–46. IEEE, 1979
18 Jin-Yi Cai, Martin Fürer, and Neil
Immerman. An optimal lower bound
on the number of variables for graph
identification. Combinatorica, 12(4):
389–410, 1992
bottom row of Figure 41.4. Two networks with the same color his-
tograms are isomorphic: they have the same number of nodes with
the same colors. Indeed, the networks on the left and in the middle
are isomorphic to each other, while the one on the right isn’t.
This works well for most networks, and it is guaranteed to finish
after at most |V| steps17. However, you’re a smart reader and you
know you’re reading a section titled “approximate solutions”, so you
know there’s a catch. The test sometimes fails. You can see in Figure
41.5 a case in which two non-isomorphic graphs result in the same
color histogram. You can tell that the graphs are not isomorphic,
because one has two triangles and the other has none.
7
8
9
10
11
12
2
3
4
5
6
1
Figure 41.5: The Weisfeiler-
Lehman algorithm. The node
colors represent the node’s
classes, based on the degree. In
both cases, red means “one red
and one blue neighbor” and
blue means “two red and one
blue neighbor”.
There are ways to fix this issue, for instance by aggregating not
only the information from direct neighbors, but from nodes at k-hops
away18. However, as you might expect, this greatly increases the
computational complexity of the approach.
Note that here I use simple colors based on the degree for simplic-
ity. Nothing would change in my explanation if you were to have
more complex labels – for instance some sort of node attributes. As
long as you hash those attributes into a label uniquely identify by a
specific set of attribute values, the algorithm works the same and will
produce the same results shown in this section.
Another popular solution in this class is by using DFS codes,
which I’m going to treat extensively in Section 41.4 due to their con-
venient connections to itemset mining. This property of DFS codes
make them more useful in many practical contexts than Weisfeiler-
Lehman. Specifically, we’ll see how you can save computations with
DFS codes if you are growing motifs by adding nodes and edges,
while Weisfeiler-Lehman doesn’t allow you to do so.
Exact Solutions
If one needs to solve graph isomorphism exactly, to the best of my
knowledge, the current practical state of the art to solve graph iso-

<!-- p.594 -->
594
the atlas for the aspiring network scientist
19 Luigi Pietro Cordella, Pasquale Fog-
gia, Carlo Sansone, and Mario Vento.
An improved algorithm for matching
large graphs. In 3rd IAPR-TC15 workshop
on graph-based representations in pattern
recognition, pages 149–159, 2001
20 Luigi P Cordella, Pasquale Foggia,
Carlo Sansone, and Mario Vento. A
(sub) graph isomorphism algorithm
for matching large graphs. IEEE
transactions on pattern analysis and
machine intelligence, 26(10):1367–1372,
2004
21 Vincenzo Carletti, Pasquale Foggia,
Alessia Saggese, and Mario Vento.
Introducing vf3: A new algorithm for
subgraph isomorphism. In Graph-Based
Representations in Pattern Recognition:
11th IAPR-TC-15 International Workshop,
GbRPR 2017, Anacapri, Italy, May 16–18,
2017, Proceedings 11, pages 128–139.
Springer, 2017b
22 Vincenzo Carletti, Pasquale Foggia,
Alessia Saggese, and Mario Vento.
Challenging the time complexity of
exact subgraph isomorphism for huge
and dense graphs with vf3. IEEE
transactions on pattern analysis and
machine intelligence, 40(4):804–818, 2017a
morphism is the VF2 algorithm19,20 – recently evolved to VF321,22.
Since I’m just going to give the general idea of the backtracking pro-
cess it implements, the sophisticated differences between the various
approaches aren’t all that important. Most of the power of these al-
gorithms come in a series of heuristics they can use to make good
guesses, but here I’m just interested in talking about the general idea.
“Heuristics” means to do your darnedest not to actually run the
algorithm itself, or to do it in a way that you expect it to finish more
quickly. For instance, the first step of VF2 is to make all easy checks
that don’t really require much thought. As an example, two graphs
cannot be isomorphic if they have a different number of nodes or a
different number of edges. If this check fails, you can safely deny the
isomorphism. Once all these heuristic all have confirmed that the
graphs could be isomorphic, then you have to begrudgingly actually
look at the network, which is to say that you apply the following
procedure:
• Step #1: match one node in G1 with a node in G2;
• Main loop: try to match the n-th node in G1 with the n-th node
in G2. If the match is unsuccessful, recursively step back your
previous matches and try a new match;
• End loop, case 1: you explored all nodes in G1 and G2, then the
graphs are isomorphic;
• End loop, case 2: you have no more candidate match, then the
graphs are not isomorphic.
Most of the heavy lifting is made in the main loop, when checking
whether a match is successful or not, but most of the cleverness is in
step #1: prioritizing good matches that are more likely to succeed –
for instance never trying to match two nodes with different degrees.
An illustrated example with a simple graph would probably be
helpful. Consider Figure 41.6. VF2 attempts to explore the tree of
all possible node matching (Figure 41.6(c)). It starts from the empty
match – the root node.
The first attempted match always succeeds, as any node can be
matched to any other node – in this case matching node 1 with node
a. For the second match to succeed, we need that the two matched
nodes are connected to each other. Since node a connects to node b
and node 1 connects to node 2, then the 1 = a and 2 = b match is a
success.
However, attempting to match 3 = c fails, because while node 2
is connected to node 3, node b (matched with 2) isn’t connected to
c (matched to 3). Thus VF2 backtracks: it undoes the last matches

<!-- p.595 -->
frequent subgraph mining
595
a
c
b
(a)
1
2
3
(b)
7
9
6
8
1 2
1 1
1 3
2
1 0
1
5
3
4
2 = c
3 = b
1 = b
2 = a
3 = c
1 = a
2 = b
3 = c
*
(c)
Figure 41.6: (a, b) Two graphs,
with their nodes labeled with
their ids. (c) The inner data
structure used by the VF2 algo-
rithm to test for isomorphism.
I label each node with the at-
tempted match. The node color
tells the result of the match
(green = successful, red = un-
successful). I label the edges to
follow the step progression of
the algorithm.
23 Mikko Kivelä and Mason A Porter.
Isomorphisms in multilayer networks.
IEEE Transactions on Network Science and
Engineering, 5(3):198–211, 2017
24 Vijay Ingalalli, Dino Ienco, and
Pascal Poncelet. Sumgra: Querying
multigraphs via efficient indexing. In
International Conference on Database
and Expert Systems Applications, pages
387–401. Springer, 2016
25 Giovanni Micale, Alfredo Pulvirenti,
Alfredo Ferro, Rosalba Giugno, and
Dennis Shasha. Fast methods for finding
significant motifs on labelled multi-
relational networks. Journal of Complex
Networks, 2019
and starts from the last successful match – provided that there are
possible matches to try. In this case there aren’t , so it backtracks
again.
Trying to set 2 = c and 3 = b fails again, for the same reason as
before. So VF2 has to give up also on the 1 = a match and start from
scratch. Luckily, there’s another possible move: 1 = b. When we go
down the tree all matches are successful, until we touched all nodes
in the graph. At that point, we can safely conclude the two graphs
are isomorphic. Note that Figure 41.6(c) doesn’t include the branches
that VF2 never tries in this case, for instance the 1 = c branch.
You can see here what I meant by smart heuristics that can help
making the algorithm faster. The 1 = a starting move was particularly
stupid, because node 1 and node a don’t have the same degree, so
they could never have matched. With the heuristic of “only try to
match nodes with the same degree” you could have saved a lot of
computation by starting directly with the 1 = b move – and that’s
what VF2 does.
As expected, multilayer networks provide another level of dif-
ficulty. One can perform graph isomorphism directly on the full
multilayer structure23, or give up a bit of the complexity and repre-
sent them as labeled multigraphs24,25.
41.4
Transactional Graph Mining
So far we’ve been dealing with network motifs on a “top-down”
approach. We have some motifs of interest and we ask ourselves
whether they are overexpressed or underexpressed. This implies that
you have to start with your motifs already in mind. This might not be
