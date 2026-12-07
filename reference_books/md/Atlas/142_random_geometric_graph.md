# V Synthetic Graph Models > Generating Realistic Data > Random Geometric Graph

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 269-270. Cite as [Atlas/142_random_geometric_graph.md p.N].

<!-- p.269 -->
generating realistic data
269
23 Mathew Penrose et al. Random
geometric graphs, volume 5. Oxford
university press, 2003
24 Jesper Dall and Michael Christensen.
Random geometric graphs. Physical
review E, 66(1):016121, 2002
necker product is: why? Well, for starters, Kronecker graphs are
fractals. Personally, I don’t need any other reason that that. Look
at Figure 18.11(c): if you tell me it doesn’t speak to your heart then
I question whether you’re really human. If you’re not an incurable
fractal romantic like me, the deceptively simple process that gener-
ates Kronecker graphs solves all the issues we want from a graph
generating process. In some cases, it is even better than LFR.
(a)
(b)
(c)
Figure 18.13: Some properties
of Kronecker graphs. (a) Com-
munities – circled in red –; (b)
Communities (red) with their
overlap (blue); (c) Small diame-
ter – as the highlighted node in
red is connected to every other
node in the network making the
diameter equal to two.
Kronecker graphs have high clustering and communities (Figure
18.13(a)), even hierarchical and overlapping (Figure 18.13(b)). They
even have a hint of core-periphery structures, which I’ll present fully
in Chapter 32. They are small world (Figure 18.13(c)), and with a
power-lawish degree distribution (usually shifted because they have
few low degree nodes). LFR is preferred because it leaves space for
the randomness of real world noise, but Kronecker graphs have the
advantage of being more simple to understand and implement.
18.3
Random Geometric Graph
Another property you might want to preserve in your graph is the
spatial structure. Many networks live on a physical space, and this
physical space constraints the edge generating process. If two nodes
are too far way from each other, they cannot connect. For instance,
if two cities are at the antipodes of the globe, there might not be a
plane able to fly directly from once city to the other. We can model
these constraints using random geometric graphs23,24.
The concept is simple. You first decide the dimensionality of your
space: is it a 2D plane, three dimensional, or n-dimensional? Then
you generate |V| points in this space, by extracting them uniformly at
random. Finally, you connect two points if they are at r distance – or
less – from each other. Every point will be at distance zero from itself
but, for the sake of simplicity, we ignore self-loops. Note that you are
free to decide how to calculate the distance between points: you’re
not forced to use the Euclidean.
This is a rather simple way of generating random graphs. A ran-
dom geometric graph is fully described by a handful of parameters:
the number of nodes |V| – which is the number of points you ex-
tracted –; the maximum distance r; the number of dimensions; and

<!-- p.270 -->
270
the atlas for the aspiring network scientist
(a) r = 0.08
(b) r = 0.14
(c) r = 0.2
Figure 18.14: Random geomet-
ric graphs with 200 nodes. X
and Y positioning of nodes are
the same for all figures, but the
r parameter increases from left
to right, generating a higher
number of longer edges.
25 Daniel Funke, Sebastian Lamm,
Ulrich Meyer, Manuel Penschuck,
Peter Sanders, Christian Schulz, Dar-
ren Strash, and Moritz von Looz.
Communication-free massively dis-
tributed graph generation. Journal of
Parallel and Distributed Computing, 131:
200–217, 2019
26 Bernard M Waxman. Routing of
multipoint connections. IEEE journal
on selected areas in communications, 6(9):
1617–1622, 1988
the measure you used to calculate point-point distances. Figure
18.14 shows a few results. In the figure, I used a 2D plane and the
Euclidean distance measure. The networks have the same number
of nodes – in fact their coordinates are the same –, and I simply play
with the r parameter.
There is a simple naive algorithm to generate random geometric
graphs. First, you extract |V| uniform random tuples – depending on
your chosen dimensionality, for a 2D plane they’d be pairs. Then you
calculate the pairwise distance between all of them and connect the
nodes if the distance is lower than r. There are smarter algorithms25,
especially designed to avoid computing all pairwise distances – and
exploiting parallel processing.
Assuming that you use the Euclidean distance, you can derive the
probability of having a given number of isolated vertices or a value
of clustering coefficient by looking at the parameters you used to
generate the network. In general, giant connected components appear
easily in these types of graphs, provided that |V|e−πr2|V| < 1. This
magic value derives from the fact that the expected degree of a node
is πr2|V|, given that it will connect to all nodes in a circle around it
– which has an area of πr2. For instance, in Figure 18.14(a), r = 0.08
and thus |V|e−πr2|V| ∼3.6, which allows for a few isolated nodes;
while in Figure 18.14(c) this value is ∼2 × 10−9, which makes the
presence of a single connected component almost certain.
You can also have probabilistic random geometric graphs26. The
difference is that you do not always connect nodes at distance lower
than r with probability 1, but rather with some probability p < 1.
18.4
Graph Generative Networks
One thing that all models discussed so far have in common is that
they are engineered to have specific properties. These are the prop-
erties we think are salient in real world networks: broad degree
distributions, community structures, etc. But what if we are wrong?
Maybe some of these properties are not the most relevant things
about a network we want to model. Moreover: what if there are other
