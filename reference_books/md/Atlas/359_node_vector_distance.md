# XII Holistic Network Analysis > Node Vector Distance

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 679-680. Cite as [Atlas/359_node_vector_distance.md p.N].

<!-- p.679 -->
1 Shmuel Peleg, Michael Werman, and
Hillel Rom. A unified approach to
the change of resolution: Space and
gray-level. IEEE Transactions on Pattern
Analysis and Machine Intelligence, 11(7):
739–742, 1989
2 Yossi Rubner, Carlo Tomasi, and
Leonidas J Guibas. The earth mover’s
distance as a metric for image retrieval.
International journal of computer vision, 40
(2):99–121, 2000
47
Node Vector Distance
In Chapter 13 we saw a way to determine the distance between two
nodes: the number of edges you need to cross in the graph to go
from one to the other. Alternatively, one could use the hitting time
(Section 11.3): how long it will take for a random walk to hit both
nodes. However, sometimes you don’t want the distance between
a pair of nodes. Sometimes you want to ask: what is the distance
between a group of nodes and another, given that some nodes might
weigh more than others?
Figure 47.1: A graph with dif-
ferent highlighted groups of
nodes. The intensity of the
color is proportional to how
much weight is on the node.
Figure 47.1 provides an intuitive example to understand this
question. Is the total red hue distributed closer to the blue color, or
to the green? How much does it matter that the darker nodes carry
more weight in estimating such distance?
I call this problem the Node Vector Distance, and it has many
applications:
• In computer vision1,2, we represent an image as a graph of points
of interest, with different values, proportional to how much light
or color is in them. Two images can then be compared by esti-
mating how much “light” we have to transport from the interest

<!-- p.680 -->
680
the atlas for the aspiring network scientist
3 Ricardo Hausmann, César A Hidalgo,
Sebastián Bustos, Michele Coscia,
Alexander Simoes, and Muhammed A
Yildirim. The atlas of economic complexity:
Mapping paths to prosperity. Mit Press,
2014
4 César A Hidalgo, Bailey Klinger, A-
L Barabási, and Ricardo Hausmann.
The product space conditions the
development of nations. Science, 317
(5837):482–487, 2007
5 Vittoria Colizza, Alain Barrat, Marc
Barthélemy, and Alessandro Vespignani.
The role of the airline transporta-
tion network in the prediction and
predictability of global epidemics.
Proceedings of the National Academy of
Sciences of the United States of America,
103(7):2015–2020, 2006a
6 Ayalvadi Ganesh, Laurent Massoulié,
and Don Towsley. The effect of network
topology on the spread of epidemics.
In INFOCOM 2005. 24th Annual Joint
Conference of the IEEE Computer and
Communications Societies. Proceedings
IEEE, volume 2, pages 1455–1466. IEEE,
2005
7 Romualdo Pastor-Satorras and
Alessandro Vespignani. Epidemic
dynamics and endemic states in com-
plex networks. Physical Review E, 63(6):
066117, 2001a
8 Michele Coscia, Andres Gomez-
Lievano, James McNerney, and Frank
Neffke. The node vector distance
problem in complex networks. ACM
Computing Surveys, 2020
points of one to the interest points of the other. Small amounts will
indicate that the images are similar.
• In economics3,4, you can represent products as nodes, connected if
there is a significant number of countries that are able to co-export
significant quantities of them. A country occupies the products in
this network it can export. From one year to another, the country
will change its export basket, by shifting its industries to different
products. How dynamic is the country’s export basket?
• In epidemics5,6,7, a disease occupies the nodes in a social network
it has infected. Across time, the disease will move from a set
of infected individuals to another. Similarly, in viral marketing,
product adoption can be modeled as a disease.
All these cases can be represented by the same problem formula-
tion. You have a network G. Then you have two vectors: an origin
vector p and a destination vector q. Both p and q tell you how much
value there is in each node. pu tells you how much value there is
in node u at the origin, and qv tells you how much value there is in
node v at the destination.
All you want to do is to define a δ(p, q, G) function. Given the
graph and the vectors of origin and destination, the function will tell
you how far these vectors are. There are many ways to do so, which
are organized in a survey paper8, on which this chapter is based.
Before we jump into the network distances, it is probably wise to
have a refresher on non-network distances, since it will allow us to
introduce concepts that will be helpful later.
47.1
Non-Network Distances
How to estimate node vector distances on networks is a new and
difficult problem. Let’s take it easy and first have a quick refresher
on the many ways we can estimate distances of vectors without a
network. The easiest way to do it is by assuming a vector of numbers
just represents a set of coordinates in space. If you’re on Earth, with
three numbers you can establish your latitude, longitude and altitude.
That is enough to place you on a position in a three dimensional
space. Another person might be at a different latitude, longitude and
altitude than you. What is the distance between you and your friend?
Easy! You throw a straight rope between you and your friend and its
length is the distance between you. This is the Euclidean distance.
In Section 5.4 I did my very best to connect this intuitive idea
in real life with linear algebra operations. The pain you felt back
then should pay off now. To sum up, if p and q are the vectors
defining your two positions in space, the Euclidean distance is
