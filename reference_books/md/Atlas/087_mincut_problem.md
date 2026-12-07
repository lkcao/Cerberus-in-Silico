# III Simple Properties > Random Walks > Mincut Problem

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 173-175. Cite as [Atlas/087_mincut_problem.md p.N].

<!-- p.173 -->
random walks
173
18 Miroslav Fiedler. Laplacian of graphs
and algebraic connectivity. Banach Center
Publications, 25(1):57–70, 1989
shows an example where I added an edge between nodes 1 and 6
to the graph in Figure 11.7. The shortest path distance reduces by
a factor of three by adding a single edge, while effective resistance
changes from 1.5 to 0.6 – a factor of 2.5.
The difference here is small because this is a tiny toy didactic ex-
ample, but it can get quite significant. For instance, via a simulation,
for a graph with |V| = 1, 000 and |E| = 3, 000 I could find nodes
connected by a shortest path of length 7. When connecting them, the
shortest path decreases by a factor of 7, but their effective resistance
went down by a factor of less than 3 (from 1.9 to 0.65). This is impor-
tant, because network data is noisy and contains errors (Chapter 28)
and you don’t want a small chance fluctuation to dramatically change
your results.
11.5
Mincut Problem
I already said in Section 10.4 that the smallest eigenvector of L isn’t
so special after all. It plays the very same role as the largest eigenvec-
tor of A: it is a vector of constant, telling us to which component the
node belongs. The reason why L is interesting lies with the second
smallest eigenvector (or the eigenvector associated to the smallest
non-zero eigenvalue, if the graph has multiple components).
+
-
(a)
v2
.37
.37
.28
.28
.12
-.23
-.38
-.38
-.43
(b)
9
6
5
2
4
8
3
7
1
(c)
Figure 11.9: (a) The Laplacian
matrix of a graph. I show the 2-
cut solution for this graph with
the red and blue blocks. (b) The
second smallest eigenvector of
(a). (c) The graph view of (a) – I
color the nodes according to the
value attached to them in the
(b) vector.
One classical problem in graph theory is to find the minimum
(or normalized) cut of a graph: how to divide nodes in two disjoint
groups such that the number of edges running across groups is
minimized. Turns out that the second smallest eigenvector of the
Laplacian is a very good approximation to solve this problem18.
How? Consider Figure 11.9. In Figure 11.9(a) I show the Laplacian
matrix of a graph. I arranged the rows and columns of the matrix
so that the 2-cut solution is evident: by dividing the matrix in two
diagonal blocks there is only one edge outside our block structure
that needs to be cut.

<!-- p.174 -->
174
the atlas for the aspiring network scientist
Now, why did I label the two blocks as “+” and “-”? The reason
lies in the magical second smallest eigenvector of the Laplacian – also
known as the Fiedler vector –, which is in Figure 11.9(b). We can see
that the top entries are all positive (in red) and the bottom are all
negative (in blue). This is where L shines: by looking at the sign of
the value of a node in its second smallest eigenvector we know in
which group the node has to be to solve the 2-cut problem!
Not only that, but the values in Figure 11.9(b) are clearly in de-
scending order. If we look at the graph itself – in Figure 11.9(c) – and
we use these values as node colors, we discover that there is much
more information than that in the eigenvector. The absolute value
tells us how embedded the node is in the group, or how far from the
cut it is. Node 5 is right next to it, while node 9 is the farthest away.
6
2
3
5
4
1
1 0
1 2
8
1 1
9
7
1 8
1 7
1 5
1 4
1 6
1 3
(a)
-0.3
-0.2
-0.1
 0
 0.1
 0.2
 0.3
 0.4
 0.5
-0.4 -0.3 -0.2 -0.1
 0
 0.1 0.2 0.3 0.4
3rd Eigenvector
2nd Eigenvector
13
14
15
1617
18
1
2 3
4 5 6
7
89
10
11
12
(b)
Figure 11.10: (a) A graph in
which the node colors represent
the best solution to the 3-cut
problem. (b) The eigenspace of
the Laplacian of the (a) graph. I
plot the second smallest eigen-
vector in the x-axis, and the
third smallest eigenvector on
the y-axis. Data point color
corresponds to the node color
in (a). I label each data point
with its corresponding node ID.
Now – you’re thinking – you’re itching to tell me you can use this
eigenvector to solve all the k-cut problems, for any k larger than two. But
you can’t, because the Fiedler vector is just a simple monodimensional vec-
tor. Or can I? True: the second smallest eigenvector cannot solve, by
itself, the arbitrary k-cut problem, finding the minimum cuts to divide
the graph in k parts. That’s why we have all the other eigenvectors of
the Laplacian.
Solving the 3-cut problem involves looking at the eigenvectors
in a two dimensional space. I show an example of this in Figure
11.10. Figure 11.10(b) is a 2D representation of the second and third
smallest eigenvectors of the Laplacian of the graph in Figure 11.10(a).
We can see that there is a clear pattern: each node takes a position
in this space on a different axis, depending on the block to which it
belongs. Farther nodes on the axis are more embedded in the block,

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
