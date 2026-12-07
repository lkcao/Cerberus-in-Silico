# III Simple Properties > Density

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 179-179. Cite as [Atlas/091_density.md p.N].

<!-- p.179 -->
12
Density
12.1
Density & Real Networks
In Chapter 9, we saw that there is a quick way to get a sense of how
well connected the nodes of your network are. You can calculate
their average degree, that is to say the average number of edges
each node uses to connect to its neighbors. However, in the same
chapter, we also saw that the degree distribution is usually extremely
broad, which makes the average degree an incomplete information.
Moreover, depending on the size of your network, the same value of
average degree could mean different things. A network with three
nodes and average degree equal to two is fully connected. A network
with the same average degree, but ten thousand nodes is quite sparse.
See Figure 12.1 for a graphical example.
(a)
(b)
Figure 12.1: (a) A network with
three nodes and average degree
equal to two. (b) A network
with around 650 nodes and
average degree equal to two.
To quantify the difference between the two cases, network scien-
tists defined the concept of network density. Informally, this is the
probability that a random node pair is connected. Or, the number of
edges in a network over the total possible number of edges that can
exist given the number of nodes. We can estimate this latter quantity
