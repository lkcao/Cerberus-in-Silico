# VIII The Hairball > Network Sampling > Random Walk

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 419-424. Cite as [Atlas/222_random_walk.md p.N].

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

<!-- p.420 -->
420
the atlas for the aspiring network scientist
17 Sho Tsugawa and Hiroyuki Ohsaki.
Benefits of bias in crawl-based network
sampling for identifying key node set.
IEEE Access, 8:75370–75380, 2020
18 Arun S Maiya and Tanya Y Berger-
Wolf. Benefits of bias: Towards better
characterization of network sampling.
In Proceedings of the 17th ACM SIGKDD
international conference on Knowledge
discovery and data mining, pages 105–113.
ACM, 2011
19 Bruno Ribeiro and Don Towsley.
Estimating and sampling graphs with
multidimensional random walks. In
Proceedings of the 10th ACM SIGCOMM
conference on Internet measurement, pages
390–403, 2010
20 Daniel Stutzbach, Reza Rejaie, Nick
Duffield, Subhabrata Sen, and Walter
Willinger. On unbiased sampling for
unstructured peer-to-peer networks.
IEEE/ACM Transactions on Networking
(TON), 17(2):377–390, 2009
21 Balachander Krishnamurthy, Phillipa
Gill, and Martin Arlitt. A few chirps
about twitter. In Proceedings of the first
workshop on Online social networks, pages
19–24. ACM, 2008
representing nodes with all degrees fairly.
Note that not all biases are entirely bad, some are useful17. Specifi-
cally, we could compare this upward degree bias with the downward
degree bias of node induced sampling. Arguably, if we have to be
biased, at least let’s oversample the important nodes in the network,
rather than the unimportant ones. This philosophy is implemented
by the Sample Edge Counts (SEC) method18. SEC ranks the neigh-
bors of all the sampled nodes according to their degree and then
explores the neighbor with the highest edge count towards already
explored nodes.
In this vein, one could avoid the limit of performing a single
random walk at a time. A simple extension of RW sampling is m-
dependent Random Walk (MRW)19. This involves performing m
random walks at once. The random walkers are not independent:
we choose which of the m random walker will take the next step by
looking at the degree of the nodes they are currently visiting. Thus, if
there are three random walkers and they are currently on nodes with
degrees 3, 2, and 1, we will continue from the first random walker
with 3/(3 + 2 + 1) = 0.5 probability.
Metropolis-Hastings
One way in which we could fix the issues of random walk sampling
is by performing a “random” walk. Meaning that we still pick a
neighbor at random to grow our sample, but we become picky about
whether we really want to sample this new node or not.
In the Metropolis-Hastings Random Walk (MHRW), when we
select a neighbor of the currently visited node, we do not accept
it with probability 1. Instead, we look at its degree. If its degree is
higher than the one of the node we are visiting, we have a chance of
rejecting this neighbor and trying a different one. This probability is
the old node’s degree over the new node’s degree. The exact formula
for this decision is p = kv/ku, assuming that we visited v and we’re
considering u as a potential next step20,21.
If the current node v has degree of 3, and its u neighbor has de-
gree of 100, the probability of transitioning to u is only 3% – note that
this is after we selected u as the next step of the random walk, thus
the visit probability is actually lower than 3%: first you have a 1/kv
probability of being selected and then a kv/ku probability of being
accepted. If we were, instead, to transition from u to v, we would
always accept the move, because 100/3 > 1, thus the test always
succeeds. In practice, we might refuse to visit a neighbor if its degree
is higher than the currently visited node. The higher this difference,
the less likely we’re going to visit it. A random walk with this rule

<!-- p.421 -->
network sampling
421
v
Name 1
of your
friends
u
Mmm…
Name
another
Figure 29.7: Metropolis-
Hastings Random Walk sam-
pling. Your sampler (blue)
starts from a seed (red) and
asks for all the connections
a node (green + gray). One
of the neighbors is picked at
random and we attempt to
make it the new seed (green).
However, since u has so many
connections, it is likely that the
sampler will ask for a different
neighbor.
22 Matthew J Salganik and Douglas D
Heckathorn. Sampling and estimation in
hidden populations using respondent-
driven sampling. Sociological methodology,
34(1):193–240, 2004
23 Amir Hassan Rasti, Mojtaba Tork-
jazi, Reza Rejaie, Nick Duffield, Wal-
ter Willinger, and Daniel Stutzbach.
Respondent-driven sampling for charac-
terizing unstructured overlays. In IEEE
INFOCOM 2009, pages 2701–2705. IEEE,
2009
24 H Russell Bernard and Harvey Rus-
sell Bernard. Social research methods:
Qualitative and quantitative approaches.
Sage, 2013
will generate a uniform stationary distribution. Figure 29.7 shows the
mental process of our Metropolis-Hastings sampler.
Re-Weighted
In Re-Weighted Random Walk (RWRW) we take a different approach.
We don’t modify the way the random walk is performed. We extract
the sample using a vanilla random walk. What we modify is the way
we look at it. Once we’re done exploring the network, we correct the
result for the property of interest22,23. Say we are interested in the
degree. We want to know the probability of a node to have degree
equal to i. We correct the observation with the following formula:
pi =
∑
v∈Vi
i−1
∑
v′∈V
x−1
v′
.
The formula tells us the probability of a node to have degree equal
to i (pi). This is the sum of i−1 – the inverse of the value – for all
nodes in the sample with degree i (Vi), over 1/ degree (x−1
v′ ) of all
nodes in the sample (V). This is also known as Respondent-Driven
Survey24, because it is used in sociology to correct for biases in the
sample when the properties of interest are rare and non-randomly
distributed throughout the population. Figure 29.8 attempts to break
down all parts of the formula.
Let’s make an example. Suppose you want to estimate the proba-
bility of a node to have degree i = 2. First, you perform your vanilla
random walk sample. Say you extracted 100 nodes. Twenty of those
nodes have degree equal to two. So your numerator in the formula
will be the sum of i−1 = 1/2 for |Vi| = 20 times: 20 ∗1/2 = 10. If
we assume that there were 50 nodes of degree 1, 10 of degree 3, 8 of

