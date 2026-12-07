# XI Graph Mining > Frequent Subgraph Mining > Network Motifs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 589-591. Cite as [Atlas/315_network_motifs.md p.N].

<!-- p.589 -->
frequent subgraph mining
589
Figure 41.1, we give the nodes’ degree and betweenness centrality
to a simple logistic regression model. The model can figure out that
blue nodes have high centrality but low degree, so that unclassified
node we have in grey is probably blue. This is how Rolx worked,
all the way back in Section 15.1 – but here we take a more general
approach than simply inferring node structural roles.
?
?
96%
4%
Logistic
Regression
Data
Model
Figure 41.1: An example of
classical machine learning
on graphs. The node colors
represent the node’s classes.
We can shift the perspective from learning something about the
nodes to learning something about the network in its entirety. The
same approach of computing statistics for a classifier can be used
here as well, for instance to estimate the similarity between two
networks (Section 48.1). You can use the degree distribution, the
global clustering coefficient, etc. You can also use a “bag of nodes”
approach, in which a network is described by the list of individual
properties of its nodes. Finally, and more relevantly for this chapter,
you can enumerate all subgraph motifs and their relative occurrences
to compare two networks, boiling down a complex network to the
counts of its substructures.
41.2
Network Motifs
Our experience with modeling real world networks tells us that they
are not random: they are an expression of complex dynamics shaping
their topology. Networks will tend to have overexpressed connection
patterns. Nodes and edges will form different shapes much more
– or less – often than what you’d expect if the connections were
random. For instance, the clustering coefficient analysis tells us that
you’re going to find more triangles than expected given the number
of nodes or edges.

<!-- p.590 -->
590
the atlas for the aspiring network scientist
2 Ron Milo, Shai Shen-Orr, Shalev
Itzkovitz, Nadav Kashtan, Dmitri
Chklovskii, and Uri Alon. Network
motifs: simple building blocks of
complex networks. Science, 298(5594):
824–827, 2002
3 Shai S Shen-Orr, Ron Milo, Shmoolik
Mangan, and Uri Alon. Network
motifs in the transcriptional regulation
network of escherichia coli. Nature
genetics, 31(1):64, 2002
4 Uri Alon. Network motifs: theory and
experimental approaches. Nature Reviews
Genetics, 8(6):450, 2007
5 Jukka-Pekka Onnela, Jari Saramäki,
János Kertész, and Kimmo Kaski.
Intensity and coherence of motifs in
weighted complex networks. Physical
Review E, 71(6):065103, 2005
6 Alex Arenas, Alberto Fernandez,
Santo Fortunato, and Sergio Gomez.
Motif-based communities in complex
networks. Physics A, 41(22):224001, 2008a
7 Lauri Kovanen, Márton Karsai, Kimmo
Kaski, János Kertész, and Jari Saramäki.
Temporal motifs in time-dependent
networks. Journal of Statistical Mechanics:
Theory and Experiment, (11):P11005, 2011
8 Ashwin Paranjape, Austin R Benson,
and Jure Leskovec. Motifs in temporal
networks. In WSDM, pages 601–610.
ACM, 2017
9 Federico Battiston, Vincenzo Nicosia,
Mario Chavez, and Vito Latora. Multi-
layer motif analysis of brain networks.
Chaos, 27(4):047404, 2017
10 Manlio De Domenico, Vincenzo
Nicosia, Alexandre Arenas, and Vito La-
tora. Structural reducibility of multilayer
networks. Nature communications, 6:6864,
2015b
11 Ali Pinar, C Seshadhri, and
Vaidyanathan Vishal. Escape: Effi-
ciently counting all 5-vertex subgraphs.
In WWW, pages 1431–1440, 2017
Frequent subgraph mining is the branch of network science that
attempts to find these overexpressed patterns, when they are more
complex than a simple triangle. Want to know whether a square
with a dangling edge appears more often than chance? You have to
perform subgraph mining! In frequent subgraph mining we have a
wealth of techniques to systematically and efficiently enumerate all
possible subgraphs and finding the ones that occur more often in
your networks.
We start by defining the building blocks of complex networks.
These are network motifs2,3,4,5. A network motif is a subgraph of
your original network with a given topology. A triangle is a motif, a
square is a motif, the five nodes with the connection pattern in Figure
41.2(c) is a motif.
Generally, one wants to know which motifs are relevant for a
network and which ones aren’t. So the standard technique is to
follow a relatively simple procedure. First, you count how many
times each motif appears in your network. Second, you define a null
model of your network, keeping its relevant properties fixed – maybe
just the degree distribution. Third, you count the expected number
of occurrences of the motifs in the null model. Finally, you compare
with your observation, so that you can build an idea of the statistical
significance of the motif.
We use network motifs for many different applications. For in-
stance, and I won’t get tired of bringing this up, we use them for
community discovery6. Of course nobody forces you to have exclu-
sively the simple motifs I depict in Figure 41.2. One can extend the
concept of network motifs to encompass temporal networks7,8 – so
time-evolving motifs –, and multilayer networks9,10.
You might have noticed that the examples I show in Figure 41.2
are all very small. They include only a handful of nodes and edges.
There’s a reason for that. Finding motifs in a large network is a hard
problem. There are clever techniques to enumerate specific small
motifs which are reasonably fast11,12. However, in general, one has to
solve the scary graph isomorphism problem, which is the topic of the
next section.
(a)
(b)
(c)
Figure 41.2: Three examples of
motifs in complex networks.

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
