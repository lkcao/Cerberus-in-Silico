# V Synthetic Graph Models > Understanding Network Properties > Degree Distribution

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 251-256. Cite as [Atlas/136_degree_distribution.md p.N].

<!-- p.251 -->
understanding network properties
251
5 Jonathan R Cole and Stephen Cole.
Social stratification in science. 1974
6 Nassim Nicholas Taleb. The black
swan: The impact of the highly improbable,
volume 2. Random house, 2007
7 Thomas Piketty. Capital in the 21st
century. 2014
8 Robert K Merton. The matthew
effect in science: The reward and
communication systems of science are
considered. Science, 159(3810):56–63,
1968
17.3
Degree Distribution
If we want to reproduce the degree distribution of a scale free net-
work we need a process that can generate a power law degree dis-
tribution. One of the most popular approaches is cumulative advan-
tage5. This is a fundamentally dynamic model. You have an initial
condition and then you keep adding one element at a time. Each
element you add does not contribute to the preexisting ones uni-
formly at random, but prefers to contribute to specific older elements,
according to a rule you determine.
The preferential attachment model starts from the assumption
that the rich get richer. For instance, suppose you have one coin and
you invest in the stock market. If you’re lucky, after a while, you
will have another coin. Consider instead somebody who has a lot
of coins. Not only she can match your returns, she can probably do
better, because she can have a diversified portfolio which is resilient
to market shocks and black swans – highly improbable but also
massively impactful events, like the one at the basis of the mortgage
crisis6. Moreover, she can probably pay better advisers, and capital –
according to Piketty7 – just has better returns at scale. In the time it
takes for you to make a coin, she makes hundreds. Being already rich
makes her proportionally richer than you.
 
 
?
Figure 17.6: We both have crazy
hair, so the only difference
between Einstein and me is
that he got an unfair starting
advantage which accumulates
over time. Obviously.
The textbook case of cumulative advantage is in scientific publish-
ing8. In terms of networks, consider a citation network. I can write
a paper, and maybe at some point somebody will read it and cite it.
On the other hand, we might have an actual researcher with a paper
that has been cited hundreds of thousands of times. If we have a
newcomer to the citation network, what is she more likely to see, and
therefore to cite? The paper everybody knows. And so she will add
to the pool, further increasing the odds that the paper will be seen
by another newcomer. Figure 17.6 shows a vignette depicting this
process.

<!-- p.252 -->
252
the atlas for the aspiring network scientist
9 Herbert A Simon. Models of man;
social and rational. 1957
10 Derek de Solla Price. A general theory
of bibliometric and other cumulative
advantage processes. Journal of the
American society for Information science,
27(5):292–306, 1976
11 Albert-László Barabási and Réka
Albert. Emergence of scaling in random
networks. science, 286(5439):509–512,
1999
12 Béla Bollobás, Oliver Riordan, Joel
Spencer, and Gábor Tusnády. The degree
sequence of a scale-free random graph
process. Random Structures & Algorithms,
18(3):279–290, 2001
As I said, this reasoning is at the basis of a dynamical preferential
attachment model9,10,11. In preferential attachment you start from
an initial (set of) node(s) and you keep adding more. Each time you
add a new node, it will connect to m of the old ones, where m is a
parameter of the model. It will connect at random, but preferentially to
nodes with higher degree: the higher a node’s degree, the more likely
it is it will gather more connections. Let’s follow the process step by
step.
The initial condition, meaning the topology of the network from
which you start, is not specified by the model. You can have practi-
cally what you want: a clique, a chain, a star. The idea is that, after
enough steps, what you started from doesn’t matter. Of course, this
seed has to have some characteristics that make it compatible with
your model. For instance, since you are going to add a new node
with m connections, it means that the initial condition has to have at
least m nodes. An accepted convention is to have them be connected
in a clique, so that they all have the same degree. One downside
of this flexible initial condition is that it makes the model a bit less
tractable mathematically, as you don’t really have a formula describ-
ing an arbitrary graph. There are some variants of the model that fix
this issue, for instance the linearized chord diagram12.
When you add your first new node, since you only have m initial
nodes in the seed and you have to place m connections, there isn’t
much choice in deciding to whom you connect it. The new node will
connect to all nodes in the seed. When you add more nodes, you flip
a coin m times to decide who gets the edges from the new node. By
the time you’re adding the third node, you have more than m nodes
to choose from, and they do not have the same degree: some have
degree m, others have degree m + 1. You still flip a coin to decide
where the edges go, but now it’s a loaded one – see Figure 17.7(a),
where I fix m = 1. The new edges are more likely to go to the nodes
with more connections. If you keep repeating the process, you end up
with something looking like Figure 17.7(b).
Loaded!
2 / 4
1 / 4
1 / 4
(a)
(b)
Figure 17.7: (a) Adding a fourth
node in a preferential attach-
ment model creates uneven
probabilities of attachment
(floating next to the nodes that
are already part of the network).
(b) A possible end result of the
preferential attachment after
adding ten nodes.

