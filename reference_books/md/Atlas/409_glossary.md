# XIV Useful Resources > Glossary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 789-799. Cite as [Atlas/409_glossary.md p.N].

<!-- p.789 -->
54
Glossary
A
Actor: The entity to which nodes in different layers in a multilayer
network refer to. It can be considered as the connected component
formed when using exclusively inter-layer couplings.
Acyclic Graph: See Tree.
Adjacency Matrix: A matrix where each row and column correspond
to a node in the graph. The Auv entry of the matrix is one if nodes u
and v are connected, zero otherwise.
Adjusted Mutual Information: A uniform random variable will have
some mutual information with a non-random variable. In AMI, by
definition, if there is no relation between the two variables the result
will be zero. Thus, AMI is mutual information adjusted for chance.
Arborescence: A directed tree in which all nodes have in-degree of
one, except the root, which has in-degree of zero.
Arborescence Forest: A graph with multiple weakly connected com-
ponents, each one of them being an arborescence.
Assortativity: The tendency of nodes to connect with other nodes
carrying similar attributes. Synonym of homophily.
Arc: See Edge.
Average Path Length: The sum of the lengths of all shortest paths in a
network over the total number of such paths.

<!-- p.790 -->
790
the atlas for the aspiring network scientist
B
Balanced Graph: A directed graph whose in- and out-degree se-
quences are the same.
Betweenness Centrality: Normalized number of shortest paths pass-
ing through the node.
Biclique: A clique in a bipartite network.
Bipartite Network: A network with two types of nodes and whose
edges can only connect two nodes of different type.
Breadth First Search: The exploration of a graph by exploring all
neighbors of a node before moving on the the neighbors of the next
node.
C
Chain: A set of nodes that can be ordered, and each node is con-
nected only to its predecessor – except the first node – and its succes-
sor – except the last node.
Clique: A set of nodes where all possible edges are present, i.e. each
node in a clique is connected with each other node in the same clique.
Closeness Centrality: Normalized inverse of the average shortest path
length from a node to all other nodes in the network (or connected
component).
Commute Time: the expected length of a random walk starting from
node u and coming back to u.
Complement Graph: given a graph G, its complement is a graph
where we remove all edges from G and we connect all pairs of nodes
that were not connected in G.
Complement of the Cumulative Distribution: A plot telling you the
fraction of points with value equal to or greater than x.
Connected Component: The maximal (sub)set of nodes in a network
that can all reach each other through walks.
Connected Network: A network composed by a single connected
component.

<!-- p.791 -->
glossary
791
Connection: see Edge.
Convex Network: A network whose all connected subgraphs are
convex, i.e. a tree of cliques.
Convex Subgraph: A subgraphs that contains all shortest paths
existing in the main network between its nodes.
Coupling Strategy: The way nodes belonging to the same actor
connects to each other across layers in a multilayer network. Example:
clique, chain, star.
Cumulative Distribution: A plot telling you the fraction of points
with value lower than x.
Cycle: A path in which the starting and ending node is the same.
Cyclic Graph: A graph containing at least a cycle.
D
Degree: The number of edges a node has.
Degree Matrix: A matrix whose diagonal entries are the degrees
of the corresponding nodes and the rest of the matrix is filled with
zeros.
Depth First Search: The exploration of a graph by exploring as far as
possible along a branch before backtracking.
Diameter: The length of the longest shortest path in a network.
Digraph: See Directed Graph.
Directed Acyclic Graph: A directed graph which does not contain a
cycle.
Directed Cyclic Graph: A directed graph containing a cycle.
Directed Edge: A non-reciprocal edge, which implies a relationship
that is not symmetric.
Directed Graph: A graph containing directed edges.
Directed Tree: A directed graph which would not contain a cycle
even if we were to ignore edge directions.

