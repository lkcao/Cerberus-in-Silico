# X Communities > Graph Partitions > Random Walks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 496-499. Cite as [Atlas/266_random_walks.md p.N].

<!-- p.496 -->
496
the atlas for the aspiring network scientist
27 Ulrike Von Luxburg. A tutorial
on spectral clustering. Statistics and
computing, 17(4):395–416, 2007
28 Mark EJ Newman. Finding commu-
nity structure in networks using the
eigenvectors of matrices. Physical review
E, 74(3):036104, 2006a
Many community detection methods use different approaches, and
some can be shown as equivalent to SBMs. One such key algorithm is
modularity maximization. However, since this is closely related with
evaluating the quality of a partition, I’m going to defer presenting
modularity maximization methods to Section 36.1.
Another approach uses the spectrum of the graph27,28. Well-
separated communities will show large gaps in the eigenvalues. The
eigenvectors are simply a coordinate system that you can use to
place nodes in a multidimensional space and then use a standard
clustering algorithm to find communities, such as k-means. I already
covered the main concepts for this approach in Section 11.5, so I
won’t go into details here. Hereafter, we explore alternatives to the
problem of discovering communities.
35.2
Random Walks
A common approach for detecting communities looks at network
processes. Random walks (Chapter 11) are a popular choice. These
walks tell us a lot about the community structure of the network.
Consider the example in Figure 35.1(a). In the network, there are
eight “border nodes” with a connection to a different community, out
of 36 nodes. And only one edge out of nine they have points outside
the community. So we know that the probability for a random walker
to get out of the community it is visiting is very low.
Figure 35.4: A random walk
in a network with communi-
ties. The node color indicates
to which community a node
belongs. The arrows show each
step of the random walker. The
orange arrows are transitions
between nodes in the same
community. The brown arrow
is a transition between nodes in
different communities.
Appearing together in a random walk is a strong indication that
two nodes are in the same community. Figure 35.4 shows why. When
we perform our random walk, only one step out of the 13 we took
crossed communities. Let’s do some napkin math. The probability of
being a “border node” is 8/36 = 0.¯2. The probability of picking the
one edge going outside of the community if you are in a border node
is 1/9 = 0.¯1, because the node has degree nine and only one edge

<!-- p.497 -->
graph partitions
497
29 Stijn Dongen. A cluster algorithm for
graphs. 2000
30 Pascal Pons and Matthieu Latapy.
Computing communities in large
networks using random walks. J. Graph
Algorithms Appl., 10(2):191–218, 2006
31 Vinko Zlati´c, Andrea Gabrielli, and
Guido Caldarelli. Topologically biased
random walk and community finding
in networks. Physical Review E, 82(6):
066109, 2010
32 Venu Satuluri and Srinivasan
Parthasarathy. Scalable graph clustering
using stochastic flows: applications
to community discovery. In SIGKDD
conference, pages 737–746. ACM, 2009
33 E Weinan, Tiejun Li, and Eric Vanden-
Eijnden. Optimal partition and effective
dynamics of complex networks. PNAS,
105(23):7907–7912, 2008
34 Martin Rosvall and Carl T Bergstrom.
Maps of random walks on complex
networks reveal community structure.
PNAS, 105(4):1118–1123, 2008
35 Ludvig Bohlin, Daniel Edler, Andrea
Lancichinetti, and Martin Rosvall.
Community detection and visualization
of networks with the map equation
framework. In Measuring Scholarly
Impact, pages 3–34. Springer, 2014
going out. So the probability of transitioning between communities
in a random walk is (8/36) × (1/9) ∼0.025. Pretty low!
The guiding principle of detecting communities with random
walks is that a random walk is likely to be trapped inside a commu-
nity and to keep visiting nodes belonging to the same community.
This has been exploited in a number of different ways29,30,31,32,33.
These are only a few examples of the many papers using this ap-
proach – you’re going to hear this excuse from me a lot, to save
myself from citing literally everything and making this a book about
community discovery.
The most known and best performing of these approaches is usu-
ally considered the map equation approach, or Infomap34,35. The
map equation is what you use to encode the random walk informa-
tion with the minimum possible number of bits – i.e. minimizing the
“code length”. Suppose that you give each node a binary ID. Since
we have 36 nodes, we need around 5 bits, but we can save a little if
we give shorter codes to central nodes (they are going to be visited
more often). Then the cost of describing the random walk is simply
the length of the code of the node multiplied by the number of times
we’re going to see it in a random walk, which is given by the station-
ary distribution (Section 11.1). In the example from Figure 35.5, the
orange walk is fully described by the bits in the figure: the node id
sequence.
110011
1001
1001101101110011
101101
Figure 35.5: A binary node ID
schema you’d use to encode
a random walk. Each colored
arrow points to the ID of the
three nodes involved in the
orange walk.
Infomap saves bits by using community prefixes. Nodes in the
same community get the same prefix. So now we need fewer bits to
uniquely refer to each node, because we can prepend the community
code the first time and then omit it as long as we are in the same
community. Since a community contains, in this case, 9 nodes instead

