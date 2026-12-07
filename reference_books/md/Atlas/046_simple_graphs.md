# II Graph Representations > Basic Graphs > Simple Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 91-94. Cite as [Atlas/046_simple_graphs.md p.N].

<!-- p.91 -->
1 John Adrian Bondy, Uppaluri Siva Ra-
machandra Murty, et al. Graph theory
with applications, volume 290. Citeseer,
1976
2 Douglas Brent West et al. Introduction
to graph theory, volume 2. Prentice hall
Upper Saddle River, 2001
3 Reinhard Diestel. Graph theory.
Springer Publishing Company, Incorpo-
rated, 2018
4 Jonathan L Gross and Jay Yellen. Graph
theory and its applications. CRC press,
2005
5 The understatement of the century.
6
Basic Graphs
6.1
Simple Graphs
Every story should start from the beginning and, in this case, in
the beginning was the graph1,2,3,4. To explain and decompose the
elements of a graph, I’m going to use the recurrent example of social
networks. The same graph can represent different networks: power
grids, protein interactions, financial transactions. Hopefully, you can
effortlessly translate these examples into whatever domain you’re
going to work.
Let’s start by defining the fundamental elements of a social net-
work. In society, the fundamental starting point is you. The person.
Following Euler’s logic that I discussed in the introduction, we want
to strip out the internal structure of the person to get to a node. It’s
like a point in geometry: it’s the fundamental concept, one that you
cannot divide up into any sub-parts. Each person in a social network
is a node – or vertex; in the book I’ll treat these two terms as syn-
onyms. We can also call nodes “actors” because they are the ones
interacting and making events happen – or “entities” because some-
times they are not actors: rather than making things happen, things
happen to them. “Actor” is a more specific term which is not an
exact synonym of “node”, but we’ll see the difference between the
two once we complicate our network model just a bit5, in Section 7.2.
To add some notation, we usually refer to a graph as G. V indi-
cates the set of G’s vertices. Since V is the set of nodes, to refer to the
number of nodes of a graph we use |V| – some books will use n, but
I’ll try to avoid it. Throughout the book, I’ll tend to use u and v to
indicate single nodes.
So far, so good. However, you cannot have a society with only one
individual. You need more than one. And, once you have at least two
people, you need interactions between them. Again, following Euler,
for now we forget about everything that happens in the internal struc-
ture of the communication: we only remember that an interaction is

<!-- p.92 -->
92
the atlas for the aspiring network scientist
taking place. We will have plenty of time to make this model more
complicated. The most common terms used to talk about interactions
are “edge”, “link”, “connection” or “arc”. While some texts use them
with specific distinctions, for me they are going to be synonyms, and
my preferred term will always be “edge”. I think it’s clearer if you
always are explicit when you refer to special cases: sure, you can
decide that “arc” means “directed edge”, but the explicit formula “di-
rected edge” is always better than remembering an additional term,
because it contains all the information you need. (What the hell are
“directed edges”? Patience, everything will be clear)
Again, notation. E indicates the set of G’s edges and |E| is the
number of edges – some books will use m as a synonym for |E|.
Usually, when talking about a specific edge one will use the notation
(u, v), because edges are pairs of nodes – unless we complicate the
graph model. Now we have a way to refer to the simplest possible
graph model: G = (V, E), with E ⊆V × V. A graph is a set of nodes
and a set of edges – i.e. node pairs – established among those nodes.
(a)
(b)
(c)
Figure 6.1: (a) A node. (b) An
edge. (c) A simple graph.
We’re going to talk about how to visualize networks much later
in Part XIII, but it’s better to introduce some visual elements now,
otherwise how are we supposed to have figures before then? Nodes
are usually represented as dots, or circles – Figure 6.1(a). Edges are
lines connecting the dots – Figure 6.1(b). When all you have is nodes
and edges, then you have a simple graph – Figure 6.1(c). Note that
these visual elements are basic and widely used, but they are by no
means the only way to visualize nodes and edges. In fact, when you
want to convey a message about a network of non-trivial size, they’re
usually not a great idea.
The first famous graph in history is Euler’s Königsberg graph,
which I show in Figure 6.2. In the graph, each node represents a land-
mass and each edge represents a bridge connecting two landmasses.
Since there were multiple bridges connecting the same landmasses,
we have multiple edges between the same two nodes. This seemingly
trivial fact is actually rather interesting.
“Simple graph” means literally simple: nothing more than nodes
and edges – no attributes, no possibility of having multiple connec-
tions between the same two nodes. If you add any special feature,
it’s not a simple graph any more. Under this light, we discover that

