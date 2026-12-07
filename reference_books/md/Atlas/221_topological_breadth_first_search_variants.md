# VIII The Hairball > Network Sampling > Topological Breadth First Search Variants

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 416-419. Cite as [Atlas/221_topological_breadth_first_search_variants.md p.N].

<!-- p.416 -->
416
the atlas for the aspiring network scientist
11 Nesreen Ahmed, Jennifer Neville,
and Ramana Rao Kompella. Network
sampling via edge-based node selection
with graph induction. 2011
12 Nesreen K Ahmed, Jennifer Neville,
and Ramana Kompella. Space-efficient
sampling from social activity streams.
In Proceedings of the 1st international
workshop on big data, streams and heteroge-
neous source mining: algorithms, systems,
programming models and applications,
pages 53–60. ACM, 2012
13 Sang Hoon Lee, Pan-Jun Kim, and
Hawoong Jeong. Statistical properties of
sampled networks. Physical Review E, 73
(1):016102, 2006
their immediate neighbors. There are a few techniques to do so. One
is the obvious extension of random node induced sampling: random
edge induced sampling. You select edges at random and you collect
all their direct neighbors. Two more sophisticated approaches are
Totally Induced Edges Samples (TIES)11 and Partially Induced ones
(PIES)12.
The idea behind edge sampling is that it counteracts the down-
ward bias when it comes to the degree. In a network with a heavy-
tailed degree distribution, most nodes have a low degree. Thus, if
you pick one at random, it’s overwhelmingly likely that it will be
a low degree node. On the other hand, most edges are attached to
large hubs. Thus, if you pick an edge at random, it is likely that
a hub will be attached to it. This is a similar consideration of the
vaccination strategy we saw in Section 21.3.
There is an obvious downside to the edge sampling technique.
You cannot easily use it when interfacing yourself with a social media
API system. Very rarely such systems will allow you to start your
exploration from a randomly selected edge. Thus, in one way or
another, you’re always going to perform some form of node-induced
sampling.
29.2
Topological Breadth First Search Variants
The alternative to induced sampling is topological sampling. In
topological sampling you also start from a random seed, but then
you start exploring the graph. You’re not limited to the immediate
neighborhood of your seed as in the induced sampling, but you can
get arbitrarily far from your starting point. That is why one of the
key differences between induced sampling and topological sampling
is the seed set size. In induced sampling you have to have the largest
possible seed set, while in topological sampling you can start from a
single seed and explore from there.
One of the key advantages of topological sampling is that it works
well with API systems. There is also research showing that topolog-
ical sampling is, in general, less biased than induced sampling13. If
used for sampling purposes, DFS and BFS graph exploration fall into
this category.
There are fundamentally two families of topological sampling. The
first is a modification of the BFS approach. The idea is to perform
a BFS, but then adding a few rules to prevent some of the issues
affecting that strategy. This is what we focus on in this section. The
second big family is based on random walks and it will be the topic
of the next section. Note that this division is largely arbitrary, as
there is cross-pollination between these two categories, but it is a

<!-- p.417 -->
network sampling
417
14 Leo A Goodman. Snowball sampling.
The annals of mathematical statistics,
pages 148–170, 1961
15 Patrick Biernacki and Dan Waldorf.
Snowball sampling: Problems and
techniques of chain referral sampling.
Sociological methods & research, 10(2):
141–163, 1981
useful way to organize this chapter.
Snowball
In Snowball sampling we start by taking an individual and asking
her to reveal k of her connections14,15. She might have more than k
friends, but we only take k. Then, we use these new individuals and
we ask them the same question: to name k friends. We do so with
a BFS strategy. In practice, Snowball is BFS, but imposing a cap in
the number of connections we collect at a time: k. Figure 29.4 depicts
the process. Note that k is not the maximum degree of the network,
because a node might be mentioned by more than k neighbors, if they
have them.
Name k
of your
friends
Name k
of your
friends
Figure 29.4: Snowball sampling.
Your sampler (blue) starts
from a seed (red) and asks for
k = 3 connections. Red names
their green friends, but not
the gray ones. The interviewer
then recursively asks the same
question to each of the newly
sampled green individuals. If
no one ever mentions the gray
ones, those are not sampled and
won’t be part of the network.
Snowball has some advantages. It is cheap to perform in the
real world, where the cost of identifying nodes is high, because the
nodes identify themselves as a part of the survey process. This is less
relevant for social media, where node discovery is relatively easy.
Snowball has a smaller degree bias: with the “nominate-a-friend”
strategy we’re likely to encounter hubs. However, their degree is
somewhat capped, since they can only name k of their friends, rather
than the full list. This generates weird degree distributions with a
sharp cutoff, which aren’t very realistic.
When it comes to sampling from social media, Snowball has a
surprising advantage. It works well with pagination: in API systems,
when you ask the connections of a node, you rarely get all of them.
Social media paginate results, so you only get k connections at a time.
With Snowball you can easily decide the maximum number of pages
you want.

