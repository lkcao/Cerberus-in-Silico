# V Synthetic Graph Models > Generating Realistic Data > Communities

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 262-269. Cite as [Atlas/141_communities.md p.N].

<!-- p.262 -->
262
the atlas for the aspiring network scientist
(a)
(b)
Figure 18.4: Two forbidden
moves in the simplicial configu-
ration model.
not filled, because it’s made by three independent edges, rather than
being a three-way relationship, like the blue-filled simplex.
You don’t have to necessarily end up with a simplicial network
or a hypergraph: once you have placed the shapes you can “forget”
that they are higher order structures, and consider you network as a
simple graph.
18.2
Communities
The configuration model can be tuned to include a high clustering,
but it will still close triangles randomly in the network. This means
that the number of triangles is correct, but their distribution in the
network is random. As I mentioned multiple times, this is not the
case for real world networks. The triangles tend to correlate and
form denser areas we call communities – specifically, assortative
communities, the concept of community is a bit more complex than
that and requires to read Part X, for now let’s just roll with this
simplification. Thus, the configuration model is still inadequate
to fully reproduce a quasi-real network. Doing so is the task of a
few models: stochastic block models, GN and LFR benchmark, and
Kronecker graphs.
Stochastic Block Models
The easiest way to create communities in your graph model is to
make a simple observation. Since communities are dense areas –
with nodes connecting to each other – separated by sparse areas, it
just means that nodes have two different probabilities to connect
to each other. One probability, say pin, determines the probability
of a node u to connect to another node inside the same community.
Another probability, pout, determines the likelihood of connecting
to a node from a different community. Obviously, if we want dense
communities, pout < pin.

<!-- p.263 -->
generating realistic data
263
14 Paul W Holland, Kathryn Blackmond
Laskey, and Samuel Leinhardt. Stochas-
tic blockmodels: First steps. Social
networks, 5(2):109–137, 1983
pin and pout are the first two parameters of a Stochastic Block
Model14 (SBM). To fully specify the model you need a few additional
ingredients. First, you have to specify |V|, the number of nodes in
the graph. Then you have to plant a community partition. In other
words, for each node – from one to |V| – you have to specify to which
community it belongs. Otherwise we don’t know how to use the pin
and pout parameters.
It’s easy to see that, if pin = pout, then the SBM is fully equivalent
to a Gn,p model: each node has the same probability to connect to
any other node in the network. However, if we respect the constraint
that pout < pin, the resulting adjacency matrix will be block diagonal.
Most of the non zero entries will be close to the diagonal, whose
blocks are exactly the communities we planted in the first place!
(a)
(b)
Figure 18.5: (a) A matrix con-
taining, for each entry, the
probability of the two nodes
to connect to each other. (b) A
realization of the SBM using the
matrix from (a) as input. Each
dark entry is an edge in the
network.
One could go even deeper and determine that each pair of nodes
u and v can have its own connection probability. This would generate
an input matrix for the SBM that looks like the one in Figure 18.5(a).
Figure 18.5(b) shows a likely result of the SBM using Figure 18.5(a)
as an input. It’s easy to see why we call this matrix “block diagonal”.
The blocks are.... on the diagonal, man.
In one swoop we obtained what we were looking for: both com-
munities and high clustering. The very dense blocks contribute a lot
to the clustering calculation, more than the sparse areas around the
communities can bring the clustering down. One observation we will
come back to is that, in real world networks, the community sizes dis-
tribute broadly, just like the degree: there are few giant communities
and many small ones. This can be embedded in SBM, since we’re free
to determine the input partition as we please.
If you set pout to a relatively high value, you might make your
communities harder to find, but you gain something else: smaller
diameters. You’re also free to set pin < pout in which case you’d find
a disassortative community structure, where nodes tend to dislike
nodes in the same community. See Section 30.2 to know more about
what disassortativity means.