<!-- p.253 -->
understanding network properties
253
13 Sergey N Dorogovtsev and Jose FF
Mendes. Evolution of networks.
Advances in physics, 51(4):1079–1187,
2002
14 Jon M Kleinberg, Ravi Kumar, Prab-
hakar Raghavan, Sridhar Rajagopalan,
and Andrew S Tomkins. The web as
a graph: measurements, models, and
methods. In International Computing
and Combinatorics Conference, pages 1–17.
Springer, 1999
As I said earlier, the law determining the connection probabil-
ities floating next to the nodes in Figure 17.7(a) is the number of
connections the node already has over twice the number of edges.
In practice, newcomers prefer to attach to high degree nodes. This
advantage accumulates over time: if Einstein is the highest degree
node, he is the most likely to get a new edge, which makes it even
more likely for him to get the next edge, and so on. You see that new-
comers have an ever decreasing chance to get the new connections.
This is not the only way to create a cumulative advantage. In fact,
the model has some defects. Preferential attachment requires the
newcoming nodes to have global information about all the existing
nodes’ degree. This might be unrealistic in some cases – you may not
know the number of citations of every paper when you are making
a citation. It is also not a necessary feature to generate a cumulative
advantage.
An alternative to preferential attachment is link selection13. In
link selection, the newcoming node selects a link at random from the
ones that exist in the network (Figure 17.8(a)). Then, it connects with
one of the two nodes connected by that edge – choosing uniformly
at random between the two (Figure 17.8(b)). Cumulative advantage
arises because nodes with more links are more likely to be selected,
thus getting more links on average (Figure 17.8(c)). No matter which
link you select, the central hub is connected to it.
1 / 3
1 / 3
1 / 3
(a)
1 / 2
1 / 2
(b)
1 / 2
1 / 6
1 / 6
1 / 6
(c)
Figure 17.8: Adding a new
node with the link selection
model. (a) Pick an existing
link at random. (b) Pick one
of the two nodes connected by
that link. (c) Connect to it. The
probabilities of connecting to
each node in this process are
the ones floating next to it.
A third alternative from preferential attachment and link selection
is the copying model. Just like in link selection, the newcoming node
has no information about the network, it just picks something uni-
formly at random. Differently from the link selection model, here it
picks another existing node, rather than a link (Figure 17.9(a)). It then
copies one of its connections (Figure 17.9(b)). You can see again how
it’s more likely to connect to the hub: the hub has more neighbors,
thus it is more likely to select one of its neighbors. Moreover, the
neighbor of a hub is likely to be low degree, increasing the chances
of selecting the hub in the copying step (Figure 17.9(c)). The copy-
ing model is based on an analogy on how webmasters create new
hyperlinks to pre-existing content on the web14.

<!-- p.254 -->
254
the atlas for the aspiring network scientist
1 / 4
1 / 4
1 / 4
1 / 4
(a)
(b)
1 / 12
3 / 4
1 / 12
1 / 12
(c)
Figure 17.9: Adding a new
node with the copying model.
(a) Pick an existing node at
random. (b) Copy one of its
connections. (c) The probabili-
ties of connecting to each node
in this process are the ones
floating next to it.
It is easy to see why a network generated with either of these three
models has a single connected component. Since you always connect
a new node with one that was already there, there is no step in which
you have two distinct connected components. Thus, any cumulative
advantage network following any of these models will have all its
nodes in the same giant connected component, as it should.
These networks also have short diameters and average path
lengths. Mechanically it is easy to see why. Hubs with thousands
of connections can be used as shortcuts to traverse the network.
Mathematically, the diameter of a preferential attachment network
grows as
log |V|
log log |V|, thus very slowly, slower than a random graph.
Figure 17.10 shows some simulations, comparing the average path
length of a Gn,m and a preferential attachment network with the same
number of nodes and the same number of edges, as their size grows.
 1
 2
 3
 4
 5
 6
 10
 100
 1000
APL
|V|
Gn,m
PA
Figure 17.10: The average short-
est path length (y axis) for
increasing number of nodes (x
axis) for Gn,m (blue) and prefer-
ential attachment (red) models,
with the same average degree.
These models also reproduce power law degree distributions –
that’s what they were developed for. In fact, you can calculate the
exact degree distribution exponent for the standard preferential
attachment model, which is α = 3. This is independent from the
m parameter, meaning that you cannot tune it to obtain different
exponents (obviously, you might get different exponents because of
the randomness of the process, but as |V| →∞, then α →3). If you
want to reproduce a real world network with α = 2, you cannot use
the basic preferential attachment model.
However, there is a peculiar aspect about their degree distributions
that is worth considering. As you saw from all examples, the cumu-
lative advantage applies especially to “old” nodes. The earlier the
node entered in your structure, the more likely it is to become a hub.

