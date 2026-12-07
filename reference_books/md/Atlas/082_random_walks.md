# III Simple Properties > Random Walks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 165-165. Cite as [Atlas/082_random_walks.md p.N].

<!-- p.165 -->
11
Random Walks
11.1
Stationary Distribution
Remember the stochastic adjacency matrix from Section 8.2? Figure
11.1 provides a refresher. Here we have the stochastic adjacency
matrix of a graph, A, raised to different powers: A1 (Figure 11.1(a)),
A2 (Figure 11.1(b)), and A3 (Figure 11.1(c)).
(a) A1
(b) A2
(c) A3
Figure 11.1: Different powers of
the stochastic adjacency matrix
of the graph in Figure 8.8(b).
There’s one curious thing if we look at the columns of the A1 and
A3 matrices. In the first case, the minimum is zero and the maxi-
mum can be up to 0.5. But in A3 the minimum is higher than zero,
and the maximum is just 0.3. It seems that the values are somehow
converging. So what happens if we take A30 or – gasp! – A∞?
Figure 11.2: The result when
raising the stochastic A to the
power of 30.
Figure 11.2 shows the result. We see now that the columns are
constant vectors. These numbers have a specific meaning. When we
calculate A∞, what we’re doing is basically asking the probability
of being in a node after a random walk of infinite length. Since