<!-- p.264 -->
264
the atlas for the aspiring network scientist
15 Edoardo M Airoldi, David M Blei,
Stephen E Fienberg, and Eric P Xing.
Mixed membership stochastic block-
models. Journal of Machine Learning
Research, 9(Sep):1981–2014, 2008
16 Brian Karrer and Mark EJ Newman.
Stochastic blockmodels and community
structure in networks. Physical review E,
83(1):016107, 2011
17 Michelle Girvan and Mark EJ New-
man. Community structure in social
and biological networks. Proceedings of
the national academy of sciences, 99(12):
7821–7826, 2002
Many real world networks will have overlapping communities
sharing nodes. The standard SBM cannot handle this: in the input
phase we can only put a node in a single community. However, smart
folks have created Mixed-Membership Stochastic Block Models15,
in which nodes are allowed to span across communities. Another
important variation of SBM is the degree-correlated SBM16, which
allows you to fix the degree distribution just like the configuration
model does.
GN Benchmark
The GN benchmark is a modification of the cavemen graph and one
of the first network models designed to test community discovery
algorithms17. The first defining characteristic of this model is set-
ting some of the parameters of the cavemen graph as fixed. In the
benchmark, we have only four caves and each cave contains 32 nodes.
Differently from the caveman graph, the caves are not cliques: each
node has an expected degree of 16, thus it can connect at most to half
of its own cave.
(a) µ = 0
(b) µ = 0.0625
(c) µ = 0.125
(d) µ = 0.1875
Figure 18.6: Results from the
GN benchmark for increasing
values of µ.
The GN benchmark then introduces a parameter, usually called
“mixing” parameter, or µ. This is the share of edges that a node has
to nodes that are not part of its own cave. You can use µ to introduce
the amount of noise you want in the community structure. If µ = 0,
then all nodes will exclusively connect with fellow members of the
same cave. This results in four isolated connected components with
no paths among them. If µ = 0.5, half of the edges of a node point
outside its community, to a random other cave. You can see the effect
of µ in the sequence from Figure 18.6.
The GN benchmark isn’t particularly realistic. It has a fixed num-
ber of nodes, rather low when compared with real world networks.
Its degree distribution is binomial, which rarely happens in the real
world. It is also rare to have equally-sized communities. The LFR
benchmark fixes all these issues.

<!-- p.265 -->
generating realistic data
265
18 Andrea Lancichinetti, Santo Fortu-
nato, and Filippo Radicchi. Benchmark
graphs for testing community detection
algorithms. Physical review E, 78(4):
046110, 2008
LFR Benchmark
The LFR Benchmark was developed to serve as a test case for com-
munity discovery algorithms18. The objective is to generate a large
number of benchmarks to test a new algorithm such that we know
the “true” allegiance of each node. Once an algorithm returns us a
possible node partition, we can compare its solution with the true
communities.
Since you want to have networks with lots of realistic properties,
some of which are difficult to reproduce organically, the LFR bench-
mark takes lots of input parameters. If you want an LFR network,
you have to specify:
• The α exponent of the power law degree distribution of the graph;
• The β exponent of the power law size distribution of the communi-
ties in the graph;
• The |V| number of nodes in your graph;
• The ¯k average degree of the nodes – you can also set kmin and kmax
as the minimum and maximum degree, respectively;
• smin and smax, as the minimum and maximum community size;
• The µ mixing parameter, regulating the fraction of edges going
outside their planted communities;
Optional on: the fraction of nodes overlapping between multiple
communities, if using the overlapping variant of LFR;
Optional om: the number of communities to which an overlapping
node belongs.
As you can see, the LFR assumes that both the degree distribution
and the size of your communities distribute like a power law. The
latter is regulated by the β parameter, with one gigantic community
including the majority of nodes and many trivial communities of
size smin. In Figure 18.7 I show a real world network and its three
largest communities, showing how their sizes rapidly decline. This is
a rather realistic assumption, although there are obvious exceptions.
You can take care of such exceptions by forcing the maximum com-
munity size to a known – and lower – smax size. You can also set the
minimum community size if you don’t want to have too many trivial
communities in your network, using the smin parameter.
The mixing parameter µ regulates how hard it is to find communi-
ties in the network. If µ = 0 all edges run between nodes part of the
same community, i.e. each community becomes a distinct connected

<!-- p.266 -->
266
the atlas for the aspiring network scientist
Figure 18.7: A messy real world
network in which I highlighted
with red outlines the three
largest communities.
component of the network (Figure 18.8(a)). In this scenario, recover-
ing community information is trivial. If µ = 1 then nodes in the same
community do not connect at all (Figure 18.8(d)). In this scenario,
recovering the community wiring is impossible. Usually, you want to
set µ to a reasonably low non-zero value. From Figures 18.8(b-c) you
can see why this is the case: even the seemingly low value of µ = 0.2
generates hard to distinguish communities (Figures 18.8(c)).
(a) µ = 0
(b) µ = 0.05
(c) µ = 0.2
(d) µ = 1
Figure 18.8: Examples of LFR
benchmarks at different µ
levels.
The basic LFR algorithm, which generates disjoint communities,
works using the following strategy:
1. Generate the degree distribution of the network, with exponent
α and whose minimum and maximum degree are kmin and kmax
(Figure 18.9(a));
2. Mark a fraction µ of its edges as connecting outside the commu-
nity and the rest as connecting inside the community (Figure
18.9(b));
3. Generate the community size distribution, with exponent β and
whose minimum and maximum size are smin and smax;