<!-- p.255 -->
understanding network properties
255
15 Lada A Adamic and Bernardo A
Huberman. Power-law distribution of
the world wide web. science, 287(5461):
2115–2115, 2000
16 I’m very optimistic about the success
of this book.
17 Fragkiskos Papadopoulos, Maksim
Kitsak, M Ángeles Serrano, Marián Bo-
guná, and Dmitri Krioukov. Popularity
versus similarity in growing networks.
Nature, 489(7417):537–540, 2012
This is especially easy to see in preferential attachment: the first node
getting the second edge in Figure 17.7 already has an advantage that
newcomers are unlikely to match.
If you look at a degree distribution of a preferential attachment
model, you’ll find the old nodes in the tail – the hubs – and the
head is going to be mostly composed by “young” nodes. I show
an example in Figure 17.11. Put it another way, there is a positive
correlation between a node’s age and its degree. This is particularly
interesting because that is not something we observe in real world
systems15. For instance, you could argue that, on the web, the num-
ber one website at the moment is google.com. However, google.com
isn’t the oldest website in the world. The web was already four years
old when google.com was created. Moreover, readers a hundred
years from now16 might not even know what google.com is, because
something replaced it.
10-6
10-5
10-4
10-3
10-2
10-1
100
100
101
102
103
104
105
106
p(k>=x)
x
“Young”
nodes
“Old” nodes
Figure 17.11: The age effect in
the degree distribution of the
preferential attachment model.
There are ways to tweak the classical preferential attachment
model to fix some of its issues. For instance, one way is to balance
popularity and similarity17. To determine where the connections
of a new node attach to, the classical preferential attachment uses
exclusively the popularity of the already present nodes: the more
connections a node has, the more it’ll gather. However, nodes will
want to connect to other nodes that are similar to them – we’ll see
this real world tendency when we’ll discuss about homophily in
Chapter 30. Thus, if you have metadata about how similar two
nodes are, you can create a model where this similarity score is as
important as a node’s popularity to determine which nodes will
connect to it when they first arrive in the network.
From the examples made so far, you probably figured out that
there’s another thing missing: clustering. In particular, so far I made
simple examples where a newcoming node will add only one edge
to the network (the parameter m is equal to one). If we add one node
and one edge at a time it is impossible to create triangles.

<!-- p.256 -->
256
the atlas for the aspiring network scientist
18 Petter Holme and Beom Jun Kim.
Growing scale-free networks with
tunable clustering. Physical review E, 65
(2):026107, 2002
You could set the parameter m > 1 to add two or more edges per
new node, but that helps only to a certain point: it’s not so likely
to strike two already connected nodes thus creating a triangle. The
preferential attachment model has a higher clustering than a random
Gn,p one, but not by much. It is still a far cry from the clustering
levels you see in real world networks. Moreover, this is only true for
m > 1. In that case, you add more than one edge per newcomer node,
which means you end up losing the head of your distribution. The
network will not contain a single node with degree equal to one.
Thus the clustering in these cumulative advantage models is much
lower than real world networks, and there are no communities –
because everything connects to hubs which make up a single core.
There are some extensions of the model which try to include clus-
tering18. At every step of this model you have a choice. You either
add a node with its links, or you just add links between existing
nodes without adding a new one. The probability of taking that step
regulates the clustering coefficient of the network.
However, triangles close randomly, thus we have no communities
just like in the small world model. If we want to look at models
which generate more realistic network data, we have to look at the
ones I discuss in the next chapter.
17.4
Summary
1. To explain the high clustering and small diameter in real world
networks we could use the small world model by Watts and Stro-
gatz. In it, we place nodes on a regular distance in a low dimen-
sional space and connect them to k of their neighbors, ensuring
high clustering. We then create few shortcuts connecting pairs of
nodes at random with probability p, ensuring a small diameter.
2. The small world model has no communities, which you could
generate with a caveman graph: a ring of cliques. However, the
caveman graph has a long diameter.
3. To explain power law degree distributions you could use a prefer-
ential attachment model. In it, you grow the network one node at
a time. Each node brings m random connections. The probability
of connecting to a node u already present in the graph is propor-
tional to u’s degree. This model has low diameter, but also low
clustering.
4. Alternative models recreating power law degree distributions are
the link selection and the copying models.
