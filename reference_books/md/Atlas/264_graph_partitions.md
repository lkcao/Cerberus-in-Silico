# X Communities > Graph Partitions

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 490-492. Cite as [Atlas/264_graph_partitions.md p.N].

<!-- p.490 -->
35
Graph Partitions
We have reached the part of network analysis that has probably re-
ceived the most attention since the explosion of network science in
the early 90s: community discovery (or detection). To put it bluntly,
community discovery is the subfield of network science that pos-
tulates that the main mesoscale organization of a network is its
partition of nodes into communities. Communities are groups of
nodes that are very related to each other. If two nodes are in the
same community they are more likely to connect than if they are in
two distinct communities. This is an overly simplistic view of the
problem, and we will decompose this assumption when the time
comes, but we need to start from somewhere.
So the community discovery subfield is ginormous. You might
ask: “Why?” Why do we want to find communities? There are many
reasons why community discovery is useful. I can give you a couple
of them. First, this is the equivalent of performing data clustering
in data mining, machine learning, etc. Any reason why you want
to do data clustering also applies to community discovery. Maybe
you want to find similar nodes which would react similarly to your
interventions. Another reason is to condense a complex network into
a simpler view, that could be more amenable to manual analysis or
human understanding.
More generally, decomposing a big messy network into groups
is a useful way to simplify it, making it easier to understand. The
reason why there are so many methods to find communities – which,
as we’ll see, rarely agree with each other – is because there are innu-
merable ways to simplify a network.
It is difficult to give you a perspective of how vast this subfield of
network science is. Probably, one way to do it is by telling you that
there are so many papers proposing a new community discovery
algorithm or discussing some specific aspect of the problem, that
making a review paper is not sufficient any more. We are in need
of making review papers of review papers of community discovery.

<!-- p.491 -->
graph partitions
491
1 Santo Fortunato. Community detection
in graphs. Physics reports, 486(3-5):
75–174, 2010
2 Santo Fortunato and Darko Hric.
Community detection in networks: A
user guide. Physics Reports, 659:1–44,
2016
3 Srinivasan Parthasarathy, Yiye Ruan,
and Venu Satuluri. Community discov-
ery in social networks: Applications,
methods and emerging trends. In Social
network data analytics, pages 79–113.
Springer, 2011
4 Mason A Porter, Jukka-Pekka Onnela,
and Peter J Mucha. Communities in
networks. Notices of the AMS, 56(9):
1082–1097, 2009
5 Mark EJ Newman. Detecting commu-
nity structure in networks. The European
Physical Journal B, 38(2):321–330, 2004b
6 Leon Danon, Albert Diaz-Guilera,
Jordi Duch, and Alex Arenas. Compar-
ing community structure identification.
Journal of Statistical Mechanics: Theory
and Experiment, 2005(09):P09008, 2005
7 Natali Gulbahce and Sune Lehmann.
The art of community detection. BioEs-
says, 30(10):934–938, 2008
8 Tiago P Peixoto. Descriptive vs. infer-
ential community detection in networks:
Pitfalls, myths and half-truths. Cambridge
University Press, 2023
9 Jure Leskovec, Kevin J Lang, and
Michael Mahoney. Empirical comparison
of algorithms for network community
detection. In WWW, pages 631–640.
ACM, 2010b
10 Zhao Yang, René Algesheimer, and
Claudio J Tessone. A comparative
analysis of community detection
algorithms on artificial networks.
Scientific Reports, 6:30750, 2016a
11 Steve Harenberg, Gonzalo Bello,
L Gjeltema, Stephen Ranshous, Jitendra
Harlalka, Ramona Seay, Kanchana
Padmanabhan, and Nagiza Samatova.
Community detection in large-scale
networks: a survey and empirical
evaluation. Wiley Interdisciplinary
Reviews: Computational Statistics, 6(6):
426–439, 2014
12 Günce Keziban Orman and Vincent
Labatut. A comparison of community
detection algorithms on artificial
networks. In DS, pages 242–256.
Springer, 2009
13 Andrea Lancichinetti and Santo
Fortunato. Community detection
algorithms: a comparative analysis.
Physical review E, 80(5):056117, 2009
This is what I’m going to attempt now.
I think that we can classify review works fundamentally into four
categories, depending on what they focus on the most. Review pa-
pers on community discovery usually organize community discovery
algorithms by:
• Process. In this subtype of review paper, the guiding principle
is how an algorithm works1,2,3,4,5,6,7. Does it use random walks
rather then eigenvector decomposition? Does it use a propagation
dynamic or a Bayesian framework? Does it aim at describing the
network as is, or at modeling what underlying latent process could
have generated what we observe8?
• Performance. Here, all that matters is how well the algorithm
works in some test cases9,10,11,12,13. The typical approach is to
find many real world networks, or creating a bunch of synthetic
benchmark graphs (usually using the LFR benchmark – see Sec-
tion 18.2) and rank methods on how well they can maximize a
quality function.
• Definition. More often than not, the standard community defi-
nition I gave you earlier (nodes in the same community connect
to each other, nodes in different communities rarely do so) isn’t
exactly capturing what a researcher wants to find. We’ll explore
later how this definition fails. Some review works acknowledge
this, and classify methods according to their community def-
inition14,15,16. Different processes might be based in different
definitions, so there’s overlap between this category and the first
one I presented, but that is not always the case.
• Similarity. Finally, there are review works using a data-driven
approach to figure out which algorithms, on a practical level,
return very similar communities for the same networks17,18,19,20.
This is similar to the performance category, with the difference
that we’re not interested in what performs better, only in what
performs similarly.
The process approach is the most pedagogical one, because it
focuses on us trying to understand how each method works. Thus, it
will be the one guiding this book part the most. However, I’ll pepper
around the other approaches as well, when necessary. This book part
will necessarily be more superficial than what one of the excellent
surveys out there can do in each specific subtopic of community
discovery, so you should check them out.
In this chapter I’ll limit myself discussing the most classical view
of community discovery, the one sheepishly following the classical
definition. We’re going to take a historical approach, exploring how

