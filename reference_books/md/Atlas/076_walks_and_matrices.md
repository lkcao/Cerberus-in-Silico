# III Simple Properties > Paths & Walks > Walks and Matrices

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 155-156. Cite as [Atlas/076_walks_and_matrices.md p.N].

<!-- p.155 -->
paths & walks
155
(a)
(b)
Figure 10.1: (a) An example
of a walk of length six in the
network, following the green ar-
rows. (b) An example of a path
of length three in the network.
We already saw a way to calculate node exploration probabilities via
a random walk using powers of the adjacency matrix in Section 8.1.
We’ll see that random walks are a phenomenally powerful way to
explore your network’s properties and are at the basis of countless
methods: Chapter 11 will be but a superficial introduction.
When you impose even more constraints on your walks, then
you can generate a path, or “simple path” (Figure 10.1(b)). This is a
walk that does not repeat nodes nor edges. Again, you can put more
qualifiers on your path to make it special. For instance, recalling
the seven bridges problem, an Eulerian path is a path that travels
through all edges of a connected graph – since it is a path, not only it
has to visit each edge, but it also has to do it exactly once. A cousin
of the Eulerian path is the Hamiltonian path, which instead wants to
visit each node – not edge – exactly once. More interestingly, you can
try to find the shortest path between two nodes. That will be the topic
of Chapter 13.
Similarly to a walk, a path has a length as well. This is again
defined as the number of edges the path crosses. Since no edge can
be used twice in a path, this is also the number of distinct edges
used.
10.1
Walks and Matrices
In Chapter 8 I showed you that taking powers of the stochastic matrix
is fun, because it tells us the probability of a random walker going
from nodes u to v. But looking at ye olde regular adjacency matrix
can be insightful. If A is binary and its diagonal is set to zero, then
An can tell us lots of interesting things.
First, if An
uv = 0, then there are no walks of length n going from u
to v. In Figure 10.2(b) you see that A2
1,7 is zero, because node 7 is only
connected to node 6. Node 6 isn’t connected to node 1 so there’s no
way to go from 1 to 7 in two hops. If, instead, An
uv > 0, then the An
uv
is exactly the number of such walks! There are two ways to go from
node 1 to node 3 in two hops in Figure 10.2(b): one via node 2 and
one via node 4, since they’re both connected to node 3.

<!-- p.156 -->
156
the atlas for the aspiring network scientist
1
2
6
4
3
5
7
(a) G
(b) A1
(c) A2
Figure 10.2: (a) A graph. (b-c)
Different powers of its binary
adjacency matrix A.
It doesn’t end here: you can set the diagonal of A to 1 by summing
to it the identity matrix I. Then, (I + A)n tells you the number of
walks of length n or less. The reason is that the diagonal represents
self loops. If it is set to 1, the walker in u can choose to follow the self
loop to u an arbitrary number of times before reaching v.
Every time you calculate An, the resulting diagonal is interesting.
Specifically, An
uu is the number of loops or closed walks of length n –
walks starting and ending in the same node – to which u participates.
For n = 2 we have a special case: this value is equal to the degree –
or A2
uu = ku. Check the diagonal of Figure 10.2(b) if you don’t believe
me! This means that you could consider An
uu as a sort of generalized
degree.
10.2
Cycles
You can make a walk and a path in any graph, no matter its topology.
There is a special path that you cannot always do, though. That is the
cycle. Picking up the social network example as before, now you’re
not happy just by reaching somebody with your message. You want
the message you originally sent to come back to you. Also, you don’t
want anybody to hear it twice. If you manage to do so, then you have
found a cycle in your social network.
A cycle is a path that begins and ends with the same node. Note
that I said “path”, so we don’t have any repeated nodes nor edges
– except the origin, of course. Figure 10.3(a) shows an example of a
cycle in the network. The cycle’s length is the number of edges you
use in your cycle. Given its topological constraints, that is also the
number of its nodes.
Imposing cycles to be paths make them a non trivial object to have
in your network. We can easily see why there might be nodes that
participate in no cycles. If a node has degree equal to one, you can
start a path from it, but you can never go back to complete a cycle.
Doing so would force you to re-use the only connection they have.
Thus a cycle is impossible for such nodes.
In fact, we can go further. We can imagine a network structure