<!-- p.418 -->
418
the atlas for the aspiring network scientist
16 Jure Leskovec and Christos Faloutsos.
Sampling from large graphs. In
Proceedings of the 12th ACM SIGKDD
international conference on Knowledge
discovery and data mining, pages 631–636.
ACM, 2006
Forest Fire
In Forest Fire, like in Snowball, the base exploration is a BFS. How-
ever, once we get all neighbors of a node, we do not explore them
all. Instead, for each of them, we flip a coin and we explore the node
only with probability p. The advantage of Forest Fire is usually
linked with a proper estimation of the clustering coefficient of the
network, since with a BFS we would overestimate it – because we
fully explore the neighborhood of nodes16.
Name
all your
friends
Name
all your
friends
Figure 29.5: Forest fire sam-
pling. Your sampler (blue)
starts from a seed (red) and
asks for all the connections a
node. If the probability test
succeeds, the neighbor turns
green and is also explored. If it
fails, the neighbor remains gray
and is not explored further.
Figure 29.5 provides an example. After sampling a node and
getting all its neighbors, we continue the BFS exploration. But, before
sampling the neighbors of a neighbor, we flip a coin. If the test fails,
we skip the neighbor and we go to the next one. Usually, one won’t
try to visit again the neighbors that have been skipped.
Forest Fire has an interesting relationship with your sampling
budget. Usually, you’re in a scenario in which you have a limited
amount of resources to gather your network – normally, the time it
takes to perform the crawl. Assuming your network is sufficiently
large, all sampling methods seen so far will eventually use up all
your budget. However, if you set p sufficiently low, you might end
up in a situation where your Forest Fire crawl ends before you used
up your budget. In this case you have to decide whether you want to
stop your crawl and forgo the rest of your budget, or you’re allowed
to re-visit skipped nodes. The decision should be made depending
on what’s most important to keep: if the sample’s topological proper-
ties are paramount, you cannot re-visit skipped nodes and you will
have to make peace with having wasted part of your budget.

<!-- p.419 -->
network sampling
419
29.3
Random Walk
The random walk sampling family does exactly what you would
expect it to do given its name: it performs a random walk on the
graph, sampling the nodes it encounters. After all, if random walks
are so powerful and we can use them for ranking nodes (Section
14.4) or projecting bipartite networks (Section 26.5), why can’t we use
them for sampling too? I’ll start by explaining the simplest approach
and its problems, moving into sophisticated variants that address its
downsides.
Vanilla
In Random Walk (RW) sampling, we take an individual and we ask
them to name one of their friends at random. Then we do the same
with her and so on. Figure 29.6 shows the usual vignette applied to
this strategy.
Name 1
of your
friends
Name 1
of your
friends
Figure 29.6: Random walk
sampling. Your sampler (blue)
starts from a seed (red) and
asks for all the connections a
node (green + gray). One of the
neighbors is picked at random
and becomes the new seed
(green) and, when asked, will
name another green node to
become the new seed.
This is an easy approach which can be very effective, but it has
problems. First, you might end up trapped in an area of the network
where you already explored all nodes, thus unable to find new ones.
This can be easily solved by allowing a random teleportation prob-
ability, just like PageRank does to avoid being stuck in a connected
component of the network.
More importantly, RW sampling has a degree bias. Remember the
stationary distribution (Section 11.1): the probability of ending in a
node with a random walk is known and constant no matter where we
started. And the stationary distribution has a 1-to-1 correspondence
to the degree. This means that high degree nodes are very likely
to be sampled, while low degree nodes not so much. Thus, with
RW, your sample is not representative – at least when it comes to
