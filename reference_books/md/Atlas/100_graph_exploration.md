# IV Centrality > Shortest Paths > Graph Exploration

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 191-193. Cite as [Atlas/100_graph_exploration.md p.N].

<!-- p.191 -->
13
Shortest Paths
The degree (Chapter 9) is the most direct measure of importance of
a node in a network. The more connections a node has, the more
important it is. However, there are alternative ways to estimate
the importance of a node. Sometimes, it doesn’t matter how many
connections you have, but how many people someone can reach
by passing through you. Normally, the two are correlated – more
connections mean more possibilities – but that’s not always the case.
We explore these differences in this part of the book.
Before we start ranking nodes in Chapter 14 we need to lay down
some groundwork. A significant chunk of measures of node im-
portance are based on the concept of shortest paths, which is what
we’re exploring in this chapter. We start by defining how to explore a
graph and we build up from there.
13.1
Graph Exploration
When we first encounter a graph, how do we know its topology and
properties? Humans can “see” and parse simple graphs, but how
does a computer do it? If we start from a node, how do we access
information about its connections, its neighbors, and the connections
among them? We need to perform a graph exploration – or graph
traversal. There are two main ways to do it: Depth First Search (DFS)
and Breadth First Search (BFS).
Depth & Breadth First
In Depth First Search (DFS), you start by picking a root node. Then
you put its neighbors in a Last-In-First-Out queue. You pick the last
neighbor you added (you “pop” the queue) and you perform the
same operation: you add its neighbors to the queue, making sure you
don’t add nodes you already explored. You continue until you have
explored all nodes in the graph. Figure 13.1(a) provides an example,

<!-- p.192 -->
192
the atlas for the aspiring network scientist
3 3
4 1
4 0
3 9
3 8
3 7
3 5
1 2
2 7
1 9 2 2
2
1
2 3
2 0
2 9
2 8
1 3
1 0
3
3 2
9
2 4
1 1
2 1
3 0
1 4
3 6
3 4
1 8
4
1 7 2 5
3 1
2 6
1 6
8 1 5
7
6
5
(a) DFS
3 5
4 1
4 0
3 9
3 8
3 7
3 6
5
3
6
2
4
1
9
8
1 1
1 0
1 3
1 2
7
2 4
1 7
2 2
1 8
2 1
2 3
1 9
1 6
1 5
2 0
1 4
3 1
3 4
3 2 3 3
3 0
2 9
2 7 2 8
2 6
2 5
(b) BFS
Figure 13.1: Exploring a graph
by DFS and BFS. In both cases, I
label each node with the order
in which it gets explored. I use
the node color to encode the
same information, from light
(early explored) to dark (late
explored).
showing the exploration order. Since you’re using a Last-In-First-Out
queue, the very first neighbor of the root node will be the last node to
be explored – unless you encounter it again as the neighbor of some
other node down the exploration tree, of course.
Breadth First Search (BFS) is practically speaking the exact same
algorithm as DFS, with a tiny change. Rather than putting the neigh-
bors of the root node in a Last-In-First-Out queue, you put them into
a First-In-First-Out queue. This changes fundamentally the way you
explore the graph: you explore all neighbors of the root node before
passing to the first neighbor of the first neighbor of the root node.
Figure 13.1(b) provides an example, showing the exploration order.
DFS tends to make a gradient over followed paths until it back-
tracks because it explored the entire neighborhood – in the example
from Figure 13.1(a) it backtracks, for instance, from the eighth ex-
plored node back to the third explored node. BFS tends to make a
gradient from the origin node to the farthest nodes in the network.
Random Node/Edge Access
In day to day computing, you might find yourself exploring the
graph in two other ways. These are dependent on the way we store
graphs on a computer’s hard disk. We can call these two methods
random edge access and random node access.
Random edge access is when you read the file containing your
graph one line at a time, and each line contains an edge. We call this
type of graph storing format an “edge list”, because it’s a list of one
edge per line. In this case, you may or may not have sorted the edges
in a particular way, but the baseline assumption is that they’re in a
random order. See Figure 13.2(a) for an example.
Random node access is the same, but the file records, in each
line, the complete list of a node’s neighbors. We call this type of

<!-- p.193 -->
shortest paths
193
Src
Trg
1
2
2
4
5
3
1
3
4
5
(a) Edge list.
Node
Neighbors
1
2, 3
2
1, 4
5
3, 4
3
1, 5
4
2, 5
(b) Adjacency list.
Figure 13.2: Two different ways
to store graphs on disk.
1 Shimon Even. Graph algorithms.
Cambridge University Press, 2011
2 Edward F Moore. The shortest path
through a maze. In Proc. Int. Symp.
Switching Theory, 1959, pages 285–292,
1959
3 Konrad Zuse. Der Plankalkül. Num-
ber 63. Gesellschaft für Mathematik und
Datenverarbeitung, 1972
graph storing format an “adjacency list”, because it’s a list of the
adjacencies of one node per line. Also in this case, you may or may
not have sorted the nodes – and their neighbors – in a particular way,
but the baseline assumption is that they’re in a random order. See
Figure 13.2(b) for an example.
13.2
Finding Shortest Paths
Recall that in Chapter 10 we have defined the length of a walk and of
a path as the number of edges one crosses to complete the walk/path.
The concept of length is crucial when we want to talk about optimal-
ity – which is to find the shortest (smallest length, fewest edges used)
path between nodes u and v.
The problem of exploring the graph via BFS or DFS is that they
are not optimal, they cannot find the “best” (shortest) way to go
from v to u. Well, they can, but only in very specific cases under very
specific assumptions. For instance, BFS finds shortest paths only for
undirected unweighted graphs. This can be useful, for instance, to
find the shortest path out of a maze1,2,3. But we still need a better,
more general way.
To see why finding “best paths” is important, suppose you have
to deliver a letter to a person, as I show in Figure 13.3. If you know
them, no problem: you just give it to them. What if you don’t? You
might know one of their friends, and pass through them. Or you
might know that one of your friends knows one of theirs. But if
none of this is true, you have to know the shape of the entire social
network – the part in gray in the figure – and discover what’s the
least amount of people you have to bother to get your letter to the
recipient. This we call the “shortest path problem” in networks.
The formal specification of the shortest path problem is the follow-
ing. You’re given a start node v and a target node u. You have to find
the path going from v to u crossing the fewest possible number of
edges. Figure 13.4 provides a visualization of a shortest path between
two nodes. In fact, the figure highlights a feature of this problem: it
provides not one but two solutions. That is because, in unweighted
undirected graphs, it is quite common to find multiple shortest paths
