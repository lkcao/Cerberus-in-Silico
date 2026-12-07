# III Simple Properties > Degree

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 134-136. Cite as [Atlas/068_degree.md p.N].

<!-- p.134 -->
1 Reinhard Diestel. Graph theory. Springer
Publishing Company, Incorporated,
2018
9
Degree
So far we just described graph representations. We haven’t actually
done anything with them. Here, we start probing their properties, to
say things about their nodes, edges, and structures. In this chapter
we deal with the simplest possible statistics of a node: its degree.
This is such a basic concept that I actually already mentioned it
multiple times without defining it. It’s hard not to, when talking
about networks.
The intuition behind the degree is easy to understand in a social
network. What is the simplest way for you to know how well you’re
doing in a society? Well, you could look around you, see the friends
you have, and count them. This is the degree. I’ve got my decent
couple of hundreds Facebook friends, like almost everyone else.
But some people are superstars, and count the number of their
acquaintances in the thousands. How many people does Brad Pitt
know? Probably a couple orders of magnitude more than me. Those
are the kinds of differences you can quantify by calculating the
degree of all nodes in your network.
1
2
2
2
3
Figure 9.1: A network where
I labeled each node with its
degree.
The degree of a node is simply the number of edges incident
to it1, as Figure 9.1 shows. Or the number of its connections. Or –
given some assumption that I’ll break later on – the number of its
neighbors. It is the first, most fundamental measure of structural im-
portance of a node. A node of high degree ought to be an important
node in the network. If it were to disappear, many nodes would lose

<!-- p.135 -->
degree
135
2 Anna D Broido and Aaron Clauset.
Scale-free networks are rare. Nature
communications, 10(1):1017, 2019
3 Leonhard Euler. Solutio problematis ad
geometriam situs pertinentis. Commen-
tarii academiae scientiarum Petropolitanae,
pages 128–140, 1741
4 Michael Molloy and Bruce Reed.
The size of the giant component of a
random graph with a given degree
sequence. Combinatorics, probability and
computing, 7(3):295–305, 1998
5 Béla Bollobás, Oliver Riordan, Joel
Spencer, and Gábor Tusnády. The degree
sequence of a scale-free random graph
process. Random Structures & Algorithms,
18(3):279–290, 2001
6 Gerard Sierksma and Han Hoogeveen.
Seven criteria for integer sequences
being graphic. Journal of Graph theory, 15
(2):223–231, 1991
a connection.
The degree is a property of a node. Let’s call kv the degree of node
v. We can aggregate the degrees of all nodes in a network to get a
“global” information about its connectivity. The most common way to
do it is by calculating the average degree of a network. This would
be ¯k =
∑
v∈V
kv/|V|, however it’s much simpler to remember that
¯k = 2|E|/|V|. The average degree of a network is twice the number
of edges divided by the number of nodes. Why twice? Because each
edge increases by one the degree of the two nodes it connects.
In a social network, this is how many friends people have on
average. What would that number be in your opinion? If we have
a social network including two billion people, what’s the average
degree? It turns our that this number is usually ridiculously lower
than one would expect, because – as we’ll see in Section 12.1 – real
networks are sparse2.
We call a node with zero degree, a person without friends, an
isolated node, or a singleton. A node with degree one is a “leaf”
node: this term comes from hierarchies, where nodes at the bottom
– the leaves of the tree – can only have one incoming connection
without outgoing ones. The sum of all degrees is 2|E|, which implies
that any graph can only have an even number of nodes with odd
degree3 – otherwise the sum of degrees would be odd and thus it
cannot be two times something.
1
2
2
2
3
(a)
[3, 2, 2, 2, 1]
(b)
Figure 9.2: A graph and its
degree sequence.
A degree sequence is the list of degrees of all nodes in the net-
work4,5. Typically, we sort the nodes in descending degree, so you
always start with the node with maximum degree and you go down
until you reach the node with the lowest degree. Figure 9.2 shows an
example.
Note that not all lists of integers are valid degree sequences. Some
lists cannot generate a valid graph. The easiest case to grasp is if
they contain an odd number of odd numbers. As we just saw, the
degree sequence must sum to an even number (2|E|), thus a sequence
summing to an odd number cannot describe a simple undirected
graph6. We call all valid sequences “graphic”. We’ll see that there are
other, more subtle, requirements for a graphic sequence.

<!-- p.136 -->
136
the atlas for the aspiring network scientist
7 Frank Harary, Robert Zane Norman,
and Dorwin Cartwright. Structural
models: An introduction to the theory of
directed graphs. Wiley, 1965
8 Jørgen Bang-Jensen and Gregory Z
Gutin. Digraphs: theory, algorithms and
applications. Springer Science & Business
Media, 2008
9.1
Degree Variants
Of course, the degree definition I just gave only makes sense in the
world of undirected, unweighted, unipartite, monolayer networks.
We had two whole chapters detailing when such a simple model
doesn’t work in complex real scenarios. We need to extend the
definition of degree to take into account all different graph models
we might have to deal with.
Directed
As we saw in Section 6.2, edges can have a direction, meaning that
the edge going from u to v doesn’t necessarily point back from v to
u. Such is life. In directed graphs you can keep counting the degree
as simply the number of connections of a node, but there is a more
helpful way to think about it. You might want to distinguish the
people who send a lot of connections – but don’t necessarily see
them reciprocated –, and those who are the target of a lot of friends
requests – whether they accept them or not.
1
1
2
1
0
(a)
2
1
0
0
2
(b)
Figure 9.3: (a) A network where
I labeled each node with its
in-degree. (b) A network where
I labeled each node with its
out-degree.
So we split the concept in two parts, helpfully named in-degree
and out-degree7,8. As one can expect, the in-degree is the number of
incoming connections. If we represent a directed edge as an arrow,
the in-degree is the number of arrow heads attached to your node.
See Figure 9.3(a) for a helpful representation. The out-degree is the
number of outgoing connections, the number of arrow tails attached
to your node. I show the out-degree of the nodes in my example in
Figure 9.3(b).
A directed graph’s degree sequence is now a list of tuples. The
first element of the tuple tells you the indegree, while the second
