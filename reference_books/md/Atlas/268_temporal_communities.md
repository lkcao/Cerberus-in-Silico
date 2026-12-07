# X Communities > Graph Partitions > Temporal Communities

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 501-505. Cite as [Atlas/268_temporal_communities.md p.N].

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

<!-- p.502 -->
502
the atlas for the aspiring network scientist
Merge
Split
Time
Figure 35.10: Two things that
can happen to your commu-
nities in an evolving network:
merging and splitting.
Time
Birth
Death
Figure 35.11: Two things that
can happen to your commu-
nities in an evolving network:
birth and death.
45 John Hopcroft, Omar Khan, Brian
Kulis, and Bart Selman. Tracking
evolving communities in large linked
networks. Proceedings of the National
Academy of Sciences, 101(suppl 1):5249–
5253, 2004
46 Sitaram Asur, Srinivasan
Parthasarathy, and Duygu Ucar. An
event-based framework for charac-
terizing the evolutionary behavior of
interaction graphs. ACM Transactions on
Knowledge Discovery from Data (TKDD),
3(4):16, 2009
47 Gergely Palla, Albert-László Barabási,
and Tamás Vicsek. Quantifying social
group evolution. Nature, 446(7136):664,
2007
shows visual examples of these events.
Note that, as everything else in this chapter, also this description
is cartoonish. What happens in real world networks is way messier.
Communities grow, shrink, split, and merge at the same time. Merges
could also be partial, with communities “stealing” nodes from each
other, resulting in an evolution that is not nearly as neat as the one
I depicted here. Don’t assume that you’re going to be able to say,
unequivocally, something like “community C split in C1 and C2 at
time t”.
How do you detect communities in an evolving graph? One
possible approach could be to define a series of network snapshots,
apply a community discovery algorithm to each of these snapshots,
and then combine the results into a single clustering45,46,47. This is
fine in some scenarios, but is generally not advisable, as it makes the
quiet assumption that snapshots are sort of independent.
It becomes challenging to link the community discovery of each
snapshot to the next. For each community at time t you’re trying
to find the community at time t + 1 that is the most similar to it,

<!-- p.503 -->
graph partitions
503
48 Deepayan Chakrabarti, Ravi Kumar,
and Andrew Tomkins. Evolutionary
clustering. In Proceedings of the 12th
ACM SIGKDD international conference
on Knowledge discovery and data mining,
pages 554–560. ACM, 2006
and say that the most recent community is an evolution of the older
one. A possible similarity criterion would be calculating the Jaccard
coefficient.
A better solution is performing evolutionary clustering48. This
means that we add a second term to whatever criterion we use to
find communities in a snapshot – a procedure sometimes called
“smoothing”. Suppose you’re using Infomap. The aim of the algo-
rithm, as I presented earlier, is to encode random walkers with the
lowest number of bits. Let’s say this is its quality function – which is
known as code length (CL).
In evolutionary clustering you don’t just optimize CL. You have
CL as a term in your more general quality function Q. The other
term in Q is consistency. For simplicity sake, let’s just assume it is
some sort of Jaccard coefficient between the partitions at time t and
the partition at time t −1. To sum up, a very simple evolutionary
clustering evaluates the partition pt at time t as:
Qpt = αCLpt + (1 −α)Jpt,pt−1.
2
3
1
5
4
8
7
6
1 0
1 5
1 4
1 1
1 2
9
1 3
1 6
(a)
7
8
4
2
1
5
1 6
9
3
1 5
1 3
1 2
1 1
1 4
1 0
6
(b)
7
8
4
2
1
5
1 6
9
3
1 5
1 3
1 2
1 1
1 4
1 0
6
(c)
Figure 35.12: (a) The commu-
nity partition of a graph at time
t. (b) A partition of the graph at
time t + 1 exclusively optimizing
the code length, using Infomap.
(c) A partition of the graph at
time t + 1 balancing a good code
length and consistency with the
partition at time t + 1.
Here, α is a parameter you can specify which regulates how much
weight you want to give to your previous partitions. For α = 1 you
have standard clustering, while for α = 0 the new information is
discarded and you only use the partition you found at the previous
time step. Figure 35.12 shows you that maximizing CLpt might yield
significantly different results than maximizing a temporally-aware
Qpt function.
This is only one – the simplest – of the many ways to perform
smoothing, which the other review works I cited describe more
in details. However, all these methods (and the ones that follow)
have something in common: they are all at odds with the classical
definition of community that I gave you earlier. That is because,
at time t + 1, we’re not simply trying to group nodes in the same
community according to the density of their connections. Eventually,
we’re going to end up with a partition with many edges running

