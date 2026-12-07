# III Simple Properties > Paths & Walks > Connected Components

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 159-163. Cite as [Atlas/079_connected_components.md p.N].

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

<!-- p.160 -->
160
the atlas for the aspiring network scientist
3 Svante Janson, Donald E Knuth,
Tomasz Łuczak, and Boris Pittel. The
birth of the giant component. Random
Structures & Algorithms, 4(3):233–358,
1993
4 Sergey N Dorogovtsev, José Fer-
nando F Mendes, and Alexander N
Samukhin. Giant strongly connected
component of directed networks. Physi-
cal Review E, 64(2):025101, 2001
A network with multiple connected components is usually bad
news. The whole point of a network is to connect nodes together so
that they are in the same shared structure. However, when you have
multiple connected components, you effectively have two – or more –
separate networks which cannot talk to each other. That’s a bummer.
As you might expect, real world networks tend to have multiple
components. Reality always comes in the way of a good story. How-
ever, there is a silver lining. The vast majority of real networks host
most of their nodes in a single connected component. In practice,
networks have what we call a “giant connected component” (GCC).
One of the components of the network is usually ridiculously larger
than all the others3,4, as is the case in Figure 10.8.
Figure 10.8: A network with
a giant connected component.
The node color codes the com-
ponent containing the node.
I mentioned earlier in this section that there is a relationship
between some matrix operations and random walks. If you recall
Section 8.1, raising the stochastic adjacency matrix to the power of n
tells you the probability of reaching a node with a random walk. So
you might expect that there are also some matrix operations related
to connected components.
Indeed, there are. We are interested in the eigenvalues of the
stochastic adjacency matrix – a more in-depth explanation of why
this is the case will come in Section 11.1. In Section 8.2 I said that
the largest eigenvalue of the stochastic adjacency is equal to one.
However, I also mentioned that the second eigenvalue λ2 could also
be equal to one – and so could λ3 and so on.
It turns out that the number of eigenvalues equal to one is the
number of components in the graph. The reason is that you can
consider the adjacency matrix as two adjacency matrices pasted into
the same. They are disjoint matrices and each has as a maximum
eigenvalue of one. I show an example in Figure 10.9.
If you can use the leading eigenvalues to count the number of
connected components (Figure 10.9), the leading eigenvectors tell
you to which component the nodes belong. If the network has two

<!-- p.161 -->
paths & walks
161
λ1
λ2
2
8
9
1
3
4
5
7
6
Figure 10.9: The stochastic adja-
cency matrix of a disconnected
graph looks like two differ-
ent adjacency matrices pasted
on the diagonal. Thus, they
both have a (different) leading
eigenvalue equal to one.
components, the nodes belonging to one will have a non-zero value
in the eigenvector, while the nodes which do not belong to that
component will have a zero – see Figure 10.10. As you might have
already deduced, if there is only one component then the leading
eigenvector contains the same non-zero value. Similar properties
hold for the Laplacian. The smallest eigenvectors of L play the very
same role as did the largest eigenvector of A: they are vectors telling
us to which component the node belongs.
v1
v2
a
a
a
a
a
a
0
0
0
0
0
0
0
0
0
b
b
b
λ1
λ2
Figure 10.10: If your graph has
two components, the eigen-
vectors associated with the
largest two eigenvalues of the
stochastic adjacency matrix will
tell you to which component
the node belongs, by having a
non-zero value.
Strong & Weak Components
So far, we saw that a measure of a network’s usefulness is connected-
ness. If there is no way to follow the edges of the network from node
u to node v, then u has no way to influence – or communicate to – v.
However, we dealt only with the case of undirected graphs. What if
our edges are not symmetric, but have a direction?
In that case we have two different scenarios. In the first scenario,
which we call strong, we want to ensure the same ability that the
undirected network endowed us: u must be able to contact v, and
vice versa. Figure 10.11(a) shows an example of such a component.
No matter where we choose to start our path, we can always go
back. Therefore, any u can reach any v, and vice versa. Since this
strong requirement is satisfied, we call these “strongly connected
components” (SCC).
It is not a surprise to reveal that strongly connected components
contain cycles. By definition, if you can find a pair of nodes that

