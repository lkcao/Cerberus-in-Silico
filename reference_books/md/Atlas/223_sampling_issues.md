# VIII The Hairball > Network Sampling > Sampling Issues

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 424-426. Cite as [Atlas/223_sampling_issues.md p.N].

<!-- p.424 -->
424
the atlas for the aspiring network scientist
1 3
1 4
2 1
1
4
3
2
1 2
1 8
1 5
1 6
1 0
1 7
9
8
1 1
1 9
2 0
7
6
5
Figure 29.9: Neighbor Reser-
voir sampling. Nodes in the
explored set V′ are in red.
Neighbors of V′ – the reservoir
– are in green.
able. Other unlucky u-v draws are forbidden too. For instance, you
cannot perform the swap if you pick nodes 3 and 12.
Figure 29.10 shows an example of how some of these different
strategies would explore a simple tree. I don’t show RWRW, because
the samples it extracts are indistinguishable from the vanilla random
walk ones. I also don’t include NRS, because it’s too subtle to really
be appreciated in a figure like this one.
29.4
Sampling Issues
When talking about Snowball sampling I mentioned the issue of
pagination. To recap: social media APIs will rarely give you all
connections of a user when you ask for them. Rather, they will send
you a list of k, chosen with some criterion that is opaque to you
(likely in the order they are stored in their internal database). If
you want the remaining ones, you have to ask again. You’re always
getting k connections at a time. Each request is a “page”, with k
being the page size.
It can be tricky to know how pagination will affect crawl time.
Imagine two different API policies. The first returns big pages –
say 100 edges per page – but requires a long waiting time between
queries – say two seconds. The second policy returns small pages
– ten edges per page – but more often – you only need to wait one
second between queries. We can calculate the edge throughput of
these two policies. In this case, the one with big pages returns more
edges per unit of time, on average: 50 edges per second versus 10
edges per second. However, how will these policies behave on a real
world network?
As we saw in Section 9.3, real world networks have broad degree
distributions, like the one we show in Figure 29.11. For some of these

<!-- p.425 -->
network sampling
425
(a) BFS
(b) DFS
(c) Snowball
(d) Random Walk
(e) MHRW
(f) Forest Fire
Figure 29.10: Examples of how
different network sampling
strategies explore a given net-
work. Each node is labeled
with the order in which it is
explored. The node color shows
whether the node was sampled
(green) or not (red), assuming
a budget of 15 units and a con-
stant cost of 1 unit per node.
Snowball assumes n
=
3 (un-
labeled nodes are not explored
due to this parametric restric-
tion), while Forest Fire has a
burn probability of .5.
31 Michele Coscia and Luca Rossi.
Benchmarking api costs of network
sampling strategies. In 2018 IEEE
International Conference on Big Data (Big
Data), pages 663–672. IEEE, 2018
nodes, the second policy is better: if they have 10 or less edges, we
can fully explore them with a single query, thus we’re going faster
because we have lower waiting times between nodes. In Figure 29.11,
we color in blue the part of the degree distribution for which this
holds true. If the node has a degree higher than 10, then the first
policy is better, because it requires to perform fewer queries, even if
they are spaced out more in time. In Figure 29.11, we color in purple
the part of the degree distribution for which this holds true.
The second policy is in theory 5 times slower than the first (10
edges/sec versus 50 edges/sec, on paper), however it will allow you
to crawl this network in half of the time31. This is because, in a broad
degree distribution, we have way more nodes with low degree – for
which the second policy is faster. In Figure 29.11, out of 500k nodes,
492k have degree of 10 or less.
You could conclude that the best API policy possible is the one
that gives you only one node at a time, imposing no waiting time
between requests. This is true only in theory. In practice there are a
few things you need to consider, which you can lump into the issue
of network latency. First, it still takes time for the information to
travel from the server to your computer. This is not exactly the speed
of light, so the requests will never be truly instantaneous. Second,
a server which gets hit too frequently with too many requests will
also naturally slow down, often in unpredictable ways. Thus some

<!-- p.426 -->
426
the atlas for the aspiring network scientist
100
101
102
103
104
105
106
100
101
102
103
Count
k
Figure 29.11: A power law de-
gree distribution, showing the
count of nodes (y-axis) with
a given degree (x-axis). The
colors in the plot represent in
which cases the first API policy
described in the text is faster
than the second (purple) and
when the second is faster than
the first (blue).
32 Edward Bortnikov, Maxim Gure-
vich, Idit Keidar, Gabriel Kliot, and
Alexander Shraer. Brahms: Byzantine
resilient random membership sampling.
Computer Networks, 53(13):2340–2359,
2009
33 Manos Papagelis, Gautam Das, and
Nick Koudas. Sampling online social
networks. IEEE Transactions on knowledge
and data engineering, 25(3):662–676, 2013
level of pagination and waiting time will always be part of an API
system. Which means that there are going to be trade-offs when
reconstructing the underlying network.
Pagination is often not the only thing you need to worry about.
Other challenges might be sampling a network in presence of hostile
behavior32. For instance, some hostile nodes will try to lie about their
connections and it’s your duty to reconstruct the true underlying
structure. Or not: there are reasonable and legit reasons to lie about
one’s connection, for instance to protect one own privacy.
In another scenario, you might not be interested in the topological
properties of the full network. What’s interesting for you is just
estimating the local properties of one – or more – nodes. In that case,
specialized node-centric strategies can be used33.
29.5
Network Completion
Network completion is a related – but not identical – problem. Like
sampling, it wants to establish a topological strategy for the explo-
ration of a network. Different from sampling, its aim is not to extract
a smaller version of the full dataset. Rather, we want to complete the
sample. The idea is that you downloaded from somewhere a sample
of a network, but you are able to process a larger dataset. Rather than
starting collecting data from scratch, you can use what you have as a
seed and try to complete it.
The question now is: what’s the most efficient way to do so? What
strategy would give you the most information about the full structure
with the least amount of effort? Specifically, you want to obtain the
highest possible number of new nodes by asking the lowest amount
possible of new queries. You could simply apply any of the network
sampling strategies I explained so far. However, there are dedicated
techniques developed to solve this problem.
Note that here you don’t know the strategy originally used to
collect the sample you’re given. If you knew that it was a Metropolis-
