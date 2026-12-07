# XI Graph Mining > Frequent Subgraph Mining > Transactional Graph Mining

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 595-600. Cite as [Atlas/317_transactional_graph_mining.md p.N].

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

<!-- p.596 -->
596
the atlas for the aspiring network scientist
26 Jiawei Han, Jian Pei, and Yiwen Yin.
Mining frequent patterns without
candidate generation. In ACM sigmod
record, volume 29, pages 1–12. ACM,
2000
27 Jian Pei, Jiawei Han, Runying Mao,
et al. Closet: An efficient algorithm
for mining frequent closed itemsets.
In ACM SIGMOD workshop on research
issues in data mining and knowledge
discovery, volume 4, pages 21–30, 2000
28 Jiawei Han, Hong Cheng, Dong Xin,
and Xifeng Yan. Frequent pattern
mining: current status and future
directions. Data mining and knowledge
discovery, 15(1):55–86, 2007
29 Rakesh Agrawal, Ramakrishnan
Srikant, et al. Fast algorithms for mining
association rules. In Proc. 20th int. conf.
very large data bases, VLDB, volume 1215,
pages 487–499, 1994
30 That is, the support function is anti-
monotonic: it can only stay constant or
shrink as your set grows in size.
possible. Sometimes, you need a “bottom-up” approach: you want an
algorithm telling you the frequencies of all possible simple network
motifs. This is usually the task of frequent subgraph mining.
We split frequent subgraph mining in two: transactional and sim-
ple graph mining. Transactional graph mining was developed first,
because single graph mining introduces some non-trivial problems.
It’s best to start by explaining transactional graph mining, and we’ll
deal with the additional obstacles of single graph mining later (in
Section 41.5).
Frequent Itemset Mining
Transactional graph mining is inspired by frequent itemset mining, a
classical problem in data mining26,27,28. In frequent itemset mining,
your input is a collection of sets. Each set includes different objects.
The objective is to find the subsets that appear more often in your
collection of sets. The number of times each subset appear is called
support. We increase support by one each time we find a subset
inside a set in the collection. Figure 41.7 provides an example.
From Figure 41.7 you can see that this problem explodes in com-
plexity very soon. Even with just five itemsets and five items, the
number of possible subsets can get very high. Thus the crucial prob-
lem in frequent itemset mining is how to efficiently explore the
search space. There are many algorithms to do it, but I’ll focus on
the old and legendary Apriori29, given its simplicity and its didactic
potential.
Data
Frequency
4
5
3
2
1
3
2
1
1
3
1
1
2
1
Figure 41.7: An example of
frequent itemset mining. The
original data is on the left, one
line per set of items (itemset).
We calculate the frequency
of each itemset, including all
subsets (right).
The first thing you do is giving up on the idea of finding all sub-
sets. You only want to find the frequent ones. Thus you establish a
support threshold: if a subset fails to occur in that many sets, then
you don’t want to see it. This allows you to prune the search space.
If subset A is not frequent, then none of its extensions can be: they
have to contain it so they can be at most as frequent as A is30. Thus,
once you rule out subset A, none of its possible extensions should

<!-- p.597 -->
frequent subgraph mining
597
even be considered, since none can be frequent. This usually allows
to perform much fewer tests than the possible ones, and still return
all frequent subsets.
For instance, in Figure 41.7, the orange circle only occurs once.
If the support threshold is 2, we know we don’t need to check the
red-orange, purple-orange, and red-purple-orange subsets. With one
check, we prevented three.
Figure 41.8: Apriori’s search
space. Each node represents a
subset and bears the colors of
the items it contains. Given that
the orange item is not frequent,
Apriori marks as red the links
it needs not to follow, because
they lead to a subset containing
the infrequent orange item,
which cannot make the support
threshold.
Actually, we prevented many more. Figure 41.8 shows the entire
search space in a dataset with five different items. As you can see,
if we have an item which does not pass the support threshold, the
search space crumbles. Apriori explores this graph and marks all
nodes with an orange item as infrequent, checking only the itemsets
without red connections. This doesn’t even take into account the
other infrequent subsets from Figure 41.7.
Some Rules
75%
60%
100%
66%
Figure 41.9: An example of as-
sociation rule mining. Assume
the frequencies of each itemset
are the ones from Figure 41.7.
We generate rules recording the
relative frequency of observing
two itemsets. Note that these
frequencies are not symmet-
ric! While the green item only
occurs 60% of the times a blue
item occurs, every time green
occurs we also have the blue
item.
As a small aside, note that, once you know the frequencies of all
sets, you can build what we call “association rules”. What you want
to do is to find all rules in the form of: “If a set contains the objects A,
then it is likely to also contain object b”. Figure 41.9 shows a simple
example of the problem we’re trying to solve.
Suppose that, in your data, you see 100 instances of sets containing
objects a1, a2, and a3. And let’s say that, among them, 80 also contain
object b. Then you can say, with 80% confidence, that the following
rule applies: {a1, a2, a3} →b. The {a1, a2, a3} part is the antecedent of