<!-- p.498 -->
498
the atlas for the aspiring network scientist
36 http://www.mapequation.org/apps/
MapDemo.html
37 Michael T Schaub, Renaud Lambiotte,
and Mauricio Barahona. Encoding
dynamics for multiscale community
detection: Markov time sweeping for
the map equation. Physical Review E, 86
(2):026112, 2012b
38 Martin Rosvall, Alcides V Esquivel,
Andrea Lancichinetti, Jevin D West, and
Renaud Lambiotte. Memory in network
flows and its effects on spreading
dynamics and community detection.
Nature communications, 5:4630, 2014
39 Laura M Smith, Linhong Zhu,
Kristina Lerman, and Allon G Per-
cus. Partitioning networks with node
attributes by compressing information
flow. ACM Transactions on Knowledge
Discovery from Data (TKDD), 11(2):15,
2016
of 36, we can use shorter codes. We need to add an extra code that
allows us to know we’re jumping out of a community. This is an
overhead, but the assumption here is that a random walker will
spend most of its time in the community, so this community prefix
and jump overhead is rarely used. Figure 35.6 shows this re-labeling
process.
00
01
10
11
1001
101101
110011
100
101
1100
01 1100 101 100 1111
Prefix
Node IDs in the walk Jumping out
Rarely used!
Figure 35.6: The large two-digit
codes are the IDs of the com-
munities. Each node gets a
new shorter ID, given that IDs
need to be community-unique,
rather than network-unique.
Now the random walk uses
the prefix (in red) to indicate in
which community it is, then the
new shorter node IDs (in blue)
and finally adds an extra ID to
indicate it’s jumping out of a
community (in green).
If the partition is good, we can compress the random walk in-
formation by a lot. Consider the example in Figure 35.7. Without
communities we have no overhead, but we need to fully encode our
36 nodes. The path in orange is simply the sequence of node IDs and
can be stored in 72 bits. If we have community partitions, we add
the community prefixes and the jump overhead (for the community
jump in brown), but the node IDs are shorter. The encoding of the
same walk is 56 bits, and we can see that the overhead parts are tiny
compared with the rest.
If my explanation still makes little sense, you can try out an in-
teractive system showing all the mechanics of the map equation
approach36. Infomap has been adapted to numerous scenarios. Many
involve hierarchical, mutlilayer and overlapping community detec-
tion, which we will explore in later chapters. Other modifications
include adding some “memory” to the random walkers37,38 – effec-
tively using higher order networks (Chapter 34).
This means that the walker is not randomly selecting destinations
any more, but it follows a certain logic. Consider a network of flight
travelers. If you fly from New York to Los Angeles, your next leg trip
isn’t random. You’re much more likely, for instance, to come back to
New York, since you were in LA just for a vacation or visiting family.
Some approaches do not use vanilla random walks, but also
consider the information encoded in node attributes in the map
equation39.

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
