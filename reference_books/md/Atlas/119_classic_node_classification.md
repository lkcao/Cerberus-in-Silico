# IV Centrality > Node Roles > Classic Node Classification

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 226-228. Cite as [Atlas/119_classic_node_classification.md p.N].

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

<!-- p.227 -->
node roles
227
(a)
(b)
Figure 15.2: (a) An example of
a broker. Color indicates the
membership to a social circle.
The red node isn’t part of the
two social circles it connects,
so it brokers information be-
tween them. (b) An example of
a gatekeeper. The blue person is
not part of the red community.
The member of the community
to which it connects is man-
aging the information access
to the community. Thus, it is
gatekeeping it.
3 Keith Henderson, Brian Gallagher,
Tina Eliassi-Rad, Hanghang Tong,
Sugato Basu, Leman Akoglu, Danai
Koutra, Christos Faloutsos, and Lei
Li. Rolx: structural role extraction &
mining in large graphs. In Proceedings
of the 18th ACM SIGKDD international
conference on Knowledge discovery and
data mining, pages 1231–1239. ACM,
2012
15.2(b) provides an illustration.
Core. Some members of the community have a more central role
than others. They connect exclusively with other members of the
community, without establishing relations with outsiders. They also
have many connections. They are the heart of the social circle, and
thus composing its core. Figure 15.3 provides an illustration.
Periphery. The other side of the coin of core members. A periph-
eral member does not have many connections in the community.
Differently from brokers and gatekeepers, this is not because they
also have connections to the external world. They just do not have
many relations, and all they have are in their own community. They
are thus peripheral to it. Figure 15.3 provides an illustration.
Figure 15.3: Core and periphery
nodes in a community. The
red element of the social circle
is very embedded in it: she is
a core member. On the other
hand, the purple person only
has two friends in the social
circle and no other relation. She
is in the periphery.
Rolx3 is one of the best known machine learning approaches for
the extraction of node roles in complex networks – a topic we’ll
greatly expand on in Part XI of the book. The way it works is by
representing nodes as vectors of attributes. Attributes can be, for
instance, the degree, the local clustering, betweenness centrality, and
so on. In practice, you decide which node features are relevant to
determine the roles your nodes should be playing in the network.
This means that, selecting the right set of features, you can recover all

<!-- p.228 -->
228
the atlas for the aspiring network scientist
the roles I discussed so far – core, periphery, broker, gatekeeper.
Rolx works in the way you would expect from a standard machine
learning framework. The features are represented in a space where
redundancies are eliminated, for instance by running principal
component analysis (Section 5.6). This space is then fed to a classifier,
which tries to find the salient differences between different vector
prototypes. These classes are the different roles a node can play.
Figure 15.4: An example of Rolx
output. Node color encodes the
node’s role.
Figure 15.4 shows an example of Rolx’s output. The network
represents co-authorship in a scientific network. Nodes are scientists
connected if they collaborated on a paper. Rolx is able to find the
different roles played by different authors. Specifically, authors found
four roles of interest:
• Bridges (red): these are the hubs keeping the network together;
• Tightly knit (blue): these are the authors who have a reliable group
of co-authors, and are usually embedded in cliques;
• Pathy (green): authors who are part of long stretches;
• Mainstreram (purple): everything else.
Note that, with Rolx, you can also estimate how much each role
tends to connect with nodes in a similar role. For instance, by their
very nature, bridges tend to connect to nodes with different roles,
while tightly knit nodes band together. This is related to the concepts
of homophily and disassortativity, which we’ll explore in Chapter 30.
15.2
Node Similarity
Structural Equivalence
When two nodes have the same role in a network they are, in a sense,
similar to each other. Researchers have explored this observation