<!-- p.598 -->
598
the atlas for the aspiring network scientist
31 Jun Zhang and F Yu Kai. What’s the
relative risk?: A method of correcting
the odds ratio in cohort studies of
common outcomes. Jama, 280(19):
1690–1691, 1998
32 Bela Balassa. Trade liberalisation and
“revealed” comparative advantage 1. The
manchester school, 33(2):99–123, 1965
33 Jun Huan, Wei Wang, and Jan Prins.
Efficient mining of frequent subgraphs
in the presence of isomorphism. In Third
IEEE International Conference on Data
Mining, pages 549–552. IEEE, 2003
34 Siegfried Nijssen and Joost N Kok.
The gaston tool for frequent subgraph
mining. Electronic Notes in Theoretical
Computer Science, 127(1):77–87, 2005
35 Christian Borgelt and Michael R
Berthold. Mining molecular frag-
ments: Finding relevant substructures
of molecules. In 2002 IEEE Interna-
tional Conference on Data Mining, 2002.
Proceedings., pages 51–58. IEEE, 2002
36 Marc Wörlein, Thorsten Meinl,
Ingrid Fischer, and Michael Philippsen.
A quantitative comparison of the
subgraph miners mofa, gspan, ffsm,
and gaston. In European Conference on
Principles of Data Mining and Knowledge
Discovery, pages 392–403. Springer, 2005
37 Xifeng Yan and Jiawei Han. gspan:
Graph-based substructure pattern min-
ing. In 2002 IEEE International Conference
on Data Mining, 2002. Proceedings., pages
721–724. IEEE, 2002
38 Xifeng Yan and Jiawei Han. Close-
graph: mining closed frequent graph
patterns. In Proceedings of the ninth
ACM SIGKDD international conference
on Knowledge discovery and data mining,
pages 286–295. ACM, 2003
the rule, while b is the consequent.
You can also correct your confidence for chance, if you know b’s
overall frequency in the data, and the size of the dataset. This is
the “lift” measure. Let’s say that, in our example, b appears in 120
sets. Also, our dataset contains a total of 400 sets. The lift of the
rule is the relative frequency (support) of {a1, a2, a3, b} (80/400) over
the product of the support of the antecedent and the consequent
(100/400 × 120/400). This latter quantity gives us the probability of
the antecedent and the consequent to co-appear randomly. Doing
the math: .2/(.25 × .3) = 2.¯6. This means that the rule appears more
than twice as much as we would expect if there was no relationship
between the antecedent and the consequent. A lift lower than one
indicates items appearing less often than they would do at random: a
sign that the rule is unlikely to be interesting.
Lift is one of those Swiss army knives that has been independently
invented in multiple fields. For instance it is also known as Relative
Risk in in statistics31, and Revealed Comparative Advantage in trade
economics32.
When you replace itemsets with motifs, you obtain the GERM
algorithm: that is why I introduced it as graph association rule
mining in the link prediction chapters (Sections 23.6 and 24.2). How
to go from itemsets to network motifs is the topic of the rest of this
section.
From Itemsets to Network Motifs
Transactional graph mining applies all this machinery to graphs.
Rather than looking at simple sets of items, we look at graph pat-
terns: triangles, 4-cliques, bi-cliques... any possible combination of
nodes and edges. So we have a database of many different graphs
and we ask in how many graphs the motif appears. This is our defini-
tion of support, as Figure 41.10 shows.
The big problem is how to enumerate all possible graphs effi-
ciently. We want to avoid trying to count the occurrences of a graph
pattern G′′ if it contains a pattern G′, which we already counted and
found not frequent enough. Since G′′ is an extension of G′, we al-
ready know it cannot be frequent enough: a larger graph can at most
be as frequent as the least frequent of its subgraphs.
There are many ways to do this. An incomplete list of approaches
includes FFSM33, Gaston34, Moss35, etc. You can find relevant lit-
erature for a historic quantitative comparison of these methods36.
Just like for frequent itemset mining, I’ll focus on a specific method,
gSpan37,38, given its historical and didactic relevance.
Graphs are more complex structures than itemsets, so building a

<!-- p.599 -->
frequent subgraph mining
599
Motif
Graph DB
Support
3
3
1
Figure 41.10: For each of the
patterns on the left we check
whether a graph in the database
(on top) contains it (green
checkmark) or not (red cross).
The number of graphs in the
database containing the motifs
is its support.
search space like the one Apriori creates (Figure 41.8) is tricky. If you
cannot explore the search space like Apriori does, it’s even harder
to prune it by avoiding exploring patterns you already know they
are not frequent. gSpan solves the problem by introducing a graph
lexicographic order (which I’m going to dumb down here, the full
details are in the paper).
Start
Start
Start
b
c
d
b
a
a
c
c
b
a
a
b
c
d
b
a
a
c
c
b
a
a
b
c
d
b
a
a
c
c
b
a
a
b
c
d
b
a
a
c
c
b
a
a
Figure 41.11: Three possible
DFS explorations of the graph
on top. Blue arrows show the
DFS exploration and purple
dashed arrows indicate the
backwards edges (pointing to
a node we already explored).
Remember that DFS backtracks
to the last explored node, not
to where the backward edges
points.
Suppose you have a graph, as in Figure 41.11 (top). You can ex-
plore it using a DFS strategy. Actually, you can have many different
DFS paths: you can start from node a, from node b, ..., then you can
move through a different edge any time. We can encode each DFS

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
