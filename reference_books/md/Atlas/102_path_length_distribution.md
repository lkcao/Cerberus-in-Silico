# IV Centrality > Shortest Paths > Path Length Distribution

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 198-201. Cite as [Atlas/102_path_length_distribution.md p.N].

<!-- p.198 -->
198
the atlas for the aspiring network scientist
13.3
Path Length Distribution
Just like with the degree, knowing the length distribution of all
shortest paths in the network conveys a lot of information about its
connectivity. A tight distribution with little deviation implies that all
nodes are more or less at the same distance from the average node in
the network. A spread out distribution implies that some nodes are
in a far out periphery and others are deeply embedded in a core.
Path Length
# Paths
Figure 13.9: The path length
distribution (left) of a graph
(right). Each bar counts the
number of shortest paths of
length one, two and three,
which is the maximum length
in the network.
To generate a path length distribution you perform the same
operation you used to get the degree distribution: you have the path
length on the x axis and the number of paths of a given length on
the y axis. See Figure 13.9 for an example. I’m not going to go on
a tangent on log-log spaces and power laws like last time because
usually path lengths distribute quasi-normally: you’ll find a lot of
classical bell shapes.
Some values in the distribution are fixed. For instance, the number
of paths of length one is twice the number of edges, because each
edge is used for two paths of length one (u →v, and v →u). It goes
without saying that things are different in directed networks. The
number of total shortest paths is |V|(|V| −1), because each origin
has to reach each destination, minus one because we don’t count the
paths of length zero, from the origin to the origin.
Diameter
The rightmost column of the histogram in Figure 13.9 is important.
It records the number of shortest paths of maximum length. These
are the “longest shortest paths”. Since this is an important concept,
such a long mouthful name won’t do. We’re busy people and we
got places to be. So we use a different name for them or, to be more
precise, to their length. We call it the diameter of the network.
Why do we care about the diameter? Because that’s the worst case

<!-- p.199 -->
shortest paths
199
for reachability in the network. The diameter is the measure of the
maximum possible separation between two nodes. A long diameter
means that the problem of finding a shortest path for some pairs of
nodes might be too hard because there are too many hypothetical
paths and splits to consider. With a small diameter, everybody is
reachable in one or two hops. With a large diameter, a full traversal
of the graph might be impossible, especially if we only have local
information about our neighborhood.
Let’s go over a few values of diameter, just to get a grasp of the
concept:
• Diameter = 1 →You know everyone;
• Diameter = 2 →Your friends know everyone;
• Diameter = 3 →Your friends know someone who knows every-
one;
• ...
It’s now easy to see that a network with diameter equal to three
is easy to navigate. As the diameter grows, the number of people to
rely on for a full traversal starts becoming unwieldy.
If your network has multiple connected components (Section 10.4),
we have a convention. Nodes in different components are unreach-
able, and thus we say that their shortest path length is infinite. Thus,
a network with more than one connected component has an infinite
diameter. Usually, in these cases, what you want to look at is the
diameter of the giant connected component.
Average
The diameter is the worst case scenario: it finds the two nodes that
are the most far apart in the network. In general, we want to know
the typical case for nodes in the network. What we calculate, then, is
not the longest shortest path, but the typical path length, which is the
average of all shortest path lengths. This is the expected length of the
shortest path between two nodes picked at random in the network.
If Puv is the path to go from u to v and |Puv| is its length, then the
average path length of the network is APL =
∑
u,v∈V
|Puv|
|V|(|V| −1). Figure
13.10 shows that, even in a tiny graph, the diameter and the APL
can take different values, with the former being more than twice the
length of the latter.
With APL, we can fix the origin node. For instance, in a social
network, you can calculate your average separation from the world.

