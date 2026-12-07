# X Communities > Graph Partitions > Using Clustering Algorithms

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 506-508. Cite as [Atlas/270_using_clustering_algorithms.md p.N].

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

<!-- p.507 -->
graph partitions
507
(a) Method #1
(b) Method #2
(c) Method #3
(d) Consensus
Figure 35.14: An example of
consensus clustering. Node
color represents the commu-
nity. (a-c) The results of three
independent methods. (d) Their
majority vote.
73 Michele Coscia. Discovering com-
munities of community discovery. In
Proceedings of the 2019 IEEE/ACM Inter-
national Conference on Advances in Social
Networks Analysis and Mining, pages 1–8,
2019
returns aren’t extremely compatible with the density optimization
algorithms we’ll see in the next chapter, even if the community
definitions on which they are based don’t look too dissimilar.
So, how do you go about choosing which algorithms to include
in your ensemble? In a paper of mine73, I explore the relationship
between around 70 algorithms, comparing how similar their result-
ing partitions are. This results in an algorithm similarity network,
which has distinct communities: groups of algorithms returning po-
tentially interchangeable results that are significantly different from
algorithms in a different group.
Figure 35.15 shows the result. Note that, in there, I label each
algorithm with a tag. Chapter 53 contains a map from the tag to a
resource where to recover the specific algorithm.
Now what? Well, we could... aehm... detect... communities... on
this – I love being meta. These communities of community discovery
can drive you in choosing your ensemble set. To find them, I use a
version of Infomap allowing nodes to be part of multiple commu-
nities. This is the so-called overlapping community discovery, the
topic of Chapter 38. Most algorithms allowing overlapping commu-
nities are in the red community in the figure – along with the local
clustering approach I presented in Section 35.5.
The blue community contains Infomap and the label propagation
approaches I explained earlier (Sections 35.2 and 35.3). This shows
the close relationship between the two. The purple community
includes methods departing from the classical “internal density”
definition, to use a “neighbor similarity” approach. These will be
covered in detail in Section 39.4.
A very popular approach is using a quality measure to evalu-
ate how good a partition is, and then finding a smart strategy to
optimize it. Most methods applying this strategy are in the green
community, which is the one we’re exploring in the next chapter.
Before moving to it, let me highlight an important lesson that
we learn from this algorithm similarity network. Its communities

<!-- p.508 -->
508
the atlas for the aspiring network scientist
slpa
graclus2stage
walktrap
fuzzyclust
lwplocal
infomap-overlap
rmclinfomap
savi
mlrmcl
mcl
bagrowlocal
ilcd
clausetlocal
bigclam
peacock
ganet+
olc
svinet
hlc
linecomms
v m
fastgreedy
spinglass
cliquemod
netcarto
extr
louvain
hrg
gce
spectral
edgebetween
moganet
cme-td
ganxis
labelperc
msg
cme-bu
tabu
fluid
metis
graclus
conga
leadeig
collapsed-sbm
mixnet
ocg
dbscan
meanshift
ward
crossass
birch
agglomerative
affinity
kmeans
copra
bridgebound
moses
edgeclust
infocentr
mmsb
code-dense
demon
tiles
agm
kclique
kerlin
p m m
ganet
oslom
conclude
vbmod
bnmtf
Figure 35.15: The community
detection algorithm similarity
network. Each node is a com-
munity discovery algorithm.
They are connected if the two
algorithms return similar par-
titions. I use the node color
to represent the algorithm’s
community. Multicolored nodes
belong to multiple communi-
ties.
are well-defined. This means that there are different and mutually
exclusive notions of what a community is. This is yet another proof
that the naive definition of community commonly accepted without
criticism must be only one of the many possible. In fact, we can go
deeper than this. The notion that there is a golden partition of the
network is a utopia. As I mentioned at the beginning of the chapter,
community discovery is more useful than that: it decomposes a
network and simplifies it. Since there are innumerable ways – and
reasons why – to simplify a network, then there are innumerable
approaches to community discovery, and they are all valid even if
they don’t chase the mythical golden pot of “true” communities at
the end of the rainbow.
35.7
Summary
1. According to the classical definition, communities in complex
networks are groups of nodes densely connected to each other and
sparsely connected to the rest of the network. They are one of the
most common mesoscale organizations of real world networks.
2. One of the oldest approaches in community detection is to assume
a planted partition of nodes in the network and then finding
the distributions of nodes in communities that has the highest