<!-- p.504 -->
504
the atlas for the aspiring network scientist
49 Mark Goldberg, Malik Magdon-
Ismail, Srinivas Nambirajan, and James
Thompson. Tracking and predicting
evolution of social communities. In
SocialCom, pages 780–783. IEEE, 2011
50 Matteo Morini, Patrick Flandrin,
Eric Fleury, Tommaso Venturini, and
Pablo Jensen. Revealing evolutions in
dynamical networks. arXiv preprint
arXiv:1707.02114, 2017
51 Zhengzhang Chen, Kevin A Wilson,
Ye Jin, William Hendrix, and Nagiza F
Samatova. Detecting and tracking
community dynamics in evolutionary
networks. In ICDMW, pages 318–327.
IEEE, 2010
52 Yi Wang, Bin Wu, and Xin Pei. Comm-
tracker: A core-based algorithm of
tracking community evolution. In
ADMA, pages 229–240. Springer, 2008b
53 K Miller and Tina Eliassi-Rad. Contin-
uous time group discovery in dynamic
graphs. Technical report, LLNL, 2010
54 Giulio Rossetti, Luca Pappalardo,
Dino Pedreschi, and Fosca Giannotti.
Tiles: an online algorithm for com-
munity discovery in dynamic social
networks. Machine Learning, 106(8):
1213–1241, 2017
55 Yizhou Sun, Jie Tang, Jiawei Han,
Manish Gupta, and Bo Zhao. Commu-
nity evolution detection in dynamic
heterogeneous information networks. In
MLGraphs, pages 137–146. ACM, 2010
56 Lei Tang, Huan Liu, Jianping Zhang,
and Zohreh Nazeri. Community
evolution in dynamic multi-mode
networks. In SIGKDD, pages 677–685.
ACM, 2008
57 Danielle S Bassett, Mason A Porter,
Nicholas F Wymbs, Scott T Grafton,
Jean M Carlson, and Peter J Mucha. Ro-
bust detection of dynamic community
structure in networks. Chaos Journal, 23
(1):013142, 2013
58 Tiago P Peixoto. Inferring the
mesoscale structure of layered, edge-
valued, and time-varying networks.
Physical Review E, 92(4):042807, 2015
59 Marc Tarrés-Deulofeu, Antonia
Godoy-Lorite, Roger Guimera, and
Marta Sales-Pardo. Tensorial and bi-
partite block models for link prediction
in layered networks and temporal net-
works. Physical Review E, 99(3):032307,
2019
between communities, which is against the traditional definition of
community. Together with the ability of SBMs to find disassortative
communities, these are yet more cracks appearing in the classical
community detection assumption of assortative communities.
Smoothing is not necessarily applied to adjacent snapshots: you
can have a longer memory looking at t −2, t −3, and so on49,50. In
alternative approaches, you can skip the smoothing altogether. You
can identify a “core-node” which is the center of the community and
will identify it for all snapshots. You then find communities around
that node51,52.
Other Approaches
Alternatives to evolutionary clustering exist. You could find an
optimal partition only for the very first snapshot of your network.
As you receive a new snapshot, rather that starting from scratch
and then smoothing, you can adapt the old communities to the new
network, whether you do it via global optimization53, or using a
specific set of rules to update the old communities54,55,56.
Another approach consists in defining a dynamic null model: a
null version of your evolving network which has no communities57,
much like a random graph. Then you look at deviations from this ex-
pected null model in the network as the potential sources of dynamic
communities.
You can use SBMs in this case as well – you can use SBMs for
any case, really. SBMs tend to be more principled than evolutionary
clustering approaches, because they model temporal communities
directly58, rather than chasing communities around as your network
evolves. As an example, you could use a tensor representation in
which each slice of the tensor is a snapshot of the network. Since a
tensor is nothing more than a high dimensional matrix, and SBMs
understand matrices, you can make a tensor-SBM59. One nice thing
about the SBM approach is that it allows to estimate from data the
timescale at which the community structure changes – which is
inferred by the coupling between snapshots. This is nice because then
you don’t need to decide yourself the granularity of the temporal
observation. Basing your inferences on data rather than taking a
guess is always a plus!
A final approach is not to consider the different snapshots as
separate, but taking the entire structure of the network as input all at
once, as if it were a single structure. For instance, you can split each
node v into many meta-nodes vt1, vt2, ... connected to each other by
special edges60,61,62,63,64. This is similar to performing multi-layer
community discovery, which we’ll see later.

