# IV Centrality > Shortest Paths > Finding Shortest Paths

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 193-198. Cite as [Atlas/101_finding_shortest_paths.md p.N].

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

<!-- p.194 -->
194
the atlas for the aspiring network scientist
Figure 13.3: A vignette rep-
resenting the problem of
delivering a letter through
acquaintances: how do you
know the best path is at the
top since you’re unaware of the
existence of the people in gray?
(a)
(b)
Figure 13.4: Finding the short-
est path – edges colored in
purple – between the start node
(in blue) and the target node (in
green). Note that (a) and (b) are
both valid shortest paths which
have the same length.
between a given origin-destination pair. In other words, the solution
to the shortest path problem is not necessarily unique.
This is for the case of undirected, unweighted networks. If you
have directed networks you obviously have to respect the edge direc-
tions – see Figure 13.5(a). If you have weighted networks, you might
want to minimize the weight (as in Figure 13.5(b)), assuming that the
edge weight represents its traversal cost. If your edge weights repre-
sent proximities rather than costs, for instance they are the capacity
of a trait of road as explained in Section 6.3, you’d do the opposite.
How do we find the shortest path? Depending on the properties
(a)
2
4
1
2
1
2
4
3
2
1
5
4
3
1
3
3
(b)
Figure 13.5: Finding the short-
est path – edges colored in
purple – between the start node
(in blue) and the target node (in
green). (a) Directed network. (b)
Weighted network, where edge
weights represent the cost of
traversal.

<!-- p.195 -->
shortest paths
195
2
BFS
Dijkstra*
Dijkstra*
Floyd-
Warshall
Floyd-
Warshall
Floyd-
Warshall
Figure 13.6: A quick refer-
ence of the most well known
algorithms used to solve spe-
cific shortest path problems.
Columns (from left to right):
simple, weighted, directed.
Rows (top to bottom): single-
origin, all pairs shortest path.
Dijkstra is marked with a star
because variants of the base
algorithm can outperform it in
special cases and they are used
in most real world scenarios.
4 Edsger W Dijkstra. A note on two
problems in connexion with graphs.
Numerische mathematik, 1(1):269–271,
1959
5 For example, if the current node u is
at distance of 6 from the source, and
the edge connecting it with a neighbor
v has length 2, then the distance to v
through u is 6 + 2 = 8. If you previously
marked v with a distance greater than 8,
you will change it to 8. Otherwise you
will keep the current value.
of the graph (e.g. direct/undirected, weighted/unweighted), there
are different algorithms for finding shortest paths. We also need to
know if we just want to find a path from v to u (single-origin single-
destination shortest path), or from v to all other nodes (single-origin
shortest path), or between every single pair of nodes.
Figure 13.6 provides you with a quick reference on which algo-
rithm to use given each use case. For instance, as mentioned before, if
you have an undirected unweighted network and you are interested
in single-origin shortest paths, you can find them by performing a
simple BFS exploration.
If you still have a single-origin in mind but your network contains
directions and/or weights, you’ll probably use one of the many
flavors of the classical Dijkstra’s algorithm4. Dijkstra’s algorithm
works as follows. You start by your origin, which you mark as you
“current node”.
1. You look at all the unvisited neighbors of the current node and
calculate their tentative distances through the current node.
2. Compare this tentative distance to the current assigned value and
assign the smallest one.5
3. When you are done considering all of the unvisited neighbors of
the current node, mark the current node as visited. You will never
check a visited node twice.
4. If the current node, the one you’re marking as visited, is the
destination node, you can stop. Otherwise, you can continue by
selecting the unvisited node that is marked with the smallest
tentative distance, as your new current node. Then go back to step
1.
I cannot include in the book the best visual representation of the

<!-- p.196 -->
196
the atlas for the aspiring network scientist
6 https://upload.wikimedia.org/
wikipedia/commons/5/57/Dijkstra_
Animation.gif
7 Robert B Dial. Algorithm 360: Shortest-
path forest with topological ordering
[h]. Communications of the ACM, 12(11):
632–633, 1969
8 Ravindra K Ahuja, Kurt Mehlhorn,
James Orlin, and Robert E Tarjan.
Faster algorithms for the shortest path
problem. Journal of the ACM (JACM), 37
(2):213–223, 1990
9 Rajeev Raman. Recent results on the
single-source shortest paths problem.
ACM SIGACT News, 28(2):81–87, 1997
10 Mikkel Thorup. On ram priority
queues. SIAM Journal on Computing, 30
(1):86–109, 2000
11 Bernard Roy. Transitivité et connexité.
Comptes Rendus Hebdomadaires Des
Seances De L Academie Des Sciences, 249
(2):216–218, 1959
12 Stephen Warshall. A theorem on
boolean matrices. Journal of the ACM
(JACM), 9(1):11–12, 1962
13 Robert W Floyd. Algorithm 97:
shortest path. Communications of the
ACM, 5(6):345, 1962
14 Bernard Roy, who actually discovered
the algorithm first, for mysterious
reasons gets no naming rights.
Dijkstra algorithm I know, because it is an animated GIF6.
Faster variations of the Dijkstra algorithm7,8,9,10 use clever data
structures and a few optimizations – often under assumptions about
the edge weights – that are of no interest here.
The only other algorithm in the hall of fame of shortest path
algorithms we consider here is Floyd-Warshall11,12,13,14. That is
because it is the most used algorithm for the all-pairs shortest path
problem, when you’re not limiting yourself to a single origin and/or
a single destination – or to specific constraints on topology and/or
edge weights. The algorithm uses recursive programming which, to
this day, I still consider borderline magic.
Suppose you have a function sp(u, v, K) that calculates the shortest
path between u and v using only nodes in the set K. K is a special
set, it contains all nodes of the network with id equal to or lower
than K. Obviously, if K = 0, then it is an empty set. Then sp(u, v, 0)
simply returns the weight of the edge between u and v – if they are
connected –, because we’re not using any node in the path:
sp(u, v, 0) = Auv.
If K > 0 it means that we are adding a node as a possible member
of the shortest path. When we do it, either of two things can happen:
(i) adding the extra node allowed us to find a better (shorter) path, or
(ii) it didn’t. So:
sp(u, v, K) = min(sp(u, k, K) + sp(k, v, K), sp(u, v, K −1)).
2
1
3
6
1
8
2
3
4
1
(a) Input
1
8
3
6
1
2
1
4
1
2
1
3
3
3
2
2
4
4
(b) K = 0
1
3
2
2
3
1
4
2
2
4
(c) K = 2
1
1
2
1
1
1
2
2
3
3
4
1
(d) K = 3
Figure 13.7: (a) The input for
the Floyd-Warshall algorithm.
(b-d) The temporary short-
est paths at each step of the
algorithm.
Figure 13.7 shows an example run. Figure 13.7(a) is an hypothet-
ical input. At the first step, K = 0, we can only consider directly
connected origins and destinations, setting the edge weights as the
length – Figure 13.7(b). For K = 1 (not pictured) nothing happens:

<!-- p.197 -->
shortest paths
197
node 4 cannot use node 1 to go anywhere, because their edge is very
costly, and nodes 2 and 3 have low cost connections to node 1, but
they are already directly connected by the minimum weight in the
network. For K = 2 (Figure 13.7(c)) we’re also allowed to use node 2
for our paths. Both node 1 and node 3 use it to get to node 4, given
that their direct connection to node 4 is costly. For K = 3 (Figure
13.7(d)) we can also use node 3 in our paths. The path 1 →3 →2 is
the sum of two paths we already know from Figure 13.7(b): 1 →3
an 3 →2. It costs less than 1 →2, so we select it. To go from node 1
to node 4 we sum two paths we already know: 1 →3 (from Figure
13.7(b)) and 3 →2 →4 (from Figure 13.7(c)). We discover then that
the actual distance between the nodes 1 and 4 is four, rather than five
– as we though in Figure 13.7(c) – or eight – as we though in Figure
13.7(b).
2
-1
2
1
(a)
2
1
2
-1
(b)
2
1
2
1
-2
(c)
Figure 13.8: (a) A weighted net-
work with negative weights
which results in degener-
ate shortest paths – in blue –
over preferred non-shortest
paths – in green. (b) A directed
weighted network with negative
weights but without the infinite
negative weight problem. (c) A
directed weighted network with
negative cycles.
A final word about negative weights. As presented earlier, there’s
no shame if your network contains them (see Section 6.3). However,
you need to be careful when computing shortest paths. The reason
is evident, as one can see from Figure 13.8(a). The problem with
negative weights is that we might think that it is trivial to find a
shortest path (in green in the figure), but by going back and forth
over a negative weight we can find an equivalent path. At that point,
we can be stuck in an infinite loop of shorter and shorter paths
without ever reaching the destination (in blue in the figure).
Directed networks can allow negative weights, because you’re not
allowed to follow the edge against its direction, as in Figure 13.8(b).
However, if there is a negative cycle – see Figure 13.8(c) – you are in
the same situation as before. A negative cycle is a cycle whose total
edge weight sum is lower than zero.
If you’re writing shortest path algorithms, you have to take care
of these situations. Usually, you have to explicitly say that you’re
looking for paths, not walks. In paths, you cannot re-use the same
edge twice (see Chapter 10), no matter how cool it would make your
path length.

<!-- p.198 -->
198
the atlas for the aspiring network scientist
13.3
Path Length Distribution
Just like with the degree, knowing the length distribution of all
shortest paths in the network conveys a lot of information about its
connectivity. A tight distribution with little deviation implies that all
nodes are more or less at the same distance from the average node in
the network. A spread out distribution implies that some nodes are
in a far out periphery and others are deeply embedded in a core.
Path Length
# Paths
Figure 13.9: The path length
distribution (left) of a graph
(right). Each bar counts the
number of shortest paths of
length one, two and three,
which is the maximum length
in the network.
To generate a path length distribution you perform the same
operation you used to get the degree distribution: you have the path
length on the x axis and the number of paths of a given length on
the y axis. See Figure 13.9 for an example. I’m not going to go on
a tangent on log-log spaces and power laws like last time because
usually path lengths distribute quasi-normally: you’ll find a lot of
classical bell shapes.
Some values in the distribution are fixed. For instance, the number
of paths of length one is twice the number of edges, because each
edge is used for two paths of length one (u →v, and v →u). It goes
without saying that things are different in directed networks. The
number of total shortest paths is |V|(|V| −1), because each origin
has to reach each destination, minus one because we don’t count the
paths of length zero, from the origin to the origin.
Diameter
The rightmost column of the histogram in Figure 13.9 is important.
It records the number of shortest paths of maximum length. These
are the “longest shortest paths”. Since this is an important concept,
such a long mouthful name won’t do. We’re busy people and we
got places to be. So we use a different name for them or, to be more
precise, to their length. We call it the diameter of the network.
Why do we care about the diameter? Because that’s the worst case
