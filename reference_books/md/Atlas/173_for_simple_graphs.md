# VII Link prediction > For Simple Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 327-328. Cite as [Atlas/173_for_simple_graphs.md p.N].

<!-- p.327 -->
23
For Simple Graphs
Link prediction is the branch of network analysis that deals with the
prediction of new links in a network. In link prediction, you see the
network as fundamentally dynamic, it can change its connections.
Suppose you’re at a party. You came there with your friends, and
you’re talking to each other, using the old connections. At some
point, you want to go and get a drink so you detach from the group.
On the way, you could meet a new person, and start talking to them.
This creates a new link in the social network. Link prediction wants
to find a theory to predict these events – in this case, that alcohol is
the main cause of new friendships at parties, or so I’m told –, as I
show the vignette in Figure 23.1.
Figure 23.1: A vignette explain-
ing the link prediction aim. at
a party, red individuals know
each other and express their
relationships (or links) by talk-
ing. One member might detach
from the group for any reason
and, in doing so, she exposes
herself to the possibility of es-
tablishing a new link with the
blue individual. Link prediction
is all about finding the true
reason that might make this
happen.
In other words, given a network with nodes and edges, we want
to know which link is the most likely to appear in the future. Or, if
we think we’re seeing an incomplete version of the network, we ask
ourselves which edges are currently missing from the structure.
Link prediction happens in three steps. The starting point is
your desire to place a new link in the network: which edge will
appear next? The first thing you do is to observe the current links.
On the basis of this observation you formulate a hypothesis on how
nodes decide to link in the network. Finally, you operationalize this

<!-- p.328 -->
328
the atlas for the aspiring network scientist
1 Lise Getoor and Christopher P Diehl.
Link mining: a survey. Acm Sigkdd
Explorations Newsletter, 7(2):3–12, 2005
2 David Liben-Nowell and Jon Klein-
berg. The link-prediction problem for
social networks. Journal of the Amer-
ican society for information science and
technology, 58(7):1019–1031, 2007
3 Linyuan Lü and Tao Zhou. Link
prediction in complex networks: A
survey. Physica A: statistical mechanics and
its applications, 390(6):1150–1170, 2011
4 Peng Wang, BaoWen Xu, YuRong Wu,
and XiaoYu Zhou. Link prediction in
social networks: the state-of-the-art.
Science China Information Sciences, 58(1):
1–38, 2015a
5 Víctor Martínez, Fernando Berzal, and
Juan-Carlos Cubero. A survey of link
prediction in complex networks. ACM
Computing Surveys (CSUR), 49(4):69,
2017
6 Mark EJ Newman. Clustering and
preferential attachment in growing
networks. Physical review E, 64(2):025102,
2001a
7 Albert-Laszlo Barabâsi, Hawoong
Jeong, Zoltan Néda, Erzsebet Ravasz,
Andras Schubert, and Tamas Vicsek.
Evolution of the social network of
scientific collaborations. Physica A:
Statistical mechanics and its applications,
311(3-4):590–614, 2002
hypothesis: if nodes are created via process x, you apply x to the
current status of the network and that will tell you which link is most
likely to appear next.
In this chapter, we are going to focus on the simplest possible
case for link prediction: predicting new links in a simple graph. We
delve deep into the classical approaches to link prediction, which
are the simplest and most used in the literature1,2,3,4,5: Preferential
Attachment, Common Neighbor, Adamic-Adar, Hierarchical Random
Graph models, Resource Allocation, and Graph Evolution Rules. We
also briefly mention other approaches, to give justice to a gigantic
subfield of network analysis in computer science.
We will deal with multilayer link predictions later, in Chapter 24.
Once we understand how to assign a score to every possible future
link, it’s time to estimate whether we did a good job. This will be
covered in Chapter 25.
23.1
Preferential Attachment
 
 
Figure 23.2: An example of a
Preferential Attachment link
prediction. Two hubs (Einstein
and Curie) have a lot of con-
nections (in gray), while a third
author only has few. For PA,
the most logical link to predict
is in blue between the hubs,
because rich get richer, and
thus they will attract the new
connections.
Let’s start with Preferential Attachment (PA). Consider scientific
publishing. We have three authors: two of them – Einstein and Curie
– have a lot of collaborators, while the third – me – has only few – see
Figure 23.2. If we have to make a guess of what collaboration is more
likely to happen next, which one would we expect? It’s more likely
to see the two high degree hubs to connect, because they’re more
prominent, and thus visible to each other.
If we want to predict links, we have to formulate a hypothesis
and then translate it into a score of u connecting to v for any pair of
u, v nodes: score(u, v). In PA, the hypothesis is that “rich get richer”,
nodes with lots of edges will attract more edges6,7. So we look for
pairs of nodes that have attracted so far the most edges. Our PA
model would consider it strange if they are not connected to each
