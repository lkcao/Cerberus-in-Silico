# III Simple Properties > Paths & Walks > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 164-165. Cite as [Atlas/081_exercises.md p.N].

<!-- p.164 -->
164
the atlas for the aspiring network scientist
except one node with in-degree zero, then that directed tree is also
an arborescence.
4. Reciprocal edges in directed networks are edges between two
nodes pointing at each other. They allow cycles of length two. The
number or reciprocated connections over the number of connected
pairs is the reciprocity of the directed network.
5. A connected component is a set of nodes that can all reach each
other by following walks on the edges. Real world networks
usually have one giant connected component which contains the
vast majority of nodes in the network.
6. You can count the number of connected components in a graph by
counting the number of eigenvalues equal to one of its stochastic
adjacency matrix. The non-zero entries in the corresponding eigen-
vectors tell you which nodes are in which connected component.
7. In directed networks you can have strong components: compo-
nents of nodes that can reach each other respecting the direction of
the edges. You can also have weak components, which ignore the
edge direction.
10.6
Exercises
1. Write the code to perform a random walk of arbitrary length on
the network in http://www.networkatlas.eu/exercises/10/1/
data.txt.
2. Find all cycles in the network in http://www.networkatlas.eu/
exercises/10/2/data.txt. Note: the network is directed.
3. What is the average reciprocity in the network used in the previ-
ous question? How many nodes have a reciprocity of zero?
4. How many weakly and strongly connected component does the
network used in the previous question have? Compare their sizes,
in number of nodes, with the entire network. Which nodes are in
these two components?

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
