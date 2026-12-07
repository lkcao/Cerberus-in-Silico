# III Simple Properties > Paths & Walks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 154-155. Cite as [Atlas/075_paths_walks.md p.N].

<!-- p.154 -->
1 Reinhard Diestel. Graph theory. Springer
Publishing Company, Incorporated,
2018
10
Paths & Walks
So far, we adopted a static vision of a network. We have a structure
and we ask simple questions about the structure as it is. Does it
have directed edges? What’s the degree of the nodes? Those are
interesting questions, but a network really shines when you use it for
what it is for: exploring its connections.
To understand what I mean, let’s come back to the social network
example. Nodes are people and edges connect friends. Suppose
you want to send a message to a person you are not connected to.
Maybe you want to sell them a new shampoo. How do you do it?
Well, you could tell the message to a friend, and instruct them to pass
the message on. This means having a packet of information travel
through the network, exploiting its edges.
There are many ways to cross a network using its edges, depend-
ing on which restrictions you want to put on your exploration. I’m
going to define a few technical terms (following graph theory litera-
ture1) but, if you find it simpler, you can call all of them “paths” plus
a qualifier specifying what type of path it is. I’m going to present
both conventions and you simply use the one you find most natural –
as everybody does in network analysis.
The most basic way to explore a graph is by performing a walk,
or “path with repeating nodes”. A walk is a sequence of nodes with
the property that each node in the sequence is adjacent to the node
next to it. In a walk you’re not imposing any rule in your exploration.
You can go back and forth between the same two nodes by using the
same edge as many times as you want. The length of a walk is the
number of times you’re using the edges in your walk. If you use the
same edge n times, this will increase the walk’s length by n. Figure
10.1(a) shows an example of a walk of length 6 in a network.
In a walk the choice of the next edge to explore is yours. You can
have a slightly more constrained definition of a walk, where you
put rules to choose the next edge to traverse. For instance, in the
random walk you impose to make this choice completely at random.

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
