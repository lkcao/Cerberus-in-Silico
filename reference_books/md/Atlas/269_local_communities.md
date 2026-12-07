# X Communities > Graph Partitions > Local Communities

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 505-506. Cite as [Atlas/269_local_communities.md p.N].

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

<!-- p.506 -->
506
the atlas for the aspiring network scientist
65 Aaron Clauset. Finding local com-
munity structure in networks. Physical
review E, 72(2):026132, 2005
66 James P Bagrow. Evaluating local
community methods in networks.
Journal of Statistical Mechanics: Theory
and Experiment, 2008(05):P05001, 2008
67 Feng Luo, James Z Wang, and Eric
Promislow. Exploring local community
structures in large networks. Web
Intelligence and Agent Systems: An
International Journal, 6(4):387–400, 2008
68 Symeon Papadopoulos, Andre Skusa,
Athena Vakali, Yiannis Kompatsiaris,
and Nadine Wagner. Bridge bounding: A
local approach for efficient community
discovery in complex networks. arXiv
preprint arXiv:0902.0871, 2009
69 Lucas GS Jeub, Prakash Balachandran,
Mason A Porter, Peter J Mucha, and
Michael W Mahoney. Think locally, act
locally: Detection of small, medium-
sized, and large communities in large
networks. Physical Review E, 91(1):012821,
2015
70 Pasquale De Meo, Emilio Ferrara,
Giacomo Fiumara, and Alessandro
Provetti. Mixing local and global
information for community detection in
large networks. Journal of Computer and
System Sciences, 80(1):72–87, 2014
71 Alexander Strehl and Joydeep Ghosh.
Cluster ensembles—a knowledge reuse
framework for combining multiple
partitions. Journal of machine learning
research, 3(Dec):583–617, 2002
72 Andrea Lancichinetti and Santo
Fortunato. Consensus clustering in
complex networks. Scientific reports, 2:
336, 2012
The algorithm I just described is one65 of the many possible66,67,68.
All these algorithms are variations of this exploration approach.
More alternatives have been proposed, for instance using random
walks like Infomap to explore the network69,70. You can explore the
literature more in depth using one of the survey papers I cited at the
beginning of the chapter.
35.6
Using Clustering Algorithms
I barely started scratching the complex landscape of different ap-
proaches to community discovery. We’re going to have time in the
next chapters to explore even more variations. However, a ques-
tion might have already dawned on you. If there are such different
approaches to detecting communities, how do I find the one that works for
me? And, how do I maximize my chances of finding high quality communi-
ties? As you might expect, the answers to these questions are difficult
and often tend to be subjective.
Let’s start from the second one: designing a strategy to ensure you
find close-to-optimal communities. In machine learning, we discov-
ered a surprising lesson. If you want to improve accuracy, designing
the most sophisticated method in the world usually helps only up
to a certain point. Having many simple methods and averaging the
results could potentially yield better results.
This observation is at the basis of what we know as “consensus
clustering” (or ensemble clustering)71. This strategy has been applied
to detecting communities72 in the way you’d expect. Take a network,
run many community discovery algorithms on it, average the results.
Figure 35.14 shows an example of the procedure. Note how none of
the methods (Figure 35.14(a-c)) found the best communities, which
is their consensus: Figure 35.14(d). Note also how the third method
finds rather absurd and long stretched sub-optimal communities.
However, its evident blunders are easily overruled by the consensus
between the other two methods, and its tiebreaker improves the
overall partition.
This is a fine strategy, but you should not apply it blindly. You
have to make sure the ensemble of community detection algorithms
you’re considering is internally consistent. In particular, the methods
should have a coherent and compatible definition of what a commu-
nity is. Limiting ourselves to the small perspective on the problem
from this chapter – ignoring all that is coming next – combining a dy-
namic community discovery with a static local community discovery
will probably not help.
Even mashing together superficially similar algorithms might
result in disaster. For instance, the flow-based communities Infomap
