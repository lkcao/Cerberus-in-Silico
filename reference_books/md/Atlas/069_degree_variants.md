# III Simple Properties > Degree > Degree Variants

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 136-141. Cite as [Atlas/069_degree_variants.md p.N].

<!-- p.136 -->
136
the atlas for the aspiring network scientist
7 Frank Harary, Robert Zane Norman,
and Dorwin Cartwright. Structural
models: An introduction to the theory of
directed graphs. Wiley, 1965
8 Jørgen Bang-Jensen and Gregory Z
Gutin. Digraphs: theory, algorithms and
applications. Springer Science & Business
Media, 2008
9.1
Degree Variants
Of course, the degree definition I just gave only makes sense in the
world of undirected, unweighted, unipartite, monolayer networks.
We had two whole chapters detailing when such a simple model
doesn’t work in complex real scenarios. We need to extend the
definition of degree to take into account all different graph models
we might have to deal with.
Directed
As we saw in Section 6.2, edges can have a direction, meaning that
the edge going from u to v doesn’t necessarily point back from v to
u. Such is life. In directed graphs you can keep counting the degree
as simply the number of connections of a node, but there is a more
helpful way to think about it. You might want to distinguish the
people who send a lot of connections – but don’t necessarily see
them reciprocated –, and those who are the target of a lot of friends
requests – whether they accept them or not.
1
1
2
1
0
(a)
2
1
0
0
2
(b)
Figure 9.3: (a) A network where
I labeled each node with its
in-degree. (b) A network where
I labeled each node with its
out-degree.
So we split the concept in two parts, helpfully named in-degree
and out-degree7,8. As one can expect, the in-degree is the number of
incoming connections. If we represent a directed edge as an arrow,
the in-degree is the number of arrow heads attached to your node.
See Figure 9.3(a) for a helpful representation. The out-degree is the
number of outgoing connections, the number of arrow tails attached
to your node. I show the out-degree of the nodes in my example in
Figure 9.3(b).
A directed graph’s degree sequence is now a list of tuples. The
first element of the tuple tells you the indegree, while the second

<!-- p.137 -->
degree
137
9 Alain Barrat, Marc Barthelemy, Ro-
mualdo Pastor-Satorras, and Alessandro
Vespignani. The architecture of complex
weighted networks. Proceedings of the
national academy of sciences, 101(11):
3747–3752, 2004a
10 Tore Opsahl, Filip Agneessens, and
John Skvoretz. Node centrality in
weighted networks: Generalizing
degree and shortest paths. Social
networks, 32(3):245–251, 2010
element tells you the outdegree. Or you can have two sequences, but
you need to make sure that the nth positions of the two sequences re-
fer to the same node. If the two sequences are the same, meaning that
every node has the same in- and out-degree, we have a “balanced”
graph.
Weighted
Most of the time, people do not change the definition of degree when
dealing with weighted networks. Many network scientists like how
the standard definition works in weighted graphs, and keep it that
way. The degree is simply the number of connections a node has.
3
5
3
1
2
3
8
3
1 0
4
Figure 9.4: A weighted network
where I labeled each edge with
its weight and each node with
its weighted degree.
Other people don’t9. In the case of weighted networks, one might
be interested in the total weight incident into a node. We would call
such quantity the “weighted degree” or “node strength”10. Node
strengths are key concepts in investigating propagating failures on
networks (Section 22.3) and in some network backboning techniques
(Section 27.5).
Node strengths work exactly how you would expect them to do: to
get v’s weighted degree you sum the weights of all the edges incident
to v. Figure 9.4 shows an example. The advantage of this definition
is that it reduces to the classical degree definition if your network is
unweighted – that is to say that all of G’s edge weights are equal to
one.
By separating the unweighted count of connections (degree) from
the weighted sum of connections (weighted degree), we capture two
distinct notions of connectivity. One can have a node with enormous
strength but low degree – a core router on the internet with few high-
bandwidth connections – and a “peripheral” router on your street –
which has a large number of low-bandwidth connections.
The reasons to do so are many. For instance, if you’re looking a
road graph, each edge represents a trait of road. It might be weighted
with the number of cars passing through it per unit of time. Nodes,
in this case, are road intersections. A weighted degree will tell you
how many cars per unit of time want to clear that particular intersec-