<!-- p.792 -->
792
the atlas for the aspiring network scientist
Disassortativity: The tendency of nodes to connect with nodes with
unlike attributes. Opposite of homophily.
Dynamic Network: A network whose edges can become active
and/or inactive at different moments in time, usually represented as
edge attributes.
E
Edge: The interaction between two nodes, usually represented as a
pair of nodes.
Effective Resistance: the electric resistance between two points in an
electric circuit (represented by nodes in G) assuming each edge in G
is a 1 Ohm resistor.
Ego Network: A network focused on a node (ego). It contains the ego
node, all his neighbors, and all the connections between these nodes.
Eigenvalue: Given a matrix A, an eigenvalue of A is the scaling factor
of one of its eigenvectors, i.e. if Av = λv for some vector v, then λ is
an eigenvalue of A.
Eigenvector: Given a matrix A, an eigenvector of A is a special vector
that only changes its length – but not its direction – when multiplied
to A, i.e. if Av = λv for some value λ, then v is an eigenvector of A.
F
Fiedler Vector: The second smallest eigenvector of the Laplacian.
Forest: A network composed by more than one connected compo-
nent, each one of them being a tree.
G
Giant Connected Component: In real world networks, the largest
component which holds the majority of the nodes of a network.
Graph: A set of nodes connected by a set of edges.
H
Hairball: Incoherent ball of nodes and edges, typical result of a
naive visualization of a network too large and dense to be spread

<!-- p.793 -->
glossary
793
out in a two dimensional plane. Also known as ridiculogram or
spaghettigraph.
Heterogeneous Network: A network with multiple node and edge
types.
Heterophily: The tendency of nodes to connect to nodes with unlike
attributes. Synonym of disassortativity.
Hitting Time: the expected length of a random walk starting from
node u and visiting v for the first time.
Homophily: The tendency of nodes to connect to other nodes with
the same or similar attributes. Synonym of assortativity.
Hub: A central node with many connections.
Hyperedges: Edges that can connect more than two nodes at the
same time.
Hypergraph: A graph containing hyperedges.
I
Identity Matrix: A matrix with ones on the diagonal and zeros every-
where else.
In-Component: A weakly connected component in a directed graph
whose paths can reach a strongly connected component but will
never reach back.
Incidence Matrix: A matrix with nodes on the rows, edges on the
columns, and whose non-zero entries report to which edges a node is
connected.
Induced Subgraph: a subgraph of an original graph formed from a
subset of the vertices of the graph and all of the edges connecting
pairs of vertices in that subset.
Interlayer Coupling: In a multilayer network, the special connections
connecting the nodes belonging to the same actor.
Isolated Node: a node with zero degree.

<!-- p.794 -->
794
the atlas for the aspiring network scientist
K
k-Clique: A clique of k nodes.
k-core: Set of nodes that have a minimum degree of k, once you recur-
sively remove from the network all nodes that have k −1 connections
or fewer.
L
Laplacian: The matrix obtained subtracting the adjacency matrix
from the degree matrix.
Lattice: A simple graph in which nodes are uniformly distributed in
a n-dimensional space and they connect with a given number of their
nearest neighbors.
Leaf Node: A node with degree equal to one.
Left Eigenvector: An eigenvector obtained multiplying the matrix
from the left. If vA = vλ, the v is a left eigenvector of A, in contrast
with right eigenvectors.
Line Graph: The graph that represents the adjacencies between edges
of an undirected graph: each edge of the original graph is a node in
the line graph, and two nodes in the line graph connect if they have a
node in common in the original graph.
Link: See Edge.
M
Maximal Clique: A clique in a network to which you cannot add any
nodes and still obtain a clique.
Maximum Spanning Tree: A spanning tree of a weighted graph
which has the highest edge weight sum of all spanning trees for that
graph.
Metapath: A path in a heterogeneous network, including nodes of
different types.
Minimum Spanning Tree: A spanning tree of a weighted graph
which has the lowest edge weight sum of all spanning trees for that
graph.

<!-- p.795 -->
glossary
795
Multidimensional Network: A network with multiple edge types. A
subtype of multilayer networks.
Multigraph: A graph in which there can be multiple parallel edges
between the same two nodes.
Multilayer Network: A network in which nodes can connect to each
other with different types edges, and can have multiple identities.
Multipartite Network: A network with two or more node types, and
whose edges can only be established between nodes of unlike type.
Multiplex Network: A network with multiple edge types. A subtype
of multilayer networks.
Mutual information: A relatedness measure between two random
variables, namely the number of bits of information you obtain about
a random variable if you know the other one.
N
n, m-Clique: A biclique with n nodes of type 1 and m nodes of type 2.
Neighbor: A node directly connected to your focus node by an edge.
Node: The fundamental interacting unit of a graph. In a social net-
work, it will be a person. In the Internet network, it will be a router.
Normalized Mutual information: Equivalent to Mutual Information,
normalized so that it takes values between zero and one.
O
Out-Component: A weakly connected component in a directed graph
which can receive paths from a strongly connected component but
cannot reach it back.
P
Parallel edges: Two (or more) edges established between the same
pair of nodes.
Path: A walk with no repeating nodes.

