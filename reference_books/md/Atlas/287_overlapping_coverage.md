# X Communities > Overlapping Coverage

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 543-544. Cite as [Atlas/287_overlapping_coverage.md p.N].

<!-- p.543 -->
38
Overlapping Coverage
Let’s go back for a moment to the classical definition of communities
in networks:
Communities are groups of nodes densely connected to each other and
sparsely connected to nodes outside the community.
?
Figure 38.1: A social network
with an individual having an
equal number of relationships
distributed among two commu-
nities.
This seems to imply that communities are a clear cut case. Nodes
have a majority of connections to other nodes in their community.
However real world networks do not have to conform to this expecta-
tion, and in fact often they don’t. There are numerous cases in which
nodes belong to multiple communities: to which community does the
center person in Figure 38.1 belong? The red or the blue one?
The classical community definition forces us to make a choice.
Regardless of the choice we make – red or blue – it wouldn’t be a
satisfying solution. The more reasonable answer is “she belongs to
both”. For instance, a person can very well be part of one community
because it is composed by the people they went to school with. And
she can be part of a work community too, of people she works with.
Some of these people could be the same, but usually they are not.

<!-- p.544 -->
544
the atlas for the aspiring network scientist
1 Jierui Xie, Stephen Kelley, and
Boleslaw K Szymanski. Overlap-
ping community detection in networks:
The state-of-the-art and comparative
study. Acm computing surveys (csur), 45
(4):43, 2013
2 Alessia Amelio and Clara Pizzuti.
Overlapping community discovery
methods: A survey. In Social Networks:
Analysis and Case Studies, pages 105–125.
Springer, 2014
3 Andrea Lancichinetti, Santo Fortunato,
and János Kertész. Detecting the over-
lapping and hierarchical community
structure in complex networks. New
Journal of Physics, 11(3):033015, 2009
4 Aaron F McDaid, Derek Greene, and
Neil Hurley. Normalized mutual
information to evaluate overlapping
community finding algorithms. arXiv
preprint arXiv:1110.2515, 2011
5 Alexander J Gates, Ian B Wood,
William P Hetrick, and Yong-Yeol Ahn.
Element-centric clustering comparison
unifies overlaps and hierarchy. Scientific
reports, 9(1):8574, 2019
The problem is that none of the methods seen so far allow for such
a consideration. For instance, the basic stochastic blockmodels only
allows you to plant a node in a community, not multiple. Modularity
also has issues, because of the Kronecker delta: since this is going
to be 1 for multiple communities for a node, there will be double-
counting and the formula breaks down.
This is where the concept of overlapping community discovery
was born. We need to explicitly allow for overlapping communities:
communities that can share nodes. There are many ways to do this,
which have been reviewed in several articles1,2 dedicated especially
to this sub problem of community detection (itself a sub problem of
network analysis: it’s communities all the way down).
Here we explore a few of the most popular approaches.
38.1
Evaluating Overlapping Communities
Before we delve deep into overlapping community discovery, let’s
amend Chapter 36 to this new scenario. We can have a few options
when we try to evaluate how well we divided the network into
overlapping communities.
Normalized mutual information expects you to put nodes into
a single category. However, there are ways to make it accept an
overlapping coverage3,4. The obstacle is that NMI wants to compare
the vector of metadata with the vector containing the community
partition. The vector can only have one value per node but, in an
overlapping coverage, it can have multiple values. Thus we don’t
compare the vectors directly. We compare two bipartite matrices.
Suppose you found C communities, and you have A node at-
tributes. You can describe the overlapping coverage in communities
with a |V| × C binary matrix, whose u, C entry is equal to 1 if node
u is part of community C. The node attribute matrix is similarly de-
fined. Figure 38.2 shows an example of this procedure. Now you can
calculate the mutual information between the two matrices by pairing
the columns such that we assign to each column on one side the ones
on the other side that is the most similar to it.
We can normalize this mutual information in different ways. In
fact, the papers I cited earlier propose six alternatives, providing
different motivations for each of those. These overlapping NMIs
share with their original counterpart the issue of non-zero values for
independent vectors – although they try to mitigate the issue with
different strategies.
Some researchers have pointed out a few biases in the overlapping
extensions of NMI and similar measures5. They propose a unified
framework that can evaluate disjoint, overlapping, and even hierar-