<!-- p.505 -->
graph partitions
505
60 Jimeng Sun, Christos Faloutsos,
Spiros Papadimitriou, and Philip S Yu.
Graphscope: parameter-free mining of
large time-evolving graphs. In SIGKDD,
pages 687–696. ACM, 2007a
61 Laetitia Gauvin, André Panisson, and
Ciro Cattuto. Detecting the community
structure and activity patterns of
temporal networks: a non-negative
tensor factorization approach. PloS one, 9
(1):e86028, 2014
62 Leto Peel and Aaron Clauset. De-
tecting change points in the large-scale
structure of evolving networks. In
Twenty-Ninth AAAI Conference on Artifi-
cial Intelligence, 2015
63 Amir Ghasemian, Pan Zhang, Aaron
Clauset, Cristopher Moore, and Leto
Peel. Detectability thresholds and
optimal algorithms for community
structure in dynamic networks. Physical
Review X, 6(3):031005, 2016
64 Tiphaine Viard, Matthieu Latapy, and
Clémence Magnien. Computing maxi-
mal cliques in link streams. Theoretical
Computer Science, 609:245–252, 2016
35.5
Local Communities
In some cases, you are not interested in grouping every node into
a community. I’m not just referring to allowing nodes to be part of
no communities – a feature included in many algorithms, regardless
of their guiding principle. Sometimes, you want to find local com-
munities: you’re interested in knowing the communities around a
specific (set of) node(s), regardless of the rest of the network. This
makes sense if the network is very large and some nodes are just too
far to ever influence the results on your specific objectives. Or you
cannot analyze it fully because it would take too much memory. Or it
might take too much time to access the entire network, imposing you
to sample it (see Chapter 29).
This is usually done by exploring the graph one node at a time,
putting nodes into different bins according to their exploration status
– and their community affiliation. For instance, you start from a seed
node v0, which by definition is part of your local community C. All of
its neighbors are part of the unexplored node set U.
(a)
(b)
(c)
(d)
Figure 35.13: The process of
discovering local communities.
Red: nodes in C. Blue: nodes in
U. Green: nodes maximizing
the number of edges in C and
therefore being added to the
community.
You iterate over all members of U, trying to find the one that
would maximize some community quality function. For instance, it
could be simply the number of edges connecting inside C – with ties
broken randomly. We add to C the v1 node with the most edges to
the local community. Then, U is updated with the new neighbors, the
ones v1 has but v0 did not.
We continue until we have reached our limit: we explored the
number of nodes we wanted to test, or we ran out of time, or we
actually explored all nodes in the component to which v0 belongs.
Figure 35.13 shows some steps of the process. As you can see, we
can terminate after we explore a certain set of nodes. At that point,
we detected the local community of node v0, without exploring the
entire network. We did not explore the blue nodes – although we
know they exists – and we’re absolutely clueless about the existence
of the grey nodes.