<!-- p.162 -->
162
the atlas for the aspiring network scientist
(a)
5
7
1
8
3
6
2
4
9
(b)
Figure 10.11: (a) A strongly
connected component. (b) A
network with multiple strongly
connected components, coded
by different node colors.
5 Robert Tarjan. Depth-first search and
linear graph algorithms. SIAM journal on
computing, 1(2):146–160, 1972
6 Esko Nuutila and Eljas Soisalon-
Soininen. On finding the strongly
connected components in a directed
graph. Inf. Process. Lett., 49(1):9–14, 1994
7 Sungpack Hong, Nicole C Rodia, and
Kunle Olukotun. On fast parallel detec-
tion of strongly connected components
(scc) in small-world graphs. In Proceed-
ings of the International Conference on
High Performance Computing, Networking,
Storage and Analysis, pages 1–11, 2013
you cannot join with a cycle – meaning starting from u and passing
through v makes it impossible to go back to u – then those nodes are
not part of the same strongly connected component. SCCs are impor-
tant: if you are playing a message-passing game where messages can
only go in one direction, you can always hear back from the players
in the same strongly connected component as you.
Popular algorithms to find strongly connected components in
a graph are Tarjan’s5, Nuutila’s6, and others that exploit parallel
computation7.
The definition of SCC leaves the door open for some confusion.
Even by visually inspecting a network that appears to be connected
in a single component, you will find multiple different SCCs – as in
Figure 10.11(b). In the figure, there is no path that respects the edge
directions and leads from node 1 to node 7 and back. The best one
could do is 1 →2 →3 →7 →8 →6 →5 →4.
However, it feels like this network should have one component,
because we can see that there are no cuts, no isolated vertices. If
we were to ignore edge directions, Figure 10.11(b) would really
look like a connected component in an undirected network. This
feeling of uneasiness led network scientists to create the concept of
“weakly connected components” (WCC). WCCs are exactly what
I just wrote: take a directed network, ignore edge directions, and
look for connected components in this undirected version of it. Un-
der this definition, Figure 10.11(b) has only one weakly connected
component.
In & Out Components
Not all weakly connected components are created equal. In large
networks, one can find any sort of weird things. Suppose you are
working in an office. The core of the office works on documents
together, by passing them to each other multiple times and giving
them the core’s stamp of approval. This is by definition a strongly
connected component.

<!-- p.163 -->
paths & walks
163
But you’re not part of the core of the office, you are in a weakly
connected component. Your job is simply to receive a document,
stamp it, and pass it to the next desk. Since you are in a WCC, you
know you’re never going to see the same document twice. That
would imply that there is a cycle, and thus that you are in a strongly
connected component with someone. However, what you see in the
document can be radically different. The document might arrive
to you with or without the core’s stamp of approval. These two
scenarios are quite different.
If you are in the first scenario, it means your WCC is positioned
“before” the core. Documents pass through it and they are put in
the core. The flow of information originates from you or from some
other member of the weakly connected component, and it is poured
into the core. This is the scenario in Figure 10.12(a): you are one of
the four leftmost nodes. In this paragraph I highlighted the word in
because we decided to call these special WCCs in-components.
(a)
(b)
Figure 10.12: (a) An in-
component (in blue), composed
by the four leftmost nodes. (b)
A out-component (in green),
composed by the four rightmost
nodes.
If you are in the second scenario, it means your WCC is positioned
“after” the core. The core does its magic on the documents, and then
outputs them into your weakly connected component. The flow of
information originates from the core and it is poured out to your
WCC. This is the scenario in Figure 10.12(b): you are one of the
four rightmost nodes. In this paragraph I highlighted the word out
because we decided to call these special WCCs out-components.
10.5
Summary
1. A walk is a sequence of nodes you can visit by following edges in
the network. Its length is the number of edges you use. A path is a
walk in which you never visit the same node or edge twice.
2. Cycles are paths which start and end in the same node. Acyclic
graphs are graphs without cycles. An undirected acyclic graph is
called a tree – a graph with |V| nodes and |V| −1 edges. Otherwise,
you can have directed acyclic graphs which are not trees.
3. A directed acyclic graph with |V| nodes and |V| −1 edges is a
directed tree. If all nodes in a directed tree have in-degree of one,
