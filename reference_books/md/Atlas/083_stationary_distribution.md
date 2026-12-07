# III Simple Properties > Random Walks > Stationary Distribution

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 165-167. Cite as [Atlas/083_stationary_distribution.md p.N].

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

<!-- p.166 -->
166
the atlas for the aspiring network scientist
the length is infinite, it does not really matter from which node
you originally started. That’s why all rows of A∞are the same –
remember that the row indicates the starting point while the column
indicates the ending point.
This row vector – you can pick any of them, since they’re all
the same – is so important that we give it a name. We call it the
“stationary distribution” – or π, for short. π tells us that, if you have
a path of infinite length, the probability of ending up on a destination
is only dependent on the destination’s location and not on your point
of origin. In practice, if you apply the transition probability (A) to the
stationary distribution (π), you still obtain the stationary distribution:
πA = π. Having a high value in the stationary distribution for
a node means that you are likely to visit it often with a random
walker – by the way, this is almost exactly what PageRank estimates,
plus/minus some bells and whistles, see Section 14.4.
Note that it is not necessary to calculate A∞to know the stationary
distribution. At least for undirected networks, π is quite literally the
normalized degree of the nodes: the degree divided by the sum of all
degrees (2|E|).
But... wait! This stationary distribution formula is oddly familiar:
πA = π. Haven’t we seen something similar to it? This kind of
looks like our eigenvector specification (Av = λv, see Section 5.5),
with a few odd parts. First, where’s the eigenvalue? Well, we can
always multiply a vector to 1 and we won’t change anything in the
equation. So: πA = π1. This is cool, because we already know that
1 is the largest eigenvalue (λ1) of a stochastic matrix. Second, the
vector π is on the left, not on the right. Putting these things together:
the stationary distribution π is the vector associated with the largest
eigenvalue, if multiplied on the left of A. Therefore: π is the leading
left eigenvector.
If you’re dealing with an undirected graph, there is a relationship
between right and left eigenvectors. If you were to transpose the
stochastic adjacency matrix, that is making it column-normalized
instead of row-normalized, the left and right eigenvectors would
swap. In different words: the left eigenvectors of A are exactly the
same as the right eigenvectors of AT. Thus the vector of constant
and π are the right and left leading eigenvectors of A, and they swap
roles in AT.
What do you do if your graph is not connected? No matter how
many powers of A you take, how infinitely long your walks are,
some destinations are unreachable from some origins. We end up
with two stationary distributions, one for one component, and one
for the other. Figure 11.3 shows an example. These two stationary
distributions are not directly comparable one with the other. They are

<!-- p.167 -->
random walks
167
2
8
9
1
3
4
5
7
6
Figure 11.3: The result when
calculating the stationary dis-
tribution for an unconnected
graph.
1 Prabhaker Mateti and Narsingh Deo.
On algorithms for enumerating all
circuits of a graph. SIAM Journal on
Computing, 5(1):90–99, 1976
2 Frank Harary. Graphs and matrices.
SIAM Review, 9(1):83–90, 1967
3 Jørn Vatn. Finding minimal cut sets
in a fault tree. Reliability Engineering &
System Safety, 36(1):59–62, 1992
4 Mark EJ Newman. Modularity and
community structure in networks.
Proceedings of the national academy of
sciences, 103(23):8577–8582, 2006b
effectively telling you something about two different networks: one
made by the first component, and the other composed by the second
one.
This makes it clear why the eigenvector contains zeros for the
entries corresponding to the nodes that are not part of the connected
component we’re looking at. The eigenvector contains the probability
of ending up in a node after a random walk of infinite length. The
probability of ending up in those nodes via a random walk – no
matter how long – is zero, because there is no edge that you can use.
11.2
Non-Backtracking Random Walks
This is a good place to mention that there is an almost infinite num-
ber of different matrix representations you can build for a graph.
Each of those representations are useful to describe some sort of
process on the graph. Since we’re in the random walk section, I
will mention another useful matrix representing random walks: the
non-backtracking matrix. However, be aware that this is only one
arbitrary choice about the many possible, you can have: cycle ma-
trices1,2, cut-set matrices3, path and distance matrices, modularity
matrices4, to name a few.
So what’s a non-backtracking matrix? As the name suggests,
it’s a matrix describing non-backtracking walks. A walk is non-
backtracking when we forbid the walker to re-use the same edge
twice in a row in its walk. Figure 11.4 shows an example.
If we want to represent such a process with a matrix, we need
to build it quite differently from an adjacency matrix. Rather than
No backtracking!
Figure 11.4: A non-backtracking
random walk. The green arrows
show the state transitions.
