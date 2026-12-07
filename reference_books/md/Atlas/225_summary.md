# VIII The Hairball > Network Sampling > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 427-428. Cite as [Atlas/225_summary.md p.N].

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

<!-- p.428 -->
428
the atlas for the aspiring network scientist
5. Variants of random walk exploration are: Metropolis-Hastings,
where we have a probability of refusing visiting high degree nodes;
and Re-Weighted, where we correct the statistical properties of the
sample after we collected it.
6. When sampling from real API systems one has to be careful that
the throughput in edges per second is not necessarily a good
indicator of how quickly you can gather a representative sample.
Due to pagination, high-throughput sources might return smaller
samples.
7. A related problem is network completion: given an incomplete
sample of a network, find the best strategy to complete the sample
in the least number of queries possible.
29.7
Exercises
1. Perform a random walk sampling of the network at http://www.
networkatlas.eu/exercises/29/1/data.txt. Sample 2,000 nodes
(1% of the network) and all their connections (note: the sample
will end up having more than 2,000 nodes).
2. Compare the CCDF of your sample with the one of the original
network by fitting a log-log regression and comparing the ex-
ponents. You can take multiple samples from different seeds to
ensure the robustness of your result.
3. Modify the degree distribution of your sample using the Re-
Weighted Random Walk technique. Is the estimation of the expo-
nent of the CCDF more precise?
4. Modify your random walk sampler so that it applied the Metropolis-
Hastings correction. Is the estimation of the exponent of the CCDF
more precise? Is MHRW more or less precise than RWRW?
