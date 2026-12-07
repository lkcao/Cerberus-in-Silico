# III Simple Properties > Paths & Walks > Cycles

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 156-158. Cite as [Atlas/077_cycles.md p.N].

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

<!-- p.157 -->
paths & walks
157
(a)
(b)
Figure 10.3: (a) An example of a
cycle in the network, following
the green arrows. (b) A tree.
that has no cycles at all! I draw one such structure in Figure 10.3(b).
No matter how hard you squint, you’re never going to be able to
draw a cycle there. We have a special name for such structures: trees.
Trees are simple graphs with no cycles. In a tree you cannot get your
message back, unless somebody hears it twice. Given their lack of
cycles, some even call them acyclic graphs.
Obey the law!
Figure 10.4: An example of a
directed walk, where we cannot
explore an edge if we do not
respect its direction.
Directed networks add some spice to these concepts. In a directed
social network, people are only willing to pass messages to their
friends. If the friendship is not reciprocated, the receiver will not pass
the message back to the sender. In practice, a walk – and a path, and
a cycle – cannot use edges pointing to the direction opposite of the
one they want to go. Figure 10.4 shows a naughty walk trying to do
exactly that.
In the undirected case, cycles create only two types of networks:
those who have them (cyclic networks) and those who don’t (acyclic
networks). Instead, in the directed case, we can create a larger zoo
of different directed structures. Figure 10.5 showcases them. Figure
10.5(a) is the basic case: we have a cycle connecting the four nodes at
the bottom, thus it is a directed cyclic graph. There’s no such cycle
present in Figure 10.5(b), thus we call it a directed acyclic graph.
There could be a cycle in Figure 10.5(b), if we were to ignore edge
directions. That is why we create a category for those directed graphs
that would be acyclic if we were to ignore the edge directions. These

<!-- p.158 -->
158
the atlas for the aspiring network scientist
(a)
(b)
(c)
(d)
Figure 10.5: (a) A directed
cyclic graph. (b) A directed
acyclic graph. (c) A directed
tree. (d) An arborescence.
are directed trees, and Figure 10.5(c) provides an example.
If you – like me – have even a mild case of self-diagnosed OCD,
you’ll probably be as irritated as I am about Figure 10.5(c). There’s
a natural flow to that directed tree, except for that little pesky edge
at the bottom, going into the opposite direction. To restore sanity to
the network world, we decided to create a final definition for directed
graphs: arborescences. This is French for “tree”, and in fact the two
terms are often used interchangeably. But, technically speaking, an
arborescence is a directed tree in which all nodes have in-degree of
one, except the root. In an arborescence, the root is a special node:
the only one with in-degree of zero. An arborescence must have one
and only one root. Figure 10.5(d) fixes Figure 10.5(c) to be compliant
to the definition of arborescence, and it is a work of art. So satisfying.
10.3
Reciprocity
Directed networks allow for a special type of path. In an undirected
network without parallel edges, each path using two edges will
necessarily bring you to a third node. You simply cannot use the
same edge to go back to your origin. This is actually possible in a
directed network. That is because the edge bringing you from u to v
is not the same edge that brings you back to u from v – by definition
of what a directed edge is.
In the social network case, this is about replying messages, or
considering as a friend somebody who also consider you as their
friend. So these are cycles of length two, or containing two nodes and
two edges.
In a social network, it is interesting to know the probability that, if
I consider you my friend, you also consider me your friend – which
hopefully is 100%, but it rarely is so. This is an important quantity
in network analysis, and we give it a name. We call it reciprocity,
because it is all about reciprocating connections.
To calculate reciprocity we count the number of connected pairs of