<!-- p.138 -->
138
the atlas for the aspiring network scientist
11 Armen S Asratian, Tristan MJ Denley,
and Roland Häggkvist. Bipartite
graphs and their applications, volume 131.
Cambridge University Press, 1998
tion. If the number is too high, you might be in trouble!
Bipartite
The bipartite case doesn’t need too much treatment: the degree is
still the number of connections of a node. It doesn’t matter much
that for V1 nodes it is gained exclusively via connections to V2 nodes
and viceversa. However, there’s a little change when one uses a
matrix representation that it’s worthwhile to point out. Assuming
A as a binary adjacency matrix (not stochastic), in the regular case
the degree is the sum of the rows: the sum of first row tells you the
degree of the first node, and so on.
(a) A
(b) AT
Figure 9.5: Calculating the
degree of a bipartite network
via its adjacency matrix A and
its transpose AT. The first V1
node has degree equal to two
(the sum of the first row is two).
The first V2 node has degree
equal to one, which you can
calculate either by summing
the first column of A, or by
summing the first row of AT.
In a bipartite network that will only tell you the degree of the V1
nodes. You won’t know anything about the V2 nodes if you only look
at row sums. You can fix the problem in two, equivalent, ways. You
can either looking at the column sums, or you can look at the row
sums of AT, the transpose of A. AT’s rows are A’s columns and vice
versa, so the equivalence between these two approaches should be
self-evident – if it isn’t, try to play with Figure 9.5.
Just like directed graphs, also bipartite graphs have two degree
sequences, one for V1 nodes and the other for V2 nodes. They both
sum to the same value: |E|, implying that, in this case, you can have
an odd number of odd degree nodes in each node type11.
Multigraph
When I introduced the degree I said that it can be the number of a
node’s connections or the number of its neighbors. These two were
assumed to be interchangeable, because each edge in a simple graph
will bring you to a distinct neighbor. Say that ku is u’s degree, and
Nu the set of its neighbors. In a simple graph, ku = |Nu| – assuming
there are no self-loops or, if there are, that Nu can contain u itself.
That is not the case in a multigraph. Since we allow parallel edges,
you can follow two distinct connections and end up in the same
neighbor. So we need to solve this ambiguity. The way I saw most
commonly accepted is to keep the degree (ku) as the number of

<!-- p.139 -->
degree
139
12 Michele Berlingerio, Michele Coscia,
Fosca Giannotti, Anna Monreale, and
Dino Pedreschi. Multidimensional
networks: foundations of structural
analysis. WWW, 16(5-6):567–593, 2013a
13 Manlio De Domenico, Albert Solé-
Ribalta, Emanuele Cozzo, Mikko Kivelä,
Yamir Moreno, Mason A Porter, Sergio
Gómez, and Alex Arenas. Mathematical
formulation of multilayer networks.
Physical Review X, 3(4):041022, 2013
14 Federico Battiston, Vincenzo Nicosia,
and Vito Latora. Structural measures for
multiplex networks. Physical Review E,
89(3):032804, 2014
connections of a node. The number of neighbors of a node (|Nu|) will
be just that: the number of neighbors. So, in a multigraph ku̸ = |Nu|
or, to be more precise, ku ≥|Nu|.
Multilayer
The multilayer case is possibly the most complex of them all. At first,
it doesn’t look too bad. The degree is still the number of connections
a node has. Then you realize that there are some connections you
shouldn’t count. For instance, no one – that I know of – counts the
interlayer coupling connections as part of the degree. It’s easy to
see why: these are not connections that lead you to a neighbor in a
proper sense. They lead you to... a different version of yourself.
Figure 9.6: Should we really say
that the degree of this isolated
node is ten just because there
are five layers in the network
and we couple them with each
other? Eight out of ten cats say
“no”.
Even if we want to ignore this quirk, counting these connections
won’t really give you meaningful information. If you have a one-
to-one multilayer network in which all nodes are part of all layers,
they are all going to have the same number of inter-layer couplings.
Sometimes, this number can be quite high. If you have five layers
and you connect all identities of the same actor across layers, you
effectively have a clique (see Section 12.3) of inter-layer couplings.
If you count those as part of the degree, this actor would have a
degree starting from ten – as I show in Figure 9.6 –, which would
be unreasonable. You could have fewer inter-layer coupling using
different coupling strategies, but that wouldn’t change the substance.
Since each layer is a network on its own, it is natural to want to
have a measure telling us the degree of a node in a particular layer.
So an actor can have many degrees: one per layer, and a general one,
which we can define as the sum of each layer’s degree. However,
things can get complicated with a many-to-many mapping. In that
case, the actor can “own” more than one node in a layer. Each node
has its own degree, but how much do they contribute to the actor’s
degree? The answer might vary, depending on what you’re interested
in calculating.
One can also combine layers to do all sorts of interesting stuff.
I’m going to give you some examples from a paper of mine12, with
the caveat that the space of actual possibilities is much vaster than
this13,14. What follows is also very related to the multilayer concept

