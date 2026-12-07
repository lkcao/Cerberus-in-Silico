# IV Centrality > Node Roles

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 225-226. Cite as [Atlas/118_node_roles.md p.N].

<!-- p.225 -->
15
Node Roles
Sometimes, the differences between nodes can be estimated quanti-
tatively. A person is measurably more or less connected in a social
network. That is what we described in the previous chapter: if you
can estimate the importance of the node (number of connections, cen-
trality, etc), you do so by calculating the corresponding quantitative
measure (degree, betweenness, etc).
Sometimes you cannot put a number to what you’re trying to de-
scribe. What the person is doing in the social network does not have
a quantity, but a quality: she is playing a specific role, which does
not have a countable result. This could be explicitly represented in
your data as a node attribute (Section 7.5): for instance, in a corporate
network, nodes might be explicitly labeled as managers, executive,
technicians, etc. But one thing is clear: in most cases, nodes perform
different roles in the network.
If you don’t have explicit qualitative data, you might want to put
a label on the nodes based on the structural network data. Rather
than being a characteristic of the person by itself, the node role is
determined by her position in the network.
There are many ways to define node roles, dependent on the
aspect of the network you want to describe. The main split in the
literature is on the type of procedure you’re following: unsupervised
or supervised. In unsupervised role learning, no node in your data
has a role and you’re making up your own definition of roles de-
pending on what’s meaningful to you. This is the classical approach,
which I dissect in Sections 15.1 and 15.2. In supervised node learning,
you already have partially labeled data and you want to figure out
what are the underlying rules determining the node roles. This is the
theme of Section 15.3.

<!-- p.226 -->
226
the atlas for the aspiring network scientist
1 Kathryn Cooper and Mauricio Bara-
hona. Role-based similarity in directed
networks. arXiv preprint arXiv:1012.2726,
2010
2 Stephen P Borgatti and Martin G
Everett. A graph-theoretic perspective
on centrality. Social networks, 28(4):
466–484, 2006
15.1
Classic Node Classification
In this section we introduce the concept of node roles by picking
network communities as our focus, just to give an example. If your
focus is different, you will probably define different roles – for in-
stance, you could look at paths in a directed network1. In fact there
are countless centrality measures developed to identify specific node
roles in complex networks2.
Let’s consider the case of social circles. A social circle is a group of
people interacting with each other because of shared interests and/or
characteristics. We can say that Figure 15.1 shows two connected
social circles. The communities are not completely homogeneous:
they have structure. They have a boundary, members that are more
or less central, and outsiders connecting to them. We could define
four roles in this network: brokers, gatekeepers, core, and periphery
(the latter two not to be confused with the core-periphery mesoscale
structure that we will see in Chapter 32).
Figure 15.1: Two hypothetical
social circles: groups of nodes
connected to each other on the
left and on the right, with an
intermediary in the middle. Are
the nodes highlighted by the
gray arrows all performing the
same “role” in the network?
Broker. Suppose we have two social circles. If the two communi-
ties do not share any member it means that they cannot communicate.
However, sometimes you have people who are not part of either
community – because they only have few connections to each of
them – but they still have friends in both. These nodes can enable
communication to happen between the communities, and so they are
performing the role of information brokers. Figure 15.2(a) provides
an illustration.
Gatekeeper. It is rare for a social circle to be completely isolated
from the rest of society. Some of its members still have connections
with people outside the community. If they do, they are managing
how the community relates to society: both in the flow of information
getting inside the community from the outside, and in what the
community sends outside. These nodes are the gatekeepers. Figure
