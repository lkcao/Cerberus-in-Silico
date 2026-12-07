# X Communities > Graph Partitions > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 508-509. Cite as [Atlas/271_summary.md p.N].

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

<!-- p.509 -->
graph partitions
509
likelihood of explaining the observed connections.
3. A random walker would tend to be trapped in a community,
because most of the neighbors of a node are part of its same
community. By the same principle, we can detect communities by
letting nodes assume the community label that is most common
among their neighbors.
4. Networks evolve and so do communities. One can track the evo-
lution of communities by having a two-part community quality
function. One part tells us how well we’re partitioning the net-
work, the other tells us how compatible the new communities are
with the old ones.
5. Sometimes your input network is too big or you have no interest
in partitioning all of it. In that case, you can perform local commu-
nity detection, detecting communities only in the neighborhoods
of one or more query nodes.
6. There are hundreds of community detection algorithms. To choose
one, you need to know what type of communities it returns. Alter-
natively, you can perform ensemble clustering, averaging out the
results of multiple algorithms.
7. The classical community definition is assortative. Disassortative
communities can exist, where nodes don’t like to connect to mem-
bers of the same group. Temporal communities are also not always
assortative. This shows that there are more types of communities
than the one assumed by the classical definition and they are all
valid objectives you can follow to simplify your network.
35.8
Exercises
1. Find the communities in the network at http://www.networkatlas.
eu/exercises/35/1/data.txt using the label propagation strategy.
Which nodes are in the same community as node 1?
2. Find the local communities in the same network using the same
algorithm, by only looking at the 2-step neighborhood of nodes 1,
21, and 181.
3. Suppose that the network at http://www.networkatlas.eu/
exercises/35/3/data.txt is a second observation of the previ-
ous network. Perform the label propagation community detection
on it and use the Jaccard coefficient to determine how different the
communities containing nodes 1, 21, and 181 are.