<!-- p.140 -->
140
the atlas for the aspiring network scientist
u
Figure 9.7: A multigraph rep-
resentation of a multilayer net-
work with one-to-one mapping,
where the edge color encodes
layer in which it appears.
15 Manlio De Domenico, Albert Solé-
Ribalta, Elisa Omodei, Sergio Gómez,
and Alex Arenas. Ranking in inter-
connected multilayer networks reveals
versatile nodes. Nature communications, 6:
6868, 2015d
16 Manlio De Domenico, Albert Solé-
Ribalta, Sergio Gómez, and Alex
Arenas. Navigability of interconnected
networks under random failures.
Proceedings of the National Academy of
Sciences, 111(23):8351–8356, 2014
17 Federico Battiston, Vincenzo Nicosia,
and Vito Latora. Efficient exploration
of multiplex networks. New Journal of
Physics, 18(4):043035, 2016
of “versatility”: the ability of a node to be a relevant central node in
different layers15,16,17.
Consider Figure 9.7. Let’s call u the bottom node, the one with two
orange edges, a blue and a purple one. We can see that its degree
is four (four edges), and its neighbor set is of size three: u has three
neighbors, |Nu| = 3.
Now, we can count the size of the neighbor set per layer too, or
Nu,l. In the orange layer u has two neighbors (|Nu,l| = 2), in the blue
and purple one it has only one (|Nu,l| = 1). There is a difference
between the neighbors in the orange layer and the ones in the other
layers. If u wants to communicate with them, it has to use the orange
layer: there is no alternative. On the other hand, if the blue layer
were to disappear, u could still use the purple one, and vice versa.
This observation is at the basis of the definition of the “exclusive
neighbor” set, or NXOR. Given a node u and a layer l, the NXOR
u,l
contains those neighbors of u that can be reached exclusively via l. If
there is an alternative path, those neighbors are not part of NXOR
u,l
. So
|NXOR
u,l
| = 2, if l is the orange layer, but |NXOR
u,l
| = 0 in the other two
cases. So the exclusive neighbor gives us a rather intuitive measure:
how many neighbors would u lose if layer l were to disappear?
We can use Nu,l and NXOR
u,l
to establish some generalized degree
definitions, establishing the importance of l for u. For instance, the
Layer Relevance of l for u is the fraction of u’s neighbors that u can
reach through l, or |Nu,l|/|Nu|. In Figure 9.7 that’s 2/3 for the orange
layer, and 1/3 for both the blue and the purple layers. The exclusive
variant of Layer Relevance is the fraction of u’s neighbors that u can
reach through l and l alone: |NXOR
u,l
|/|Nu|. In Figure 9.7 that’s still
2/3 for the orange layer, but it turns to zero for both the blue and the
purple layers.
We can also have a normalized version of Layer Relevance such
that it always sums to one for all nodes. In this version, for every
pair of connected nodes (u, v), each layer in which this connection
appears does not contribute one to the sum, but 1/|Lu,v|, where
|Lu,v| is the number of layers in which u and v are neighbors of each

<!-- p.141 -->
degree
141
18 Paul Erd˝os and Miklós Simonovits. Su-
persaturated graphs and hypergraphs.
Combinatorica, 3(2):181–192, 1983
19 Alain Bretto. Hypergraph theory: An
introduction. Mathematical Engineering.
Cham: Springer, 2013
other. In my example, the normalized Layer Relevance of the orange
dimension for u is still 2/3, but it turns to 1/6 for the blue and the
purple one, because they have to share the remaining 1/3 of u’s
neighbors.
Hyper
As one might expect, allowing edges to connect an arbitrary number
of nodes – rather than just two – does unspeakable things to your
intuition of the degree. We can still keep our usual definition: the
degree in a hypergraph is the number of hyperedges to which a node
belongs – or: the number of its hyper-connections18,19. However, if
you take any step further, all hell breaks loose. The number of neigh-
bors has no relationship whatsoever with the number of connections:
with a single hyperedge you can connect a node with the entirety of
the network. Also the average degree is something tricky to calculate.
Forget about ¯k = 2|E|/|V|: if a single hyperedge can connect the
entire network, then |E| = 1, but ¯k = |V|.
Things are a bit less crazy for uniform hypergraphs – where we
force hyperedges to always have the same number of nodes. Which
might explain why they’re a much more popular thing to study,
rather than arbitrary hypergraphs. I’ll deal with the generalization of
the degree for simplicial complexes in Section 34.1, because it opens
possibilities much more vast than the space I can allow them to have
here.
9.2
Degree Distributions
The degree of a node only gives you information about that node.
The average degree of a network gives you information about the
whole structure, but it’s only a single bit of data. There are many
ways for a network to have the same average degree. It turns out that
looking at the whole degree distribution can shed light on surprising
properties of the network itself. Since degree distributions can be so
important, generating and looking at them is a second nature for a
network scientist. As a consequence, there are a lot of standardized
procedures you want to follow, to avoid confusing your reader by
breaking them.
Let’s break down all the components of a good degree distribution
plot. First, the basics. What’s a degree distribution? At its most
simple, it is just a degree scatter plot: the number of nodes with a
particular degree. The degree should be on the x axis and the number
of nodes on the y axis, just as I do in Figure 9.8. Commonly, one
would normalize the y axis by dividing its values by the number of