<!-- p.492 -->
492
the atlas for the aspiring network scientist
14 Satu Elisa Schaeffer. Graph clustering.
Computer science review, 1(1):27–64, 2007
15 Michele Coscia, Fosca Giannotti,
and Dino Pedreschi. A classification
for community discovery methods in
complex networks. SADM, 4(5):512–546,
2011
16 Fragkiskos D Malliaros and Michalis
Vazirgiannis. Clustering and community
detection in directed networks: A
survey. Physics Reports, 533(4):95–142,
2013
17 Nguyen Xuan Vinh, Julien Epps, and
James Bailey. Information theoretic
measures for clusterings comparison:
Variants, properties, normalization and
correction for chance. J. Mach. Learn. Res,
11(Oct):2837–2854, 2010
18 Vinh-Loc Dao, Cécile Bothorel, and
Philippe Lenca. Estimating the similarity
of community detection methods
based on cluster size distribution.
In International Workshop on Complex
Networks and their Applications, pages
183–194. Springer, 2018b
19 Vinh-Loc Dao, Cécile Bothorel, and
Philippe Lenca. Community structure:
A comparative evaluation of community
detection methods. arXiv preprint
arXiv:1812.06598, 2018a
20 Amir Ghasemian, Homa Hossein-
mardi, and Aaron Clauset. Evaluating
overfit and underfit in models of net-
work community structure. TKDE,
2019
21 Paul W Holland, Kathryn Blackmond
Laskey, and Samuel Leinhardt. Stochas-
tic blockmodels: First steps. Social
networks, 5(2):109–137, 1983
the concept of network communities came to be as we intend it today.
Later chapters will complicate the picture. Buckle up, this is going to
be a wild ride.
35.1
Stochastic Blockmodels
Classical Community Definition
When people started mapping complex systems as networks, they
realized that the edges didn’t distribute randomly across nodes. We
already saw that deviating from random expectation is a source of
interest when we talked about degree distributions (Section 9.2).
On top of the rich-get-richer effect, researchers realized that edges
distributed unevenly among different groups of nodes. Especially,
but not only, in social networks, there were lumps of connections,
separated by very sparse areas.
The ideal scenario is something resembling Figure 35.1(a). The nat-
ural next step was trying to see if we could separate these lumps of
connections into coherent groups: communities. This created the first
and most commonly accepted definition of a network community:
Communities are groups of nodes densely connected to each other and
sparsely connected to nodes outside the community.
I would call this the classical definition of a network community.
This definition can be attacked and deconstructed from multiple
parts but, for now, let’s accept it. Note that, for now, we assume that
a node can only be part of a single community. We use the term
“partition” to refer to the assignment of nodes to their community.
(a)
(b)
Figure 35.1: (a) A representa-
tion of a classical ideal commu-
nity structure. I encode with
the node color the community
to which the node belongs. (b)
The adjacency matrix of (a).
In the early community discovery days21 – before we even had
coined the term “community” –, the main approach was using
stochastic blockmodels. We already introduced them in Section
