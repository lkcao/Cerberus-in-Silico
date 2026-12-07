# X Communities > Community Evaluation > Normalized Mutual Information

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 524-528. Cite as [Atlas/277_normalized_mutual_information.md p.N].

<!-- p.524 -->
524
the atlas for the aspiring network scientist
41 Jaewon Yang and Jure Leskovec.
Defining and evaluating network
communities based on ground-truth.
Knowledge and Information Systems, 42(1):
181–213, 2015
42 Vincent D Blondel, Jean-Loup Guil-
laume, Renaud Lambiotte, and Etienne
Lefebvre. Fast unfolding of communities
in large networks. Journal of statistical
mechanics: theory and experiment, 2008
(10):P10008, 2008
The classical way to create a score(u, v) is having a simple binary
classifier: 1 if u and v are in the same community, 0 otherwise. This
is a bit clunky, so you usually want to add a bit of information: how
well embedded are the nodes in the network? This also works in the
case of overlapping community discovery (Chapter 38), when nodes
can be part of multiple communities. In that case, score(u, v) can be
the number of communities they have in common. This seemingly
innocuous operation has some rather interesting repercussions,
which we will see dubbed as the “overlap paradox” in Section 38.7.
A method that works naturally well to be evaluated via link pre-
diction is finding communities via SBMs. This is because, in the
general SBM, every pair of nodes receives a pin or a pout connection
probability given the planted partition. Only in the simplest SBM
techniques these values are the same for every pair of nodes. In more
sophisticated approaches they are personalized for each node pair,
and thus serve as a natural score(u, v) function.
Remember that, when looking at communities, you could have
a disassortative community partition, where nodes tend to connect
to other nodes outside their own community. You can still use this
approach, now penalizing in your score(u, v) function nodes part of
the same community. You could even do more fun stuff, by creating
a community-community similarity score, in which nodes that are in
more interconnected communities receive a higher score(u, v) value.
You know from Chapter 25 that you can still evaluate your link
prediction also in presence of static network data, via k-fold cross
validation. This would allow you to evaluate your communities as
input for link prediction even lacking a temporal network, making
this a more general evaluation tool.
36.4
Normalized Mutual Information
Your network might not be temporal, but you could have additional
information about the nodes, besides to which other nodes they
connect (Section 7.5). In this context, node attributes are usually
referred to as “node metadata”. There is a widespread assumption
in community discovery: if you have good node metadata, some of
them have information about the true communities of the network.
Nodes with similar values, following the homophily assumption
(Chapter 30), will tend to connect to each other. Therefore there
should be some sort of agreement between the community partition
of the network and the node metadata41.
For instance, a classical paper42 analyzed a network whose nodes
were cellphones, connected together if they made a significant num-
ber of calls to each other. The network showed three well-separated

<!-- p.525 -->
community evaluation
525
Oui?
Ja?
Figure 36.10: A simplification
of the Belgian cellphone call
graph, highlighting three com-
munities (with the dashed gray
outline).
43 William M Rand. Objective criteria
for the evaluation of clustering meth-
ods. Journal of the American Statistical
association, 66(336):846–850, 1971
44 Lawrence Hubert and Phipps Arabie.
Comparing partitions. Journal of
classification, 2(1):193–218, 1985
communities. Figure 36.10 shows an extreme simplification of that
(very large) graph.
Why was that the case? Why were there gigantic communities? It
all becomes clear when I tell you that the country they studied was
Belgium, where roughly half of the population is French-speaking
and the other half Dutch-speaking, and so they do not call each other.
The intersection in the middle is the capital Brussels, where the two
populations have to interact. Knowing which language you speak
should have almost a one-to-one correspondence with the network
community in this case.
How would you calculate such agreement? We can re-use a con-
cept we encountered early on: mutual information (Section 3.5). To
recap briefly: you can consider each node in the network as being
an entry in two vectors. In the first vector, the node is associated
with its metadata: the language the person speaks or whether she
lives in Brussels. In the second vector, the node is associated to its
community.
Mutual information tells you the number of bits of information
you gather about one vector by knowing the other vector. Figure
36.11 (a reprisal of Figure 3.14) should help you understanding what
mutual information means: having a set of rules that allow you to
infer the values in one vector by knowing the other with better-than-
chance odds. The Rand Index43,44 provides a similar measure, by
counting the number of node pairs agreeing between the community
partition and the ground truth, without the information theoretic
properties fo mutual information.
In Section 23.7 we used mutual information for link prediction,
meaning that we didn’t care much about comparing different net-
works, as everything happened in the same network. However, when
evaluating community partitions, you need a standardized yardstick

