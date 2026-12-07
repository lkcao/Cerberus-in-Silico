# XII Holistic Network Analysis > Node Vector Distance > Statistics on a Network Space

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 693-695. Cite as [Atlas/364_statistics_on_a_network_space.md p.N].

<!-- p.693 -->
node vector distance
693
51 Aamir Anis, Akshay Gadde, and
Antonio Ortega. Towards a sampling
theorem for signals on arbitrary graphs.
In Acoustics, Speech and Signal Processing
(ICASSP), 2014 IEEE International
Conference on, pages 3864–3868. IEEE,
2014
52 Sunil K Narang, Akshay Gadde,
Eduard Sanou, and Antonio Ortega.
Localized iterative methods for interpo-
lation in graph structured data. In Global
Conference on Signal and Information
Processing (GlobalSIP), 2013 IEEE, pages
491–494. IEEE, 2013
53 Yu-Xiang Wang, James Sharpnack,
Alex Smola, and Ryan J Tibshirani.
Trend filtering on graphs. Journal of
Machine Learning Research, 17(105):1–41,
2016b
54 Karel Devriendt, Samuel Martin-
Gutierrez, and Renaud Lambiotte.
Variance and covariance of distributions
on graphs. SIAM Review, 64(2):343–359,
2022
47.5
Statistics on a Network Space
While reading this chapter, you might have been wondering some-
thing. If we have defined an analogue to the Euclidean distance when
the network represents the space in which our observations live,
can we do the same thing for other statistical measures? The answer
turns out to be yes. I know of two works in this direction. One rede-
fines the concept of variance for node vectors, while the other works
with a generalization of normalized co-variance – also known as the
Pearson linear correlation.
Network Variance
We introduced the concept of variance all the way back in Section 3.1.
We said it quantifies how much we expect any random observation to
differ from the average (squared). One way to write this formula is54:
var(x) = 1
2 ∑
u,v
xuxvd2
uv,
assuming u and v are all possible pairs of observations in our
distribution x – and so xu is the value of x for observation u. Here,
duv is the Euclidean distance between observations u and v. But what
if u and v are nodes in a graph G? Then their distance should not be
the Euclidean distance, but a graph distance. So, if for duv we take a
graph distance, we have just defined a notion of network variance.
Luckily, it is very easy to define a graph distance: duv could simply
be the shortest path between u and v. A better option, though, is
to use the effective resistance between the two nodes (Section 11.4).
This is because the effective resistance is a proper metric and it uses
random walks rather than shortest paths. The latter is desirable,
because it makes effective resistance less sensitive to small changes
in the structure – such as the addition or the removal of an edge –
which can dramatically change the shortest path distance.
(a) var(x) = 2.92
(b) var(x) = 0.08
Figure 47.12: Two different
attributes on the same network.
The darker the node, the higher
the value on that node for a
given attribute.
Figure 47.12 shows an example, which should help you have a
visual understanding of what it means to calculate a network vari-
ance. We have the same graph, but two different variables defined
on its nodes. Intuitively, the variable I show in Figure 47.12(a) has

<!-- p.694 -->
694
the atlas for the aspiring network scientist
55 Michele Coscia. Pearson correlations
on complex networks. Journal of Complex
Networks, 9(6):cnab036, 2021
56 Michele Coscia and Karel Devriendt.
Pearson correlations on networks: Corri-
gendum. arXiv preprint arXiv:2402.09489,
2024
a high variance, because it is scattered around the periphery of the
graph. On the other hand, the variable I show in Figure 47.12(b) has
a low variance, because it clusters in a small subpart of the graph.
The network variance estimated via effective resistance confirms this
intuition, giving a high value for Figure 47.12(a) and a low one for
Figure 47.12(b) – which I report in the subcaptions.
Network Correlation
We can use a similar trick to extend the familiar Pearson correlation
coefficient (Section 3.4) to variables defined on a network55. Let’s
suppose that we have two vectors, x and y, each assigning a value to
a node in the graph G. Each node v in G contributes something to the
Pearson correlation, and that something is the relation between its
corresponding values xv and yv. If, across all vs, every time we have
a high xv value we also have a high yv value, and vice versa, then the
Pearson correlation is positive and high.
But, wait, if we are in a graph G, why should we only weigh v’s
values to determine the correlation coefficient? The basic assumption
that is at the basis of literally everything in network science is that
the network structure influences the behavior of the nodes – and vice
versa. With this assumption we must conclude that v’s neighbors
influence the xv value, and therefore they should play a role in the
correlation.
(a)
(b)
(c)
(d)
Figure 47.13: Four different
node vectors on the same
network. The node’s color rep-
resents the value in x, from
dark red (high) to bright yellow
(low). (a) A node vector v. (b) A
node vector with a positive net-
work correlation with v. (c) A
node vector with no correlation
with v. (d) A node vector with
an anti-correlation with v.
Figure 47.13 gives you a visual understanding of what a network
correlation means for a node vector. For a given node vector v in Fig-
ure 47.13(a), I show you node vectors with positive (Figure 47.13(b)),
no (Figure 47.13(c)), and negative (Figure 47.13(d)) network correla-
tions.
The neighbors’ role should be inversely proportional to their dis-
tance from v: farther nodes exert a weaker influence – indirectly
through their neighbors, and neighbors of neighbors and so on. This
distance is usually estimated via – again – the effective resistance ma-
trix as it was the case for network variance. In this case one should
not use the shortest path lengths, because they are not a proper
metric on a network and they could lead to mathematical errors56.

<!-- p.695 -->
node vector distance
695
47.6
Summary
1. The node vector distance problem is the quest for finding a way
to estimate a network distance between two vectors describing
the degree of occupancy of the nodes in the network. If at time t
I occupy nodes 1, 2, and at time t + 1 I occupy nodes 3, 4, 5, how
much did I move in the network?
2. The Euclidean distance can be used to estimate distances between
vectors in a homogeneous space. Thus, a family of solution focuses
on “warping” the space so that it is described by the topology of
the network. At that point, you can use the Euclidean distance on
such a warped space.
3. Another family of solutions uses shortest paths: you calculate all
shortest paths between all nodes of origin and destination, and
you aggregate the results somehow. Alternatively, you can try to
find only those shortest paths minimizing the resulting distance.
4. You can add several constraints to the optimized shortest path
strategy. For instance, you could model a real infrastructure net-
work: nodes and edges have finite capacity.
5. Finally, you can use signal cleaning techniques. You can see
your network as describing sets of sensors that return correlated
results. Thus, two “signals” are far apart if they are reported by
uncorrelated sensors, which are not connected to each other.
6. You are not limited to calculating distances between node vectors.
One can also extend the basic concepts of variance and correlation
to the case in which the vector lives in the complex space defined
by a graph.
47.7
Exercises
1. Calculate the distance between the node vectors in http://www.
networkatlas.eu/exercises/47/1/vector1.txt and http://
www.networkatlas.eu/exercises/47/1/vector2.txt over the
network in http://www.networkatlas.eu/exercises/47/1/data.
txt, using the Laplacian approach. The vector files have two
columns: the first column is the id of the node, the second column
is the corresponding value in the vector. Normalize the vectors so
that they both sum to one.
2. Calculate the distance using the same data as the previous ques-
tion, this time with the average linkage shortest path approach.
Normalize the vectors so that they both sum to one.