<!-- p.422 -->
422
the atlas for the aspiring network scientist
p of nodes
with value i
Set of
nodes
with
value i
Set of nodes
in the sample
Value
for v’
Figure 29.8: The Re-Weighted
Random Walk formula, esti-
mating the probability pi of
observing the i value in a prop-
erty of interest, using the set
of sampled nodes Vi with that
particular value in the total set
of v sampled nodes.
25 Murray Rosenblatt. Remarks on some
nonparametric estimates of a density
function. The Annals of Mathematical
Statistics, pages 832–837, 1956
26 Emanuel Parzen. On estimation of a
probability density function and mode.
The annals of mathematical statistics, 33(3):
1065–1076, 1962
27 https://en.wikipedia.org/wiki/
Kernel_density_estimation
28 Douglas D Heckathorn and Christo-
pher J Cameron. Network sampling:
From snowball and multiplicity to
respondent-driven sampling. Annual
review of sociology, 43:101–119, 2017
29 David C Bell, Elizabeth B Erbaugh,
Tabitha Serrano, Cheryl A Dayton-
Shotts, and Isaac D Montoya. A
comparison of network sampling
designs for a hidden population of drug
users: Random walk vs. respondent-
driven sampling. Social science research,
62:350–361, 2017
30 Xuesong Lu and Stéphane Bressan.
Sampling connected induced subgraphs
uniformly at random. In International
Conference on Scientific and Statistical
Database Management, pages 195–212.
Springer, 2012
degree 4, 7 of degree 5, and 5 of degree 6, our denominator would be:
(50/1) + (20/2) + (10/3) + (8/4) + (7/5) + (5/6),
which is 67.5¯6. Hopefully, you can spot what I did there. To bring
the formula together, we discover that p2 = 10/67.5¯6 ∼0.148. So
RWRW is telling us that the overall probability of a node having
degree equal to 2 is not 20% as we would have inferred from the –
biased – random walk sample. It is actually lower, it is 14.8%.
Note that the formula reported here only works when the variable
of interest is discrete, i.e. i is an integer, like in the case of the degree.
You can still apply RWRW sampling even if the variable you want
to study is continuous, for instance the local clustering coefficient.
However, you’ll have to perform a kernel density estimate25,26,27, and
I’m not particularly keen of going into that nest of vipers. You’re on
your own, have a blast.
RWRW works particularly well when there are hidden populations
who might actively try not to be sampled28. For instance, it has been
successfully applied to the sampling of drug users29.
RWRW has a crucial downside. While it is excellent to estimate
the distribution of a property in a network, it will still return a biased
vanilla random walk sample. So, if what you need was the sample
rather than the estimation of a simple measure, you’re out of luck.
You cannot use this method to have a representative sample.
Neighbor Reservoir Sampling
Neighbor Reservoir Sampling30 (NRS) is one of those methods
blending between the two families of sampling I talked about. It
happens in two phases. In the first phase, NRS builds its set of core

<!-- p.423 -->
network sampling
423
nodes and connections. Starting from the seed we provide as an
input, NRS performs a normal random walk, including in the sample
all nodes and edges it finds during this exploration.
However, the majority of NRS’s budget is spent in the second
phase. Once we have a core, we start modifying it. Suppose that, after
the first phase, you sampled nodes in a set V′. In this second phase,
you make a loop. At each iteration i of the loop, you pick two nodes
at random: u and v. Node v is a member of V′, the set of explored
nodes. Node u is not a member of V′ – meaning that you haven’t
explored it yet, but it is a neighbor of a node in V′.
Our objective is to add u to V′ and to remove v from V′ at the
same time. We can do it only if two conditions are met. First condi-
tion: we want our sample to be a single connected component. We
cannot remove v if that would break the graph into multiple com-
ponents – adding u isn’t going to add new components, because
we only consider us that are connected to a node in V′ ensuring
connectivity. Note that u and v usually are not connected to each
other.
The second condition is a random test. We extract a uniform
random number 0 < α < 1. We perform the switch if and only if
α < |V′|/i, where i is set to be equal to |V′| at the beginning and
it is increased by one at each attempt. In practice, this has a few
consequences. By swapping u and v, we ensure that the size of our
sample stays constant, i.e. |V′| doesn’t change. Moreover, at the
beginning, since i ∼|V′| all initial attempts to modify V′ succeed. As
we progress, the chances of accepting a new node in the set vanish.
This isn’t really a random walk nor a BFS, because the random
neighbor selected can be from any node in V′. So you can see how
hard it is to fit it into a neat category.
NRS ensures a realistic clustering coefficient distribution. How can
that happen? The trick lies in the connectivity test. We only perform
the u-v swap if it doesn’t break the network into distinct connected
components. Which means that not all vs have the same probability
of being removed from the sample. The v with higher clustering
have higher probability to be replaced, because by removing them
it is more likely that the graph will stay connected. High clustering
coefficient means that their neighbors are connected to each other
(see Section 12.2), thus making it more likely there are alternative
paths to keep the network together.
To see why it’s the case, consider Figure 29.9. NRS will pick a
node in green and a node in red at random. It will then remove the
red node and add the green node. However, it will always refuse to
perform the operation if the red node you pick is node 5. Removing
that node will create two connected components, which is unaccept-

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
