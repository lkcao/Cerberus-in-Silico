# VIII The Hairball > Network Backboning > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 393-394. Cite as [Atlas/210_summary.md p.N].

<!-- p.393 -->
network backboning
393
York voted for deletion. If you attempt to create backbones with the
same number of edges, Franklington will end up connecting to its
local neighborhood, because those edges are more likely to be agreed
upon by all the smaller towns nearby our focus.
8
5
7
3
9
2
6
1
4
Figure 27.13: Different choices
between DF and NC backbon-
ing. Edge width is proportional
to its weight. Edge color: red
= selected by both DF and NC;
blue = DF only; purple = NC
only; gray = neither.
Figure 27.13 abstracts from our geographical example to show the
crux of the difference between DF and NC. DF favors the centraliza-
tion around a hub. NC favors the horizontal peripheral connections
which are the basis of the community structure of the network.
As you might expect, these methods exist because they give very
different results. It is up to you to decide which of their assumptions
best fits the network you are analyzing and the type of things you
want to say about the network. A naive threshold fixes the same
obstacle for all nodes no matter how strong, favoring the connections
of the hub; HSS can include weaker links if they’re the only path to a
node; DF is similar to naive, but can recognize important weak edges;
and NC overweights peripheries and communities: it is the most
punishing method for the central hubs.
27.7
Summary
1. Backboning is the process of removing edges in a network. Rea-
sons to do so span from a simple need of getting a sparser net-
work, to facilitate computation on large networks, to the removal
of connections that are not statistically significant. Most methods
are developed assuming weighted networks, although you could
apply some of them to unweighted networks as well.
2. One cannot simply establish a fixed threshold and remove all
edges with a weight lower than the threshold. Edge weights
usually distribute broadly and are correlated in different parts of
the network, both factors that make the naive threshold approach
not reasonable.

<!-- p.394 -->
394
the atlas for the aspiring network scientist
3. In doubly stochastic backboning, you transform the adjacency ma-
trix in a doubly stochastic matrix (whose rows and columns sum
to one) to break the local edge correlations. Such transformation is
not always possible.
4. In high-salience skeleton, you calculate the short path tree for each
node and you re-weight the edges counting the number of trees
using them. Then you keep the most used edges. This is usually
computationally expensive.
5. In disparity filter and noise corrected, you create a null expecta-
tion of the edge weight and keep only the ones whose weight is
significantly higher than the expectation. This expectation is node-
centric in the disparity filter and edge-centric in noise-corrected.
27.8
Exercises
1. Plot the CCDF edge weight distribution of the network at http:
//www.networkatlas.eu/exercises/27/1/data.txt. Calculate its
average and standard deviation. NOTE: this is a directed graph!
2. What is the minimum statistically significant edge weight – the
one two standard deviations away from the average – of the previ-
ous network? How many edges would you keep if you were to set
that as the threshold?
3. Can you calculate the doubly stochastic adjacency matrix of
the network used in the previous exercise? Does the calculation
eventually converge? (Limit the normalization attempts to 1,000. If
by 1,000 normalizations you don’t have a doubly stochastic matrix,
the calculation didn’t converge)
4. How many edges would you keep if you were to return the dou-
bly stochastic backbone including all nodes in the network in a
single (weakly) connected component with the minimum number
of edges?
