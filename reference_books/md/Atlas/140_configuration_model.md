# V Synthetic Graph Models > Generating Realistic Data > Configuration Model

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 258-262. Cite as [Atlas/140_configuration_model.md p.N].

<!-- p.258 -->
1 Mark EJ Newman. The structure and
function of complex networks. SIAM
review, 45(2):167–256, 2003b
2 Michael Molloy and Bruce Reed. A
critical point for random graphs with
a given degree sequence. Random
structures & algorithms, 6(2-3):161–180,
1995
3 Mark EJ Newman, Steven H Strogatz,
and Duncan J Watts. Random graphs
with arbitrary degree distributions and
their applications. Physical review E, 64
(2):026118, 2001
18
Generating Realistic Data
Both the small world and the preferential attachment models are
useful because they give us ideas on how some real world network
properties arise. The small world model tells us that small diameters
happen because a clustered network might have some random short-
cuts. The preferential attachment model tells us that broad degree
distributions arise because of cumulative advantage: having many
links is the best way to attract more links.
Yet, neither of them is able to reproduce all the features of a real
world network. If we want to do so, we have to sacrifice the explana-
tory power of a model. We have to fine tune the model so that we
force it to have the properties we want, regardless of what realistic
process made them emerge in the first place. This is the topic of this
chapter.
18.1
Configuration Model
The easiest way to ensure that your network will have a broad degree
distribution is to force it to have it. No fancy mechanics, no emerging
properties. You first establish a degree sequence and then you force
each node to pick a value from the sequence as its degree. This
simple idea is at the basis of the configuration model1. In fact, the
configuration model is more general than this. You can use it to
match the degree sequence of any real world graph, regardless of the
simplicity or complexity of its actual degree distribution.
The configuration model starts from the assumption that, if we
want to preserve the degree distribution, we can take it as an input of
our network generating process. We know exactly how many nodes
have how many edges. So we forget about the actual connections,
and we have a set of nodes with “stubs” that we have to fill in. Figure
18.1 shows an example.
There’s a relatively simple algorithm to generate a configuration
model network, the Molloy-Reed approach2,3. First, as we saw, you

<!-- p.259 -->
generating realistic data
259
k
# nodes
1
2
4
1
1
Figure 18.1: In a configuration
model, you start from the de-
gree histogram to determine
how many nodes have how
many open “edge stubs”.
4 Fan Chung and Linyuan Lu. Con-
nected components in random graphs
with given expected degree sequences.
Annals of combinatorics, 6(2):125–145,
2002b
create a degree sequence, in which each value represents a node’s
degree. This sequence has a few constraints: the most important is
that it has to sum to an even number. If it were to sum to an odd
number, you’d have a node which cannot assign its last stub to any
other neighbor – i.e. the sequence is not “graphic”.
Second, each node gets a unique identifier. As third step, you
generate a list of these identifiers. You repeat each identifier in this
list as many times as its assigned degree. For instance, if you know
that node 1 has degree four, the list will contain four 1s. If node 2 has
degree twenty, you add twenty 2s.
Finally, you create the actual connections. You pick two elements
at random from this list, which are two node identifiers. If the iden-
tifiers are different and the two nodes are not already connected to
each other, you connect them. The two conditions are necessary to
avoid the creation of self loops and parallel edges – if you’re ok with
either, you can skip these checks. Note that you might end up with a
few unassigned edges, but usually these are an insignificant number
which will not affect the degree distribution too much.
Note that, each time we pick two ids from the list, we remove
them from it. This ensures that each node will be picked only as
many times as its degree – or fewer times if we cannot find any legal
connections at the end of the process. Figure 18.2 shows a depiction
of a connection step in the configuration model.
The Molloy-Reed approach is not the only way to generate a ran-
dom graph with a given degree distribution. For starters, there are
closely related alternatives like the Chung-Lu model4. An alterna-
tive is the double swap edge algorithm which I describe in Section
19.1. As you’ll see, in that case one doesn’t need to worry about
self-loops or parallel edges. The two algorithms are in different chap-
ters because of their different aims. If you simply need a realistic
graph with a given degree distribution for testing an algorithm or

