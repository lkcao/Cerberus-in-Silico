# VIII The Hairball > Network Sampling > Network Completion

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 426-427. Cite as [Atlas/224_network_completion.md p.N].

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

<!-- p.427 -->
network sampling
427
34 Sucheta Soundarajan, Tina Eliassi-
Rad, Brian Gallagher, and Ali Pinar.
Maxreach: Reducing network incom-
pleteness through node probes. In 2016
IEEE/ACM International Conference on
Advances in Social Networks Analysis
and Mining (ASONAM), pages 152–157.
IEEE, 2016
35 Sucheta Soundarajan, Tina Eliassi-
Rad, Brian Gallagher, and Ali Pinar.
ε-wgx: Adaptive edge probing for
enhancing incomplete networks. In
Proceedings of the 2017 ACM on Web
Science Conference, pages 161–170. ACM,
2017
Hastings random walk you’d probably use a different strategy than
if it was a standard BFS. But, since you don’t know this piece of
information, you need a general strategy working regardless of the
shape of the initial sample.
Naively, you might think to just go and probe the nodes with the
highest degree. However, there are a few considerations to make.
First, since – by definition – your sample is incomplete, you don’t
really know the true degree of a node. You only know how many
neighbors it has in your sample. Second, since the node has a high
degree in your sample, there’s some chance you already explored all
its neighbors, thus probing it won’t help you.
The first technique, MaxReach34, estimates the true degree of a
node and its clustering coefficient using the information gathered
so far. It does so with a technique similar to Re-Weighted Random
Walk. The difference is that, in RWRW, we only want to know how
many nodes have a given degree i. In MaxReach, we want to also
know which nodes have that given degree value. At this point, the
score of a node is the difference between its estimated degree and its
degree in the sample. Nodes with higher scores are probed earlier.
After each probe, since we gathered more information in the sample,
MaxReach will recalculate the degree estimates.
ϵ-wgx35 is a more recent alternative.
29.6
Summary
1. Network sampling is a necessary operation when the network you
need to analyze is too large and/or you need to gather data one
node/edge at a time from a high latency source (e.g. the API of a
social media platform). Sometimes the decision is not up to you
and all you can access is a sample made by somebody else.
2. The main objective is to extract a sample that is representative of
the network at large for the property you’re interested in studying.
For instance, it has to have a comparable degree distribution if you
want to infer its shape (e.g. whether it is a power law).
3. Sampling methods can be induced or topological. In induced
sampling you extract a random sample of nodes/edges and you
collect all that it is attached to it. In topological sampling you
explore the structure one node at a time.
4. Variants of BFS explorations are: Snowball, in which we impose a
maximum number k of explored neighbors of a node; and Forest
Fire, in which we have a probability of rejecting some edges.
