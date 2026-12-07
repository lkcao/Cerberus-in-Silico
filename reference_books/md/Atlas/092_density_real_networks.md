# III Simple Properties > Density > Density & Real Networks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 179-181. Cite as [Atlas/092_density_real_networks.md p.N].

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

<!-- p.180 -->
180
the atlas for the aspiring network scientist
1 Albert-László Barabási et al. Network
science. Cambridge university press, 2016
quite easily – from now on, I’ll just assume the network is undirected,
unipartite and monolayer, for simplicity.
Here’s the problem, rephrased as a question: how many edges
do we need to connect |V| nodes? Well, let’s start by connecting one
node, v, to every other node. We will need |V| −1 edges – we’re
banning self loops. Now we take a second node, u. We need to
connect it to the other nodes in V minus itself – seriously, no self
loops! – and v, because we already added the (u, v) edge at the
previous step. So we add |V| −2 edges. If you go on and perform
the sum for all nodes in v, you’ll obtain that the number of possible
edges connecting |V| nodes is |V|(|V| −1)/2. In other words, you
need |V| −1 edges to connect a node in V with all the other nodes,
and you divide by two because each edge connects two nodes. In
fact, the number of possible edges in a directed network is simply
|V|(|V| −1), because you need an edge for each direction, as (u, v)̸ =
(v, u).
Now we can tell the difference between the networks in Figures
12.1(a) and 12.1(b). The first one has three nodes. We would expect
3 ∗2/2 = 3 edges, and that’s exactly what we have. Its density is
the maximum possible: 100%. The network on the right, instead,
contains 650 nodes. Since the average degree of the network is also
two, we know it also contains 650 edges. This is a far cry from the
650 ∗649/2 = 210, 925 we’d require. Its density is just 0.31%, more
than three hundred times lower than the example on the left!
With all this talk about real world networks having low degree, we
should expect them to be quite sparse. They are, in fact, even sparser
than you think. A few examples – the numbers are a bit dated, they
refer to the moment in which these networks were studied in a
paper1.
The network connecting the routers forming the backbone of the
Internet? It contains |V| = 192, 244 nodes. So the possible number of
edges is |V|(|V| −1)/2 = 18, 478, 781, 646. How many does it have,
really? 609, 066, which is just 0.003% of the maximum. How about
the power grid? The classical studied structure has 4, 941 nodes,
which means – potentially – 12, 204, 270 edges. Yet, it only contains
6, 594 of them, or 0.05%. Well, compared to the Internet that’s quite
the density! Final example: scientific paper citations. A dataset from
arXiV contains 449, 673 papers. The theoretical maximum number
of citations is 101, 102, 678, 628. Physicists, however, are quite stingy:
they only made 4, 689, 479 citations, or 0.004% of the theoretical
maximum.
You might have spotted a pattern there. The density of a network
seems to go down as you increase the number of nodes. While not an
ironclad rule, you might be onto something. The problem is that the

<!-- p.181 -->
density
181
 0
 200
 400
 600
 800
 1000
 1200
 1400
 5
 10
 15
 20
 25
 30
 35
 40
 45
 50
|E|
|V|
Potential Edges
Actual Edges
Figure 12.2: The red line shows
the number of possible edges
(|V|(|V| −
1)/2) in a network
with |V| nodes (x axis). The
blue line shows the number
of actual edges, assuming the
average degree being ¯k = 3.
denominator of the density formula grows quadratically. Each v you
add to V allows |V|(|V| −1) to grow pretty rapidly. Figure 12.2 shows
that as a red line. The numerator, instead, grows practically linearly
– the blue line in Figure 12.2. Each added node will bring only few
edges – three in Figure 12.2 –, as we know that the average degree of
real world networks is low.
12.2
Clustering Coefficient
Global Clustering
Density doesn’t solve all ambiguities you had in the case of the
average degree. Two networks can have the same density and the
same number of nodes, but end up looking quite different from each
other. That is why the ever industrious network scientists created
yet another measure to distinguish between different cases: the
clustering coefficient.
(a)
(b)
Figure 12.3: Both networks
have 13 nodes and 32 edges.
However, their topologies are
different: in the example to
the left the edges are more
“clustered” together.
Consider Figure 12.3: it contains two networks with the same
number of nodes and the same number of edges – thus the same
density. However, they look quite different. There’s more a sense of
“order” in Figure 12.3(a). That is because, in Figure 12.3(a), the edges
are more “clustered” together. That is what the clustering coefficient
aims at estimating quantitatively.
I can sum up the intuition behind the clustering coefficient as
the old adage “The friend of my friend is my friend”. If you have
two friends it’s overwhelmingly likely that they know each other,
because they have something in common: you. You might invite
them – even by accident – to the same event. This sort of dynamics