<!-- p.260 -->
260
the atlas for the aspiring network scientist
1
2
3
4
5
6
7
8
9
[1, 2, 3, 4, 5, 5, 6, 6, 7, 7, 7,
8, 8, 8, 8, 9, 9, 9, 9, 9]
Figure 18.2: A depiction of the
algorithm to generate a network
following the configuration
model: the edge stubs on the
nodes with their identifiers
(top) and the list with node
ids from which we pick nodes
(bottom). The red circled ids are
the ones picked, so we connect
node 5 to node 8.
5 Bailey K Fosdick, Daniel B Larremore,
Joel Nishimura, and Johan Ugander.
Configuring random graph models
with fixed degree sequences. SIAM
Review, 60(2):315–355, 2018
6 Andrey Kolmogorov. Sulla deter-
minazione empirica di una lgge di
distribuzione. Inst. Ital. Attuari, Giorn., 4:
83–91, 1933
7 Nickolay Smirnov. Table for estimating
the goodness of fit of empirical distribu-
tions. The annals of mathematical statistics,
19(2):279–281, 1948
8 William Aiello, Fan Chung, and
Linyuan Lu. A random graph model
for massive graphs. In Proceedings of
the thirty-second annual ACM symposium
on Theory of computing, pages 171–180.
Acm, 2000
9 Fan Chung and Linyuan Lu. The
average distances in random graphs
with given expected degrees. Proceedings
of the National Academy of Sciences, 99
(25):15879–15882, 2002a
10 Mark EJ Newman. Random graphs
with clustering. Physical review letters,
103(5):058701, 2009
11 Joel C Miller. Percolation and epi-
demics in random clustered networks.
Physical Review E, 80(2):020901, 2009
do asymptotic mathematics, the Molloy-Reed configuration model is
good enough. But, if you want to compare a random graph to data,
the differences are crucial5 and that’s why the edge swap algorithm
is in the chapter dedicated to evaluating statistical significance.
You can add a few features to the configuration models that were
not trivial to add to either small world or preferential attachment. For
instance, you can make a directed version of it. The only thing you
need is to generate two degree distributions: one for the in-degree
and one for the out-degree. This makes the connection step a bit
more complex, as you have to pick the source from one list and the
destination from another, but it is not a big deal.
You can see that this model will be spot on in replicating the vast
majority degree distributions you pass to it. The way to estimate the
difference between two distributions is by performing a Kolmogorov-
Smirnov test6,7. The test identifies the point of maximum separation
between two distributions, along with a p-value telling you how
likely it is that the two distributions are indistinguishable from each
other.
The configuration model tends to generate giant connected com-
ponents just like a random Gn,p graph would, although this heavily
depends on the α parameter of your power sequence8 (see Section
9.4 for a refresher about the meaning of α). Deriving the expected
average shortest path length is a bit trickier, but it can be done9 and it
is realistically short in most cases.
The clustering coefficient of a configuration model also depends
on α. For the majority of realistic values of α – between 2 and 3 –, the
clustering coefficient of a configuration model tends to zero, which
is very unrealistic. There are a few valid values of α generating a
properly high clustering, but these are rare enough that researchers
needed to modify the configuration model to explicitly include the
generation of triangles10,11.
This is usually achieved by generating a joint degree sequence.
Rather than simply specifying the degree of each node, we now have
to fix two values. The first is the number of triangles to which the
node belongs. The second is the number of remaining edges the
node has that are not part of a triangle. One can see that we’re still

<!-- p.261 -->
generating realistic data
261
12 Owen T Courtney and Ginestra Bian-
coni. Generalized network structures:
The configuration model and the canon-
ical ensemble of simplicial complexes.
Physical Review E, 93(6):062311, 2016
13 Jean-Gabriel Young, Giovanni Petri,
Francesco Vaccarino, and Alice Patania.
Construction of and efficient sampling
from the simplicial configuration model.
Physical Review E, 96(3):032312, 2017
specifying the degree, because the number of triangles is simply
half the number of edges we’re adding to that node: each node in
a triangle connects to other two nodes. If you know the number of
triangles and the total degree of each node you know the clustering
coefficient of the network (Section 12.2), thus you can generate a
sequence that will have the desired clustering coefficient.
Figure 18.3: A simplicial config-
uration model with 8 nodes (in
red) and two simplices (in blue).
The nodes have the following
open stubs (from left to right):
{1, 1, 1, 3, 2, 2, 2, 1}.
An alternative – and more flexible – way to build higher order
structures in your configuration model is to allow it to generate
simplicial complexes. I introduced simplicial complexes in Section
7.3: these are graphs including relations between multiple nodes,
rather than just normal edges, which are binary relationships. In a
simplicial configuration model, besides nodes with open stubs, you
also have simplices, each with the number of stubs determined by
their dimension (from 2 up)12,13. Figure 18.3 shows an example.
You can connect each node stub with either another node stub, or
with a simplex, until there are no more open stubs. Note that, in this
model, the number of open stubs is not the degree any more. Every
time you connect a node to a simplex, the node’s degree increases by
the dimensionality of the stub minus one (thus by 2 if you connect it
to a triangular complex, by 3 if you connect it to a square, and so on).
Thus controlling the exact degree of a node is trickier.
Another complication is that you have more topolgical constraints.
Forget about simply generating a graphical degree sequence: you
now have a set of forbidden moves. A node can be part of multiple
simplices, but you cannot make two distinct simplices using the
very same nodes (Figure 18.4(a)). Nor you can use two stubs from
the same node in the same simplex (Figure 18.4(b)). The first case is
forbidden because you’d be creating two indistinguishable simplices
– and therefore only one instead of two. In the second case, you
wouldn’t be constructing a simplex at all!
The result is a network that has exactly the desired number of
simplices. It might have, however, more triangles than you expect,
because you can connect three nodes independently. There’s an
example of this mishap in Figure 18.3: one of the two triangles is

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