<!-- p.526 -->
526
the atlas for the aspiring network scientist
If 
then 
(100%)
If 
then 
(50%)
If 
then 
(50%)
X
Y
If 
then 
(66%)
If 
then 
(33%)
Figure 36.11: An illustration
of what mutual information
means for two vectors. Vector
y has equal occurrences for its
values (there is one third prob-
ability of any colored square).
However, if we know the value
of x we can usually infer the
corresponding y value with a
higher-than-chance confidence.
45 Alexander Strehl and Joydeep Ghosh.
Cluster ensembles—a knowledge reuse
framework for combining multiple
partitions. Journal of machine learning
research, 3(Dec):583–617, 2002
46 William H Press, Saul A Teukolsky,
William T Vetterling, and Brian P
Flannery. Numerical recipes 3rd edition:
The art of scientific computing. Cambridge
university press, 2007
47 Marina Meil˘a. Comparing cluster-
ings—an information based distance.
Journal of multivariate analysis, 98(5):
873–895, 2007
48 Nguyen Xuan Vinh, Julien Epps, and
James Bailey. Information theoretic
measures for clusterings comparison:
Variants, properties, normalization and
correction for chance. J. Mach. Learn. Res,
11(Oct):2837–2854, 2010
to know whether a network has communities more tightly knit than
another – or if it has communities at all! But mutual information is
dependent on the amount of bits you need to encode the vectors in
the first place. A longer vector needs more bits to be encoded. Thus,
the same value of mutual information can mean different things
when you have 100 nodes or 100, 000.
That is why we often use a normalized mutual information (NMI).
This is a simple normalization that forces mutual information to take
a value between zero and one. This is generally achieved by dividing
mutual information by some combination of the entropy of the two
vectors (the community partition and the node metadata)45,46.
While normalizing mutual information so that it’s comparable
across networks is nice, that is not the full story. Remember that
our end here is knowing whether there is a relationship between
the communities we found and the node attributes. The problem of
mutual information is that it is always non-zero. This means that
there will be always a little mutual information between two vectors,
even if they are both completely random!
a
b
NMI ~ 0.09
AMI ~ -0.22
Figure 36.12: Two random vec-
tors with a positive NMI even if
generated completely indepen-
dently from one another.
Consider the vectors in Figure 36.12. I generated them by extract-
ing ten random elements, with three possible values. This is done
uniformly at random and with independent draws – pinky promise!
Yet, if you calculate their NMI values, you’re going to obtain around
0.09: a non-zero mutual information from vectors that literally have
nothing to do with each other. This is not good.
That is why researchers developed a new normalization for mu-
tual information: Adjusted mutual information (AMI)47,48. In this

<!-- p.527 -->
community evaluation
527
49 Douglas Steinley. Properties of the
hubert-arable adjusted rand index.
Psychological methods, 9(3):386, 2004
50 Darko Hric, Richard K Darst, and
Santo Fortunato. Community detection
in networks: Structural communities
versus ground truth. Physical Review E,
90(6):062805, 2014
case, we subtract from mutual information the amount of bits we
would expect to obtain about a vector by pure chance. We can do
the same thing for the Rand index I mentioned before, generating
the Adjusted Rand Index49 (ARI). In this, AMI and ARI are similar
to modularity: you’re comparing the observed value with the one
you’d get from some sort of null model. AMI and ARI are defined
to be equal to zero when you get nothing more than you’d expect
by just tossing coins. At this point, any positive value starts getting
interesting. These indexes can be negative, AMI is for the two vectors
in Figure 36.12. A negative AMI means that your clustering isn’t
good.
It can also mean another thing. You see, so far I grounded this sec-
tion on a key assumption: that node metadata go hand in hand with
the network structure. That... is not always the case. Researchers have
seen how much the two notions can diverge50. Node metadata and
structural network communities are rarely the same thing. Nodes can
share attribute values and not being connected to each other due to a
variety of reasons.
In fact, the assumption that communities and node metadata go
hand in hand rests on shaky ground. It seems to give some sort of
importance and status to the node metadata because it calls it “meta”
data. But, at the end of the day, in real observed networks metadata
is just data. Real metadata is like the planted community in an LFR
model (Section 18.2), but when you do data gathering there’s no
such a thing as metadata: what you find is often – if not always –
incomplete, irrelevant, or wrong to a certain degree.
We can call this a “data” problem. Which is yet another issue with
the classical definition of communities. Wanting to find a structural
way to group nodes with the same attributes – especially when we
don’t know their values and we want to infer them – is a totally
valid aim on which to base your community definition. It’s just
that it doesn’t correlate well with the notion of communities made
by densely connected nodes. In this scenario, we might even have
disconnected communities, made by multiple components without
paths leading from one node in the community to another node in
the same community. This is absolutely verboten in the classical view
of community discovery.
The assumption that we can infer the “real” communities from
node attributes rests on data availability: we have some metadata
and we assume that the network follows it. But the network could
be wired following multiple different attributes and the interactions
between them. Figure 36.13 shows a simplified example of that. The
communities found by node colors are “good” to approximate one
attribute, but they are terrible for the classical notion of community.

<!-- p.528 -->
528
the atlas for the aspiring network scientist
Column 1
Column 2
Column 3
Figure 36.13: A network with a
community structure made by
conflicting attributes. One node
attribute is the color, while the
other is its horizontal position-
ing. Nodes connect most likely
with nodes of the same color
and in the same “column”.
51 Leto Peel, Daniel B Larremore, and
Aaron Clauset. The ground truth about
metadata and community detection in
networks. Science advances, 3(5):e1602548,
2017
There’s another problem with ground truth and community
discovery, a more theoretical one. As many other facets of life, in
community discovery there is no free lunch51. This means that com-
munity discovery is a large problem with many different network
types and valid community definitions. There is no single algorithm
who is going to work reliably better than average in all these scenar-
ios.
We are going to see yet more ways in which the classical definition
of communities break. But this is a good moment to have a brief
pause and collect our thoughts. The real definition of community
depends on what the network represents: if you’re looking at a so-
cial network some definitions of communities make sense, but if
you’re looking at an infrastructure network they do not. Commu-
nities depend on what you’re looking for: whether you’re trying to
approximate a real world property or compress your network. And
they also depend on what’s your criterion of success: nobody says
you cannot use modularity, or NMI, or anything else, as long as it is a
motivated choice.
I want you to learn a lesson, my dear reader. You didn’t have to go
and look for a definition of community: the real definition was inside
you all along.
36.5
Summary
1. The most common function used to evaluate community parti-
tions is modularity. Modularity compares the number of edges
inside the communities you detected with the expected number
of edges in a configuration model which has, by definition, no
communities.
