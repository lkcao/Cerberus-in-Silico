# XII Holistic Network Analysis > Node Vector Distance > Non-Network Distances

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 680-683. Cite as [Atlas/360_non_network_distances.md p.N].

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

<!-- p.681 -->
node vector distance
681
q = (1, 1)
p = (4, 5)
p1 - q1 = 3
p2 - q2 = 4
((p - q)T(p - q))1/2
(p - q) = (p1 - q1, p2 - q2)
Figure 47.2: Euclidean distance
in m = 2 dimensions. We build
the special p −q vector to have,
at its ith entry, the difference
between the ith entries of p and
q.
((p −q)TI(p −q))1/2, where I is the identity matrix. Figure 47.2
should help refreshing your intuition behind the Euclidean distance.
You can put any matrix in this formulation instead of I, as long
as they are positive semi-definite matrices. Why would you want to
put any other matrix in there? Remember that matrices are nothing
more than spatial transformations: they tell you how to bend and
warp your space. So putting something else than I will make the
(p −q) vector bend in special ways. What are these ways? Well, the
role of I in the Euclidean distance is to tell us that each dimension of
the vector makes the exact same contribution to the distance. So the
vectors (0, 1, 0) and (0, 0, 1) are exactly equidistant from (1, 0, 0).
However, in some cases, we might notice that some dimensions
are correlated: they change together. So, if the vectors differ in a
direction opposite from what we would expect, this change should
count more than the one we would expect. We know we can calculate
the covariance of two variables (Section 3.4), so we can store the
relations between the dimensions of p and q in their covariance
matrix cov(p, q) and, since we want to count more when we have a
change going in the opposite direction from the expected, we invert
the matrix: ((p −q)Tcov−1(p, q)(p −q))1/2. This is the Mahalanobis
distance.
Figure 47.3 shows you an example. The two dimensions of the
Figure 47.3: An example of
two correlated variables. The
blue concentric circles represent
Euclidean distances centered
on the blue point. The green
concentric ellipses represent
Mahalanobis distances centered
on the green point.

<!-- p.682 -->
682
the atlas for the aspiring network scientist
scatter plot are clearly correlated. This means that moving in a
direction orthogonal to the correlation line counts for more distance
covered: it is an unexpected move. That is what the Mahalanobis
distance, in green, is capturing. The Euclidean distance is oblivious
to this and, for it, all directions are equally important. Crossing the
same number of lines means covering the same distance: while the
direction you choose in the Euclidean case doesn’t matter, it does in
the Mahalanobis distance.
In the next section we’ll see how we can use a graph’s topology to
weight the dimensions of our vector in such a way that the difference
between p and q is constrained to happen in the space described by
our network. This boils down to find a smart positive semi-definite
matrix to put in the place occupied by I or cov−1(p, q).
Are we done with non-network vector distances? Of course not:
we haven’t even started yet. I already mentioned a few other dis-
tances when I talked about network projections in Section 26.2. We
have correlation distances, cosine distances, etc. I need not to go into
details on how each of these measures work. I will only explain the
cosine distance just to make a point: the Euclidean way of estimating
distances is not the only proper way.
What do I mean by this? Consider the rope example I made before.
For some distance measures, the length of the rope between you and
your friend is not the most important thing. You can have two points
requiring a longer rope to connect that could be closer to each other
than points requiring a shorter rope. This is the case of the widely
used cosine distance.
Figure 47.4: The difference be-
tween the Euclidean distance
between two points (in blue)
and their cosine distance (thick
green arc tracing the angle
between the two points).
In cosine distance you look at the angle made by the vectors con-
necting the two points, as Figure 47.4 shows with a thick green line.
The distance between them is one minus the cosine of that angle.
This is useful, because the cosine is 1 for angles of zero degrees and 0
for angles at ninety degrees. Two points on the same straight line will
have a distance of zero, even if they’re infinitely farther apart on such
a line. For instance, the two points at the bottom of Figure 47.4 are at
a considerable Euclidean distance, but practically neighbors when it
comes to cosine distance. Sometimes in life it doesn’t matter where

<!-- p.683 -->
node vector distance
683
9 Kevin Beyer, Jonathan Goldstein,
Raghu Ramakrishnan, and Uri Shaft.
When is “nearest neighbor” meaning-
ful? In Database Theory—ICDT’99: 7th
International Conference Jerusalem, Israel,
January 10–12, 1999 Proceedings 7, pages
217–235. Springer, 1999
10 Michele Coscia. Generalized euclidean
measure to estimate network distances.
In Proceedings of the International AAAI
Conference on Web and Social Media,
volume 14, pages 119–129, 2020
you are, as long as you’re going in the same direction.
If you’re curious about why we need the cosine distance, the
reason is to deal with high-dimensional data. When you have lots of
dimensions, data points tend to all roughly be at the same Euclidean
distance and it’s very difficult to tell differences between them9. This
is what we normally call the “curse of dimensionality.” By refusing
to calculate Euclidean distances between the points and considering
only the angle they make with each other – i.e. by using cosine
distances – we can tame the curse of dimensionality, at least partially.
The importance of the cosine distance is in reminding us that a
distance measure does not have to necessarily respect the triangle
inequality like the Euclidean distance does. The triangle inequality
says that the distance between a and b is always lower than or equal
to the distance between a and c and b and c. This is how things work
in the real physical world. But it is not the only way things can work.
47.2
Generalized Euclideans
In this section we’re going to generalize the Euclidean distance by
replacing the identity matrix I with some matrix dependent on the
topology of the network we’re working with. In practice, this means
that we are constraining the diffusion process to happen through the
edges of the network. We don’t want the diffusion to jump between
any two pairs of nodes. If the nodes are far apart in the network,
such jump should be considered differently than the one happening
between two nodes that are directly connected. For instance, in
Figure 47.5, I make the case in which the (0, 1, 0) and (0, 0, 1) vectors
should not be considered equidistant from (1, 0, 0), because the
leftmost and rightmost nodes in this network are not connected, and
they are thus farther apart.
(0, 1, 0)
(0, 0, 1)
(1, 0, 0)
Figure 47.5: The graph repre-
sentation of three vectors. I
highlight in red the node corre-
sponding to the entry equal to 1
in the vector.
With its reliance on I, the Euclidean distance considers these cases
as equidistant. So we need to replace I with something else. We’ll
look at three alternatives.
Laplacian
In the Laplacian version10, we look at the Laplacian of the adjacency
