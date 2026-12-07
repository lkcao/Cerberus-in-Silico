# X Communities > Graph Partitions > Label Percolation

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 499-501. Cite as [Atlas/267_label_percolation.md p.N].

<!-- p.499 -->
graph partitions
499
00111
1001
0000
10100
00101
10001
10000
10101
101101
1011001
00010
001101
0001100100
00
01
10
11
000
100
100
1101
1100
1101
1110
001
010
1110
1100
000
001
010
1111
1000010001101001010110110110110011001000000010001101000
11001000011100101
Without
72 bits
00110111001001110001010000111110100111011000000010101101
With
56 bits
Figure 35.7: The cost of en-
coding a random walk with
the naive scheme (left) com-
pared with the Infomap scheme
(right). In the Infomap scheme,
I underline in red the com-
munity prefixes, in green the
inter-community jump over-
head, and in blue the node ID
encoding.
Since these methods are based on a fundamentally random pro-
cess – random walks – they tend to be non-deterministic. This means
that running the same algorithm on the same input twice might
return different results.
35.3
Label Percolation
Random walks are running a dynamic process to detect communities,
meaning that we’re performing some sort of event on the network to
uncover the community structure. Another very popular dynamic ap-
proach is having nodes deciding for themselves to which community
they belong by looking at their neighbors’ community assignments.
We use node labels to indicate to which community each node
belongs. We start with a network whose node labels are scattered
randomly. Then each node looks at its neighbors and adopts the
most common labels it sees (if there is a tie, it will choose a random
one among the most popular). As a result, the labels will percolate
through the network until we reach a state in which no more signif-
icant changes can happen. The assumption is that, in a community,
nodes will end up surrounded by nodes with the same label. That is
why this class of solutions is usually know as “label percolation” (or
propagation).
At the beginning, nodes will switch their labels randomly. How-
ever, by chance, some nodes will eventually adopt the same label. If
they are in the same community, all of a sudden this label is the only
one with two nodes in the cluster. It starts becoming the majority
label for many nodes in the cluster, and thus it will be eventually

<!-- p.500 -->
500
the atlas for the aspiring network scientist
(a)
(b)
Figure 35.8: (a) Starting condi-
tion of label propagation algo-
rithm, with labels distributed
randomly in the network. (b)
After some iterations, randomly,
some neighbors will adopt the
same label. The highlighted
pink nodes will take over the
community at the next time
step.
40 Usha Nandini Raghavan, Réka Albert,
and Soundar Kumara. Near linear
time algorithm to detect community
structures in large-scale networks.
Physical review E, 76(3):036106, 2007
41 Gennaro Cordasco and Luisa
Gargano. Community detection
via semi-synchronous label propagation
algorithms. In 2010 IEEE International
Workshop on: Business Applications of
Social Network Analysis (BASNA), pages
1–8. IEEE, 2010
42 Jierui Xie, Boleslaw K Szymanski,
and Xiaoming Liu. Slpa: Uncovering
overlapping communities in social net-
works via a speaker-listener interaction
dynamic process. In 2011 IEEE 11th
International Conference on Data Mining
Workshops, pages 344–349. IEEE, 2011
adopted by everybody, as Figure 35.8 shows.
This approach is fairly straightforward and computationally
simple. In fact, one of the claims to fame of such an algorithm is its
time complexity: it runs linearly in terms on the number of edges in
the network. You just have to iterate over your edge list a few times
before convergence.
The most important dimension along which the many papers
implementing label propagation community detection differ is in the
strategy they employ for the nodes to look around their neighbor-
hood. We can classify them in three classes: asynchronous40 – which
is also the original formulation of the label propagation principle –,
semi-synchronous41, and synchrnous42.
The asynchronous case uses the labels that the nodes had at the
previous iteration. For instance, at the ith iteration a node will decide
which label to adopt by looking at the majority label between its
neighbors at the (i −1)th iteration. If some neighbors have, in the
mean time, updated their label, this information is ignored, and will
be used only at the (i + 1)th iteration.
In the synchronous approach this is not the case: you always use
the most up-to-date information you have. If some of your neighbors
already changed their label, you look the their ith iteration label.
Otherwise, you look at their (i −1)th iteration label. The semi-
synchronous case is, as you might expect, a combination of the
two.
Note that, just like in the random walk case, the label propagation
algorithms are typically non-deterministic. The random choices
nodes make when breaking ties among the most popular labels
around them can lead to differences in the detected communities.

<!-- p.501 -->
graph partitions
501
43 Qing Cai, Lijia Ma, Maoguo Gong,
and Dayong Tian. A survey on network
community detection based on evolu-
tionary computation. IJBIC, 8(2):84–98,
2016
44 Giulio Rossetti and Rémy Cazabet.
Community discovery in dynamic
networks: a survey. ACM Computing
Surveys (CSUR), 51(2):35, 2018
35.4
Temporal Communities
Evolutionary Clustering
So far I’ve framed the community discovery problem as essentially
static. You have a network and you want to divide it into densely
connected groups. However, we saw in Section 7.4 that many of the
graphs we see are views of a specific moment in time. Networks
evolve and you might want to take that information into account.
A couple of good review works43,44 focus on dynamic community
discovery and can help you obtaining a deeper understanding of this
problem. Let’s explore what can happen to your communities over
time.
One possibility is that the community will grow: it will attract new
nodes that were previously unobserved. The other side of the coin is
shrinking: nodes that were part of the community disappear from the
network. Figure 35.9 shows visual examples of these events.
Time
Grow
Shrink
Figure 35.9: Two things that can
happen to your communities in
an evolving network: growing
and shrinking.
Another way for a community to grow is by merging with other
communities. The difference with the previous case is that in the
growth case the added nodes to the community were not previously
observed. In this case they were, and they were classified in a differ-
ent community. “Grow” happens with the addition of nodes, while
“merge” usually happen with the addition of edges. Again, we can
have the opposite case: a community which splits into two or more
new communities, due to the loss of edges (rather than nodes, as
it was the case in the “shrink” scenario). Figure 35.10 shows visual
examples of these events.
Communities can also arise from nothing. This is like “grow”, ex-
cept that none of the nodes forming the community were previously
observed in the network. The converse is community death: every
node which was part of it disappears from the network. Figure 35.11
