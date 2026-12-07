# III Simple Properties > Random Walks > Random Walks and Consensus

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 175-177. Cite as [Atlas/088_random_walks_and_consensus.md p.N].

<!-- p.175 -->
random walks
175
19 Michael T Schaub, Jean-Charles
Delvenne, Renaud Lambiotte, and
Mauricio Barahona. Structured networks
and coarse-grained descriptions: A
dynamical perspective. Advances in
Network Clustering and Blockmodeling,
pages 333–361, 2019
20 Morris H DeGroot. Reaching a
consensus. Journal of the American
Statistical Association, 69(345):118–121,
1974
while nodes closer to the cuts are nearby the origin (0, 0). You can
imagine that we could solve the 4-cut problem looking at a 3D space,
and the k-cut problem looking at a (k −1)D space. I can’t show it
right now because, although it’s truly remarkable, the margin of my
Möbius paper is too small to contain it.
Of course, at the practical level, real world networks are not
amenable to these simple solutions. Most of the times, the best
way to solve the 2-cut problem is to put in one group a node with
degree equal to one and put all other nodes of the network in the
other group. If you want to find non-trivial k-cuts of the network
that are meaningful for humans... well... you have to do community
discovery (and jump to Part X).
11.6
Random Walks and Consensus
One thing that might be left in your head after reading the previous
section is: why? Why do the eigenvectors of the Laplacian help with
the mincut problem? What’s the mechanism? To sketch an answer for
this question we need to look at what we call “consensus dynamics”.
This is a subclass of studying the diffusion of something (a disease,
word-of-mouth, etc) on a network – which we’ll see more in depth
in Part VI. This section is sketched from a paper19 that you should
read to have a more in-depth explanation of the dynamics at hand.
Consensus dynamics were originally modeled this way by DeGroot20.
In this section I’m going to use the stochastic adjacency matrix
of the graph, but what I’m saying also holds for the Laplacian. The
difference between the two – as I also mention in Section 34.3 – is
that the stochastic adjacency matrix describes the discrete diffusion
over a network. In other words, you have a clock ticking and nothing
happens between one tick of the clock and the other. The Laplacian,
instead, describes continuous diffusion: time flows without ticks in
a clock, and you can always ask yourself what happens between two
observations. Besides this difference, the two approaches could be
considered equivalent for the level of the explanation in this section.
How does the stochastic adjacency help us in studying consensus
over a network? Let’s suppose that each node starts with an opinion,
which is simply a number between 0 and 1. We can describe the
status of a network with a vector x of |V| entries, each corresponding
to the opinion of each node. One valid operation we could do is
multiplying x with A, the stochastic adjacency matrix, since A is a
|V| × |V| matrix.
What does this operation mean? Mathematically, from Section 5.2,
the result is a vector x′ of length |V| defined as x′
v =
|V|
∑
u=1
xuAuv. In

<!-- p.176 -->
176
the atlas for the aspiring network scientist
practice, the formula tells you that node v is updating its opinion
by averaging the opinion of its neighbors. Non-neighbors do not
contribute anything because Auv = 0, and this is an average because
we know that the rows of the adjacency matrix sum to 1 – thus each
xu is weighted equally and x′
v will still be between 0 and 1.
 0
 0.2
 0.4
 0.6
 0.8
 1
 1
 10
 100
v(T)
Time
Figure 11.11: The value of x
(y-axis) for each node in the
graph from Figure 11.10 over
time (x-axis). At each time step,
I update x’s values by multiply-
ing them to A. The line color
tells you to which community
the node belongs. The black
vertical line highlights step 6.
We can reach a consensus by multiplying x with A an infinite
number of times. If you do that, x will converge to a vector of con-
stant – which is the average of the initial x, in this case 0.5 since
values were extracted uniformly at random between 0 and 1. Figure
11.11 shows an example process on the network from Figure 11.10.
Each node starts with a uniform random value and the line tracks
this value over time.
Now the connection with eigenvectors: from Section 11.1 you
remember that the vector of constant is the leading eigenvector of A.
This operation showed you why: if a network has separate connected
components, it cannot reach a unique consensus; every connected
component will reach its own consensus independently because
there’s no exchange of information across components.
The second eigenvector, instead, tells you how quickly the nodes
will reach the consensus. In the figure, the line color tells you the
community of the node. You might notice that nodes bundle up
with their community mates before reaching the network’s final
consensus. This is described by the inverse of the second eigenvalue
of the Laplacian. For that network, it is 1/λ2 ∼5.13. This tells you
that the nodes are expected to converge to their community’s opinion
between step 5 and 6, which is the step highlighted in Figure 11.11.
You might notice that one blue and one red node don’t seem to
converge to their community, but that’s because they are nodes 1
and 13 and, as you can see from Figure 11.10, they are in between
communities, i.e. they are close to the cut.
So the reason why the Fiedler vector allows you to solve the
mincut is because it tells you how much it will take for the node
to converge to the consensus. Nodes farther from the cut will take

<!-- p.177 -->
random walks
177
longer time. Moreover, you can use the sign to know on which side
of the cut you are, because the nodes will first tend to converge to the
value of their own community, which is the opposite of the value in
the other community.
11.7
Summary
1. Raising the stochastic adjacency matrix to high powers will make
it converge to the stationary distribution, which is the probability
of ending in a node in the network after an infinite length random
walk. This is also the leading left eigenvector, or the normalized
degree.
2. A non-backtracking matrix is a matrix describing a non-backtracking
random walk, with a row/column per edge telling you whether
you can move from one edge to another. It has zero on its main
diagonal.
3. The hitting time is the number of expected steps you need to take
in a random walk to reach one node starting from another. It is
related to a special eigenvector decomposition of the adjacency
matrix.
4. The commute time of u and v is the hitting time from u to v plus
the hitting time from v to u. It is related to the effective resistance,
which can be calculated by inverting the Laplacian. The effective
resistance is a proper metric on a graph, less affected by random
edge fluctuations than the shortest path distance.
5. The normalized cut problem aims to find the way to partition
the network in n balanced parts such that we “cut” the minimum
number of edges (the ones flowing from one group to another).
You can approximate the solution by looking at the n −1 smallest
eigenvectors of the Laplacian (skipping the first).
6. This is because the eigenvectors of the Laplacian tell you when
a node will reach a consensus, and to which intermediate value
it will converge before doing so. Nodes on the same side of a cut
will converge to the same intermediate value.
11.8
Exercises
1. Calculate the stationary distribution of the network at http://
www.networkatlas.eu/exercises/11/1/data.txt in three ways: by
raising the stochastic adjacency to a high power, by looking at the
leading left eigenvector, and by normalizing the degree. Verify that
they are all equivalent.
