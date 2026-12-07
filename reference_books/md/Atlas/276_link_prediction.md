# X Communities > Community Evaluation > Link Prediction

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 523-524. Cite as [Atlas/276_link_prediction.md p.N].

<!-- p.523 -->
community evaluation
523
2
3
1
Figure 36.9: An example of
community (in red).
40 Or so the classical definition of
community says. I already started
tearing it apart, and I’ll continue doing
so, but in this specific test you base
your assumption on this classical
definition. If you have a different
definition of community, don’t use this
test.
is f (C) = 2/3. Both nodes 2 and 3 have a higher out-community
degree, but they also have a higher degree and thus they don’t count
at all for the community quality. You can see how Maximum-ODF is
a blunt tool which disregards lots of information.
For Average-ODF we have (clockwise starting from node 1):
f (C) = (2/3 + 3/5 + 0 + 4/10 + 1/5 + 1/5 + 1/6)/7 ∼0.319.
This is awfully close, but not quite, conductance – which is 12/(2 ×
(13) + 12) ∼0.316. Finally, we only have two nodes with more links
going outside the community than inside: these are nodes 1 and 3.
Thus, Flake-ODF is f (C) = 2/7.
36.3
Link Prediction
If you have a temporal network, you gain a new way to test the
quality of your communities. After all, communities are dense areas
in the network, thus they tell you something about where you expect
to find new links. In a strong assortative community partition, there
are more links between nodes in the same community than between
nodes in different communities. Otherwise, your communities would
be weak – or there won’t be communities at all40.
Thus you can use your communities to have a prior about where
the new links will appear in your dynamic network. This sounds
familiar because it is: it is literally the definition of the link prediction
problem (Part VII). In this approach of community evaluation, you
use the community partition as your input. You use it to estimate the
likelihood of connection between any pair of nodes in the network,
and then you can design the experiment (Chapter 25) and use any
link prediction quality measure as your criterion to decide which
community partition is better. The higher your AUC, the better
looking your ROC curve, the better your partition is.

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