<!-- p.93 -->
basic graphs
93
Figure 6.2: The famous Königs-
berg graph Euler used.
6 Hassler Whitney. Congruent graphs
and the connectivity of graphs. American
Journal of Mathematics, 54(1):150–168,
1932
7 József Krausz. Démonstration nouvelle
d’une théoreme de whitney sur les
réseaux. Mat. Fiz. Lapok, 50(1):75–85,
1943
Euler’s first graph wasn’t simple after all. It allowed for parallel
edges: multiple edges between the same two nodes. Euler’s first
graph was a multigraph. That’s so non-standard that we’re not even
going to talk about it in this chapter: you’ll have to wait for the next
one, specifically for Section 7.2.
In our simple graph we also assume there are no self loops, which
are edges connecting a node with itself. Our assumption is that we
aren’t psychopaths: everybody is friend with themselves, so we don’t
need to keep track of those connections.
(a)
(b)
Figure 6.3: (a) A simple graph.
(b) Its complement.
When you have a simple graph G, you can derive a series of
special simple graphs related to G. For instance, you can derive the
complement of G. This is equivalent to remove all of the original
edges of G, and then connect all the unconnected pairs of nodes in G.
Figure 6.3 shows an example.
This operation basically views G as a set of edges. If you take this
perspective, you can define many operations on graphs as sets. Given
two graphs G′ and G′′, you can calculate their union, intersection,
and difference, which are the union, intersection, and difference
of their edge sets. The union of G′ and G′′ is a graph G that has
the edges found in either G′ or G′′; the intersection of G′ and G′′
is a graph G that has the edges found in both G′ and G′′; and the
difference of G′ and G′′ is a graph G that has the edges found in G′
but not in G′′.
Another important special graph is the line graph6,7. The line
graph of G represents each of G’s edges as a node. Two nodes in the
line graph are connected to each other if the edges they represent

<!-- p.94 -->
94
the atlas for the aspiring network scientist
3
1
2
5
4
(a)
3-4
1-2
4-5
2-4
3-5
1-4
(b)
Figure 6.4: (a) A graph. (b) Its
linegraph version.
8 Frank Harary, Robert Zane Norman,
and Dorwin Cartwright. Structural
models: An introduction to the theory of
directed graphs. Wiley, 1965
are attached to the same node in G. Figure 6.4 shows an example of
line graph. We’ll see how you can use line graphs to represent high
order relationships in Chapter 34, to find overlapping communities in
Chapter 38, and to estimate similarities between networks in Chapter
48.
6.2
Directed Graphs
Simple graphs are awesome. They allow you to represent a surpris-
ing variety of different complex systems. But they are not the end all
be all of network theory. There are many phenomena out there that
cannot be simply reduced to a set of nodes interacting through a set
of edges. Sometimes you really need to complicate stuff. In this and
in the next section we’re going to see two ways to enhance the simple
graph models. They all work in the same way: by slightly modifying
the definition of an edge. We’re going to see even more fundamental
reworkings of the simple graph model in Chapter 7.
The first thing we will do is realizing that not all relations are
reciprocal. The fact that I consider you as my friend – and I do, my
dear reader – doesn’t necessarily mean that you also consider me as
your friend – wow, this book is getting very real very fast. We can
introduce this asymmetry in the graph model. So far we said that
(u, v) is an edge and we implicitly assumed that (u, v) is the same as
(v, u). Directed graphs8 are graphs for which (u, v)̸ = (v, u).
In a message passing game, (u, v) – or u →v – means that node
u can pass a message to node v, but v cannot send it back to u. Di-
rected graphs introduce all sorts of intricacies when it comes to
finding paths in the network, a topic we’re going to dissect in Chap-
ter 10. The use of the arrow is a pretty straightforward metaphor to
indicate the lack of reciprocity: relationships flow from the tail to the
head of the arrow, not the other way around. It comes as no surprise,
then, that we can use the arrow to indicate a directed edge, as we
do in Figure 6.5(a). If E contains directed edges, we have a directed