<!-- p.267 -->
generating realistic data
267
19 If kv(1 −µ) > sc, once you gave
to v sc internal edges, you still have
internal edges to assign to v that
cannot be attached to nodes inside c,
because v is already connected to all its
community mates, thus breaking the
model. Remember that sc is the size of
community c, in number of nodes.
20 G Zehfuss. Über eine gewisse
determinante. Zeitschrift für Mathematik
und Physik, 3(1858):298–301, 1858
4. Assign each node v to a community c at random, ensuring that
kv(1 −µ) < sc, i.e. that the community will have enough nodes for
v to connect to them19 (Figure 18.9(c));
5. Apply a modified configuration model to establish the edges.
Each node v connects to kv(1 −µ) random nodes in its community
c, and to kvµ random nodes outside c (Figure 18.9(d)).
(a) Step #1
(b) Step #2
(c) Steps #3 & #4
(d) Step #5
Figure 18.9: A run through a
simple LFR model.
Note that, in light of step #4, you have some constraints in your
choice of parameter. Specifically kmin < smin and kmax < smax,
otherwise the nodes with minimum and maximum degree will never
belong to any community. Even with such constraints, sometimes
the combination of parameters will require the generation of an
impossible graph, so the LFR benchmark will always be some sort of
approximation of your desires. In practice, differences are going to be
relatively tiny and insignificant.
Since we’re plugging in a power law degree distribution and
communities, it is obvious that LFR benchmarks will reproduce these
characteristics of real world networks well – although now you’re
actually forced to have a power degree distribution, which in some
cases you might not want. They also respect clustering and small
diameters, making them the most realistic model we have.
Kronecker Graphs
The idea of a Kronecker graph originates from the Kronecker product
operation. The Kronecker product is the matrix equivalent of the
outer product of two vectors. The outer product of two vectors u
and v is a |u| × |v| matrix, whose i, j entry is the multiplication of ui
to vj. The Kronecker product is the same thing, applied to matrices.
Figure 18.10 shows an example. To calculate A ⊗B, we’re basically
multiplying each entry of A with B20.
When it comes to generating graphs, the matrix we’re multiplying
is the adjacency matrix. We usually multiply it with itself. So we’re
calculating A ⊗A, as I show in Figure 18.10(b). This generates a new

<!-- p.268 -->
268
the atlas for the aspiring network scientist
(a)
xA
xA
xA
xA
xA
xA
xA
xA
xA
xA
xA
xA
xA
xA
xA
xA
(b)
Figure 18.10: An example of
Kronecker product. (a) A ma-
trix A. (b) The operation we
perform to obtain A ⊗A.
21 Jurij Leskovec, Deepayan Chakrabarti,
Jon Kleinberg, and Christos Faloutsos.
Realistic, mathematically tractable
graph generation and evolution, using
kronecker multiplication. In European
Conference on Principles of Data Mining
and Knowledge Discovery, pages 133–145.
Springer, 2005b
22 Jure Leskovec and Christos Faloutsos.
Scalable modeling of real graphs using
kronecker multiplication. In Proceedings
of the 24th international conference on
Machine learning, pages 497–504. ACM,
2007
squared matrix, whose size is the square of the previous size. We can
multiply this new adjacency matrix with our original one once more,
for as many times as we want. We stop when we reach the desired
number of nodes21,22.
Figure 18.11 shows the progression of the Kronecker graph. Fig-
ure 18.11(a) is our seed graph which we multiply to itself (Figure
18.11(b)) twice (Figure 18.11(c)).
One small adjustment that is customary to do when generating
a Kronecker graph is to fill the diagonal with ones instead of zeros.
If you remember my linear algebra primer, this means we consider
every node to have a self-loop to itself. This is because we want
the Kronecker graph to be a block-diagonal matrix, with lots of
connections around the diagonal. This is required if we want them to
show a sort of community partition.
(a)
(b)
(c)
Figure 18.11: An example of
Kronecker graph. (a) The seed
adjacency matrix. (b) Kronecker
product of (a) with itself. (c)
Kronecker product of (b) with
(a).
By how the Kronecker product is defined you can see that, if
the seed matrix had an empty diagonal, we would not get a block
diagonal matrix after applying the Kronecker product. Figure 18.12
shows an example, in which you can see the devastating effect on the
graph’s density of leaving the main diagonal empty. We can always
reset the main diagonal to zero once we’re done with the Kronecker
products.
The question underlying generating graphs with an iterative Kro-
(a)
(b)
(c)
Figure 18.12: An example of
Kronecker graph, similar to the
one in Figure 18.11, but without
setting the main diagonal to
one.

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