<!-- p.200 -->
200
the atlas for the aspiring network scientist
Diameter = 3
APL ~ 1.4
Figure 13.10: The diameter and
the APL in a graph can be quite
different.
Average Degree of Separation
FB Users (M)
25
50
75
100
125
2.5
2.7
2.9
3.1
3.3
3.5
3.7
3.9
4.1
4.3
4.5
4.7
Mean = 3.57
Figure 13.11: The path length
distribution for Facebook in
2012.
15 Sergey Edunov, Carlos Diuk, Is-
mail Onur Filiz, Smriti Bhagat, and
Moira Burke. Three and a half degrees
of separation. Research at Facebook, 2016
16 Mark EJ Newman. The structure and
function of complex networks. SIAM
review, 45(2):167–256, 2003b
17 Jure Leskovec, Jon Kleinberg, and
Christos Faloutsos. Graphs over
time: densification laws, shrinking
diameters and possible explanations. In
Proceedings of the eleventh ACM SIGKDD
international conference on Knowledge
discovery in data mining, pages 177–187.
ACM, 2005a
18 Jure Leskovec, Jon Kleinberg, and
Christos Faloutsos. Graph evolution:
Densification and shrinking diame-
ters. ACM Transactions on Knowledge
Discovery from Data (TKDD), 1(1):2,
2007b
19 Stanley Milgram. The small world
problem. Psychology today, 2(1):60–67,
1967
This would be an APLv, the average path length for all paths starting
at v. Then you can generate the distribution of all lengths for all
origins. How does this APLv distribution look like for a real world
network? One of the most famous examples I know comes from
Facebook15. I show it in Figure 13.11. The remarkable thing is how
ridiculously short the paths are even in such a gigantic network.
This is in line with classical results of network science, showing
that the diameter and APL typically grow sublinearly in terms of
number of nodes in the network16. In other words, there are dimin-
ishing returns to path lengths: each additional person contributes
less and less to the growth of the system in terms of reachability. In
fact, some researchers have found that adding people might even
shrink the diameter17,18: as people join a social network, they create
shortcuts and new paths that bring close together people that were
previously far apart.
The most notorious enunciation of the surprising small average
path length in large networks is the famous “six degrees of sepa-
ration”. This concept says that, on average, you’re six handshakes
away from meeting any person in the world, being a fisherman in
Cambodia or an executive in Zimbabwe. People used this concept to
describe the famous – failed – Milgram experiment.
In 1967, Milgram published a paper19 detailing the travels of a

<!-- p.201 -->
shortest paths
201
20 Lars Backstrom, Paolo Boldi, Marco
Rosa, Johan Ugander, and Sebastiano
Vigna. Four degrees of separation. In
Proceedings of the 4th Annual ACM Web
Science Conference, pages 33–42. ACM,
2012
series of envelopes. He handed a destination address to people in
the Midwest of the United States. The destination was in Boston,
Massachusetts. The idea was that each recipient needed to attempt
to have the letter reach its final destination. However, they could
not mail it directly: they needed to hand it over to a person they
knew on a first name basis. So they needed to figure out who in
their acquaintances was most likely to know somebody (who knew
somebody, who knew somebody, ...) in Massachusetts. Each handler
of the envelope would have to write their name on it. When the
envelope reached the destination, counting the names in it would
give an approximation of the degrees of separation between the
origin and destination individuals.
The number turned out to be 5.5 on average, which gave fuel to
the “six degrees of separation” urban legend. However, the experi-
ment was arguably a failure given that, of the more than 400 letters
sent, less than a hundred actually arrived at the destination. The
problem is that obviously there is no way to account for the fact that
a letter might not successfully reach its target because some people
in the chain were unreliable, rather than unconnected with the desti-
nation. Fascinating as it is, this theory might be wrong because the
degrees of separation could be lower than six: people have proposed
four20, as we see in Facebook (Figure 13.11).
Diameter and average path length are only the two most famous
and most used measures derived from the shortest path length
distribution. There is a collection of other measures you might find
in network science papers and books. Two other examples are the
eccentricity of a node and the radius of a network. You can think of
the eccentricity as a node-level diameter. It is the longest shortest
path leading from node u to the farthest possible node v in the
network. Thus, by definition the diameter is equal to the highest
eccentricity among the nodes of the network. The radius of a network
is, conversely, equal to the smallest eccentricity in the network.
13.4
Spanning Trees & Other Filtered Graphs
I conclude this chapter with a look at spanning trees and other
ways to filter down a graph. These methods are usually deployed to
reduce a network to its minimum terms and finding its fundamental
structure in a way that is parsable by humans. They are also at the
basis of some network backboning techniques (Chapter 27).
A spanning tree of an undirected graph is a subgraph that: (i) is
a tree (see Section 10.2), and (ii) it includes all of the vertices of the
graph. In practice, it is that subgraph that can connect all nodes of
the graph with the minimum number of edges, and no cycles.
