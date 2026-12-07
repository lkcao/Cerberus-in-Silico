# II Graph Representations > Matrices > Stochastic

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 124-127. Cite as [Atlas/062_stochastic.md p.N].

<!-- p.124 -->
124
the atlas for the aspiring network scientist
8.2
Stochastic
Adjacency matrices are nice, but I think most of the times you’ll see
them transformed in various ways to squeeze out all the possible
analytic juice. The simplest makeover we can give to the adjacency
matrix is to convert it into a stochastic matrix. This means that we
normalize it, dividing each entry by the sum of its corresponding row
– this means that each of its rows sums to one. If nodes u and v are
connected, and u has 5 connections, the Auv entry will be 1/5 = 0.2.
Figure 8.8 shows an example of this stochastic transformation.
7
8
9
1
2
3
4
5
6
(a)
(b)
(c)
Figure 8.8: (a) The original
graph. (b) The adjacency matrix
of (a). (c) The corresponding
stochastic version.
What’s the usefulness of the stochastic adjacency matrix? The first
direct use we can make of it is to calculate transition probabilities.
This is literally what it contains: each entry is the probability that
a random walker (see Chapter 11) on a given node (row) will cross
that edge. Since non-edges have value zero, it is impossible to follow
them. In Figure 8.8(a) we see that node 9 has degree equal to five.
This corresponds to having five entries set to one in Figure 8.8(b). If
we close our eyes and pick one of these at random, each one has a
probability of 0.2 to be picked. That is the value in Figure 8.8(c).
Suppose we picked node 6 and that we repeat the exercise. Picking
one of node 6’s neighbors at random has a probability of 0.17, and we
end up – for instance – on node 3. We might want to know what was
the likelihood of ending in node 3 starting from node 9 and doing
exactly two random jumps. The probability is not simply the product
of the two jumps – as we would do naively for independent events
(see Section 2.3) – because there is an alternative route. We could
have visited node 8 first and then moved to 3. We have to keep track
of all possible alternative paths, and this becomes really unwieldy
when we start considering longer random walks.
Luckily, we don’t have to do it. The stochastic matrix has the
power of telling us what we want. It’s literally its power. Say A is
our stochastic matrix. We just saw how A is just the probability of
transitioning from one node to another. In other words, it gives us
the probability of all transitions for random walks of length 1 – the
length of a walk is the number of edges we crossed or the number
of steps we took (we’ll talk in depth about this in Chapter 10). Let’s

<!-- p.125 -->
matrices
125
now write this matrix as A1, which is the same thing as A. Let’s say
this again: A1 is the probability of all transitions for random walks of
length 1. Could it be, then, that A2 is the probability of all transitions
for random walks of length 2? And that An is the probability of all
transitions for random walks of length n? Yes, they are!
From the matrix multiplication crash course I gave you in Section
5.2 you know why: A2’s uv entry is, as the formula I wrote there
shows, the sum of the multiplication of probabilities of all nodes k
that are connected to both u and v, and thus can be used in a path
of length 2. Multiplying Auk to Akv means asking the probability of
going from u to k and from k to v. Summing Auk1 Ak1v to Auk2 Ak2v
means asking the probability of passing through k1 or k2. See Chapter
2 for a refresher on what multiplying and summing probabilities
mean.
(a) A1
(b) A2
(c) A3
Figure 8.9: Different powers of
the stochastic adjacency matrix
of the graph in Figure 8.8(b).
Let’s take a closer look at A2 and A3 in Figures 8.9(b) and 8.9(c).
First, they are stochastic matrices, and Section 2.6 taught you that
the rows of a stochastic matrix always sum to 1. So each entry in the
matrix is still a transition probability. This time, though, it’s not the
transition probability of the direct connection, but of a path of length
2 and 3, respectively.
Second, the diagonal is not zero any more. That is because, with
a random walk of length 2, there is a chance to select the same edge
twice, and therefore returning to the point of origin. So the A2
vv
entry tells you the likelihood of starting from v and returning back
to v in two steps. That is because – as the matrix multiplication
section showed you mathematically – A2
vv is the combination of the
probabilities of going from any of v’s neighbors to v, weighted by the
probability of having reached each of v’s neighbors from v itself.
Third, while A2 still has zero entries, A3 does not. This is because
some node pairs are farther than two edges away, so the probability
of a random walker to reach them in two hops is zero – check Figure
8.8(a) again if you don’t believe me! On the other hand, no pair of
nodes is farther than three hops away, and thus there is always a path
of length three between any node pair, no matter how unlikely.
Finally, stochastic matrices – either A or any of its powers – are
not symmetric any more, even if the “raw” adjacency matrix of an

