# X Communities > Overlapping Coverage > Evaluating Overlapping Communities

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 544-546. Cite as [Atlas/288_evaluating_overlapping_communities.md p.N].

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

<!-- p.545 -->
overlapping coverage
545
1 2
1 1
1 3
1 0
9
6
7
8
2
5
4
3
1
(a)
(b)
Figure 38.2: (a) A network with
three overlapping communities,
encoded by the node’s color. (b)
Transforming the overlapping
coverage into a binary affilia-
tion matrix, which we can use
as input for the overlapping
version of NMI
6 Linda M Collins and Clyde W Dent.
Omega: A general formulation of the
rand index of cluster recovery suitable
for non-disjoint solutions. Multivariate
Behavioral Research, 23(2):231–242, 1988
7 Alexander J Gates and Yong-Yeol
Ahn. The impact of random models
on clustering similarity. The Journal
of Machine Learning Research, 18(1):
3049–3076, 2017
8 Tamás Nepusz, Andrea Petróczi,
László Négyessy, and Fülöp Bazsó.
Fuzzy communities and the concept
of bridgeness in complex networks.
Physical Review E, 77(1):016107, 2008
9 Hua-Wei Shen, Xue-Qi Cheng, and Jia-
Feng Guo. Quantifying and identifying
the overlapping community structure in
networks. Journal of Statistical Mechanics:
Theory and Experiment, 2009(07):P07042,
2009
10 Shihua Zhang, Rui-Sheng Wang, and
Xiang-Sun Zhang. Identification of
overlapping community structure in
complex networks using fuzzy c-means
clustering. Physica A: Statistical Mechanics
and its Applications, 374(1):483–490,
2007b
11 Anna Lázár, Dániel Ábel, and Tamás
Vicsek. Modularity measure of networks
with overlapping communities. EPL, 90
(1):18001, 2010
12 Vincenzo Nicosia, Giuseppe Man-
gioni, Vincenza Carchiolo, and Michele
Malgeri. Extending the definition of
modularity to directed graphs with
overlapping communities. Journal of Sta-
tistical Mechanics: Theory and Experiment,
2009(03):P03024, 2009
chical communities. This is achieved by creating a node-community
bipartite affiliation graph and then project it so that you obtain a
new node-node unipartite graph – just like the original network you
started with. However, now, the relations between the nodes are
due to their common cluster affiliations. The similarity between two
community coverages is estimated by looking at the similarity of the
stationary distributions of the projected affiliation graphs.
An alternative measure, called Omega Index, attempts to be the
overlapping equivalent of the adjusted mutual information: the one
correcting for chance6. This is an extension of the adjusted Rand in-
dex (Section 36.4) for non-disjoint clusters. The Rand index is simply
the number of times two partitions agree over all possible pairs of
nodes. The adjusted-for-chance version establishes the probability of
agreeing by chance and uses that to normalize the index. The solu-
tion again passes through a procedure similar to what we explained
for the overlapping version of NMI – but note that there is no uni-
versal null model to correct for, and the one you assume has a severe
impact on the results you’ll be seeing7.
What about modularity? Of course there should be a way to
extend it to work with multiple clusters! How hard can that be? It
isn’t at all. In fact, it is so easy that there are multiple conflicting
ways to extend modularity for the overlapping case. Because woe to
the scientific community that can agree on something.
Solutions span from replacing the binary Kronecker delta with
a continuous node similarity measure based on the product8,9 or
the average10 of “belonging” coefficients (i.e. how much a node
really belongs to a community); to simply calculating the average
modularity of all communities11; to a version incorporating both
overlap and directed edges12.

<!-- p.546 -->
546
the atlas for the aspiring network scientist
13 James C Bezdek. Pattern recognition
with fuzzy objective function algorithms.
Springer Science & Business Media,
2013
14 Alcides Viamontes Esquivel and
Martin Rosvall. Compression of flow can
reveal overlapping-module organization
in networks. Physical Review X, 1(2):
021025, 2011
Mentioning “belonging” coefficients allows me to make a distinc-
tion here. You can perform overlapping community discovery in two
different ways. The first is by saying that nodes fully belong to mul-
tiple communities – i.e. that all the communities they belong to are
equal for them. There is no way to say that a node is “more” part of
one community or another. This is in contrast with fuzzy clustering13,
in which nodes have such belonging coefficients and thus can tell you
whether they really feel like they’re strongly part of a community or
not.
u
Overlapping Communities:
u: 
Fuzzy Communities:
u: 
(60%)
(40%)
Figure 38.3: Comparing overlap-
ping and fuzzy clustering for
node u: the size of the square is
proportional to u’s “belonging”
coefficient, in share of number
of u’s edges connected to the
community.
Figure 38.3 depicts this distinction. Fuzzy communities are more
difficult to calculate, but they are also more precise. However, you
should be careful in not relying on the coefficients you get from fuzzy
clustering too much. Is there really a difference in saying that 49% of
a node “belongs” to a community, versus saying that 51% of the node
belongs to it? In some cases it might be, but you need to have trust in
the fact that your data allows you such level of confidence.
38.2
Adapted Approaches
On the basis of having an overlapping version of modularity, over-
lapping community discovery needs not to be a separated problem
with specialized solutions. We already have delineated a procedure
to solve the problem: trying to maximize a target function. So we can
take all the algorithms which maximize modularity, and make them
maximize overlapping modularity instead.
This move can be applied to multiple other algorithms. For in-
stance, we have an adaptation of Infomap14. If you remember Section
35.2, in Infomap we’re looking for a smart way to encode random
walks. We do so by using short binary codes to identify nodes inside
modules and special codes to indicate when the random walk crosses
between communities.
In such strategy, the communities are disjoint, because if a node is
part of two communities you would have to use the code for crossing
between communities when you visit it. However, there is a way to
make this encoding compatible with overlapping communities. That