<!-- p.796 -->
796
the atlas for the aspiring network scientist
Planar Graph: A graph you can draw on a 2D plane without inter-
secting any edges.
Probabilistic Network: a network whose edges have probabilities of
existing.
R
Reverse Graph: the reverse graph of directed graph G is another
directed graph where we flip all edge directions.
Ridiculogram: see Hairball.
Right Eigenvector: An eigenvector obtained multiplying the matrix
from the right. If Av = λv, the v is a right eigenvector of A, in
contrast with left eigenvectors.
S
Self-loop: An edge connecting a node with itself.
Simple Path: See Path.
Simplicial Complex: A set of nodes whose connections to each other
are part of a single high-order structure. Similar to hyperedges, with
the constraint of being embedded in a geometric space.
Singleton: see Isolated Node.
Spaghettigraph: See Hairball.
Spanning Tree: A subgraph that is a tree and includes all of the
nodes of its parent graph.
Square: A cycle of four nodes and four edges.
Star: A set of nodes with one acting as a center connected to all other
nodes in the star. All other nodes have only one connection, to the
star’s center.
Stationary Distribution: The probability of ending in a node after a
random walk of infinite length, equivalent to the degree for undi-
rected networks.
Stochastic Adjacency: A normalized adjacency matrix, whose rows
have been divided by their sum.

<!-- p.797 -->
glossary
797
Strongly Connected Component: A component in a directed graph
that contains paths from any node of the component to any other
node of the component, respecting edge directions.
Subgraph: A graph whose sets of nodes and edges are completely
included in the node and edge sets of another graph.
T
Temporal Network: See Dynamic Network.
Tree: A graph containing no cycles.
Triad: A connected graph with three nodes and two edges.
Triangle: A connected graph with three nodes and three edges.
Tripartite Network: A network with three node types and whose
edges can only be established between nodes of unlike type.
U
Undirected Network: A network whose edges are all without direc-
tion, i.e. all connections are symmetric.
Uniform Hypergraph: A hypergraph containing hyperedges with the
same cardinality – i.e. each hyperedge contains the same number of
nodes.
Unipartite Network: A network with only one node type, without
restrictions on how nodes connect – in direct contrast with a bipartite
network.
Unweighted Network: A network whose edges have no weight – or
where all weights are equal to one. In direct contrast with a weighted
network.
V
Vertex: See Node.
W
Walk: A sequence of nodes. Two consecutive nodes in the sequence
must be adjacent.

<!-- p.798 -->
798
the atlas for the aspiring network scientist
Weakly Connected Component: A component in a directed graph
that contains paths from any node of the component to any other
node of the component, but only if we ignore edge directions.
Weighted Adjacency: An adjacency matrix which is not binary. Each
cell contains the weight of its corresponding edge.
Weighted Edge: An edge with quantitative information, determining
its strength.
Weighted Network: A network containing weighted edges.

<!-- p.799 -->
55
Most Common Abbreviations
A
A: Adjacency matrix.
AMI: Adjusted Mutual Information.
APL: Average Path Length.
APLv: The Average Path Length of paths starting from node v.
AUC: Area Under the (ROC) Curve, a common way to estimate
prediction performance.
B
BFS: Breadth First Search.
C
C: The commute time matrix, Cu,v = Hu,v + Hv,u, with H being the
hitting time matrix.
CC: Global Clustering Coefficient.
CCavg: Average Clustering Coefficient of the network, the average of
CCv for all vs in the network.
CCv: Local Clustering Coefficient of node v.
CCDF: Complement of the Cumulative Distribution Function.
CDF: Cumulative Distribution Function.