<!-- p.126 -->
126
the atlas for the aspiring network scientist
undirected graph is. This is because the likelihood of ending in u
from v isn’t necessarily the same as the other way around: if v has
better connected neighbors, the random walkers are more likely to
be led astray. For instance, the probability to go from node 4 to 5 in
three random steps is 0.04, while the other way around is 0.02. That
is because node 5 has an extra connection, which can lead the walker
to be unable to reach 4 in two additional hops.
This last property means that, if you transpose a stochastic ad-
jacency matrix, AT̸ = A even for undirected graphs! Since you
normalized by row sum, the Auv entry can be different from the Avu:
the only thing you know is that they’re both non-zero.
There is one surprise hidden in the folds of An for a suitably large
n. This surprise is waiting for you in Section 11.1.
Note that there are two valid stochastic adjacency matrices for
a bipartite network. If you normalize by row sum, the stochastic
A tells you the probability of going from a V1 node to a V2 node.
Normalizing by column sum, which is equivalent of taking the
stochastic AT (i.e., transposing A beforehand), then the matrix tells
you the probability of going from a V2 node to a V1 node. In fact,
bipartite matrices allow us to make use of another linear algebra
operation I talked about: the transpose.
Suppose you have a bipartite network and what you really want
to know is not which node of type V1 connects to nodes in type V2,
but how similar nodes in V1 are, because they connect to the same
V2 nodes. This is practically the subject of Chapter 26 but, to make it
simple for this example, you want the probability of going from a V1
node to another V1 node, passing via V2 nodes.
Dividing the bipartite adjacency matrix by its row sum gets you
the probability to go from a V1 node to a V2 node – as we just said.
However, we don’t know how to go back: in that case we should
normalize by column sum! That could be achieved by normalizing
AT, A’s transpose, by its row sum. Since A is a |V1| × |V2| matrix and
AT is a |V2| × |V1| matrix, you can multiply one by the other: AAT is
in fact a |V1| × |V1| which is exactly what you need.
But wait, what does AAT actually mean? What’s the result of
such an operation? Well, following Figure 5.10, the (v1, v2) cell is
the sum of the probability of going from v1 to any V2 node times the
probability of arriving to v2 from any V2 node. Which is what we
wanted!
Without linear algebra, you’d have to represent the adjacency by
sets of neighbors, and then calculate intersections and dividing vari-
ous scalars in isolation. But transposes and matrix multiplications are
such standard operations that many libraries will have implemented
them very efficiently, with the result of being blazingly fast to calcu-

<!-- p.127 -->
matrices
127
late and extremely easy to incorporate in your code. Moreover, if you
use sparse matrix representations you can also be memory efficient,
meaning you can go big with your matrices!
Coming back to eigenvalues and eigenvectors (Section 5.5), the
largest eigenvalue of a stochastic adjacency matrix is always equal
to one – we also call it the “leading” eigenvalue, or λ1. This takes a
special value: any stochastic adjacency matrix you can come up with
will always have λ1 = 1. No eigenvalue will ever be greater.
As we saw in Figure 5.13, each eigenvalue has a corresponding
eigenvector. We call the eigenvector associated to the largest eigen-
value the “largest” or “leading” eigenvector, for convenience. The
point of looking at eigenvectors is that there is a relationship between
the v-th entry in the i-th eigenvector of an adjacency matrix and node
v’s relationship with the entire graph.
For instance, the multiplicity of the largest eigenvalue of the
stochastic adjacency matrix is important. It can happen that second
largest eigenvalue λ2 of A could be equal to the first. And, actually,
also the third, fourth, fifth, ... could be equal to the first. This is
related to the first application of linear algebra to network analysis,
which we will fully appreciate when it will be time to discuss about
connected components (Section 10.4).
8.3
Incidence
In general, an incidence matrix is a matrix telling you what are the
relations between two classes of objects. For instance, you can have
an incidence matrix telling you for which company a person works.
Since the two classes might have a different number of members,
incidence matrices are not necessarily square. In fact, you could
say that the adjacency matrix of a bipartite network is an incidence
matrix.
However, when performing network analysis, there is one type
of incidence matrix that is widely used, and thus “owns” this term.
The vast majority of times, if you read a paper talking about the
“incidence matrix”, you’ll see the same object: a matrix that has nodes
on the rows, edges on the columns, and it has an entry equal to one
if the node and the edge are connected to each other. Figure 8.10(b)
shows the incidence matrix of the graph at Figure 8.10(a).
Incidence matrices have interesting properties, some more trivial
than others. For instance, you know that, in the incidence matrix of
a simple graph, each column sums to two because each edge only
connects two nodes. Only in the incidence matrix of a hypergraph a
column can sum to a number larger than 2. You can use the incidence
matrix to construct other special matrix representations. For instance,
