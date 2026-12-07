# III Simple Properties > Paths & Walks > Reciprocity

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 158-159. Cite as [Atlas/078_reciprocity.md p.N].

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

<!-- p.159 -->
paths & walks
159
Figure 10.6: An example of a
directed network with some
reciprocal edges.
2 One nice thing about graph theorists is
that they are less bad than average sci-
entists in naming things. For instance, if
you have a network made by different
connected components and each of
those components is a tree, then you
can call that a “forest”. ’cause it’s made
of trees. You get it? Anyone?
the network: pairs of nodes with at least one edge between them. In
Figure 10.6, we have five connected pairs. Then we count the number
of connected pairs that have both possible edges between them: the
ones reciprocating the connection. In Figure 10.6, we have two of
them. Reciprocity is simply the second count over the first one. So,
for the example in Figure 10.6, we conclude that reciprocity is 2/5, or
that the probability of a connection to be reciprocated is 40%. Sad.
10.4
Connected Components
Walks and paths can help you uncover some interesting properties
in your network. Let’s pick up our game of message-passing. In this
scenario, we might end up in a situation where there is no way for
a message to reach some of the people in the social network. The
people you can reach with your message do not know anybody who
can communicate to your intended targets. In this scenario, it is
natural to divide people into groups that can talk to each other. These
are the network’s “components”.
Reachable
Unreachable
u
v
Figure 10.7: A network with
two connected components,
each with five nodes. No matter
how long you try, you can never
find a path starting from u and
ending in v.
I can translate what I just said in terms of walks and paths. If
two nodes cannot be connected by a walk, then they are on different
connected components. Connected components are subgraphs whose
nodes can be reached from one another by following the edges of the
network. The network in Figure 10.7 has two connected components:
the nodes reachable with green-like walks, and the ones reachable by
blue-like walks.2
