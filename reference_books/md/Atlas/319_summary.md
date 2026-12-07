# XI Graph Mining > Frequent Subgraph Mining > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 604-605. Cite as [Atlas/319_summary.md p.N].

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

<!-- p.605 -->
frequent subgraph mining
605
41.7
Exercises
1. Test whether the motifs in http://www.networkatlas.eu/exercises/
41/1/motif1.txt, http://www.networkatlas.eu/exercises/41/
1/motif2.txt, http://www.networkatlas.eu/exercises/41/1/
motif3.txt, and http://www.networkatlas.eu/exercises/41/1/
motif4.txt appear in the network at http://www.networkatlas.
eu/exercises/41/1/data.txt.
2. How many times do the motifs from the previous question ap-
pear in the network? http://www.networkatlas.eu/exercises/
41/1/motif2.txt is included in http://www.networkatlas.eu/
exercises/41/1/motif3.txt: is the latter less frequent the former
as we would require in an anti-monotonic counting function?
3. Suppose you define a new type of clustering coefficient that is
closing http://www.networkatlas.eu/exercises/41/1/motif3.
txt with http://www.networkatlas.eu/exercises/41/1/motif4.
txt. What would be the value of this special clustering coefficient
in the network?
