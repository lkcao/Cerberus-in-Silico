# V Synthetic Graph Models > Understanding Network Properties > Path Lengths

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 248-251. Cite as [Atlas/135_path_lengths.md p.N].

<!-- p.248 -->
248
the atlas for the aspiring network scientist
(a)
(b)
(c)
(d)
Figure 17.1: (a) First step of
cavemen: decide the size of
the cave. (b) Second step: de-
cide the number of caves. (c)
Third: make each cave in a
clique. (d) Finally connect the
nearest caves via random cave
members.
2 Duncan J Watts and Steven H Stro-
gatz. Collective dynamics of ‘small-
world’networks. nature, 393(6684):440,
1998
17.1(c)). Each cave “elects” a random member which will connect to a
random member of the nearest cave on the left, and another member
to connect to the nearest cave to the right (Figure 17.1(d)). That’s it:
the cavemen model.
By construction, the cavemen model has only one component,
because the caves are always connected with their nearest neighbors.
However, the cavemen model is worse than Gn,p in approximating
realistic diameters. To go from one cave to the farthest one in the
network it takes a really long path. The degree distribution is also
weird: in the example of Figure 17.1, all nodes inside a cave have
the same degree (equal to three) and the nodes in between caves all
have degree equal to four. Needless to say, this system with only two
distinct degree values isn’t found anywhere in natural networks.
So why do we want this type of graph? Well, differently from
Gn,p, cavemen gives us clustering and communities. Having such
well separated groups – the caves – makes it an ideal dataset to test
whether your community discovery algorithm is working or if it
is returning random results. You can’t get anything clearer than a
clique with just two edges pointing outwards.
17.2
Path Lengths
The small-world model is a more famous model developed by the
same author2. It also models high clustering, but its primary target
was to explain small diameters, which were discovered in real world
social networks by Milgram, as I showed in Section 13.3. In a small
world we start from you. You are standing in a certain point in
space. Then there are other people, also in their spots. You can only
communicate with people that are nearby you, because they are the
ones who can listen to you. Their sets of listeners overlap with yours,
because you’re all nearby each other. But, since they are not exactly
occupying your position, there are some folks whom you can reach
and they cannot, and vice versa. They can talk to an extra neighbor.
And so can their neighbors, to infinity.
This creates a regular network, a lattice, where each node is the
same as each other node. This is a simple network. Figure 17.2

<!-- p.249 -->
understanding network properties
249
Figure 17.2: The first step of
a small world model: each in-
dividual can talk to their four
most immediate neighbors.
3 Mark EJ Newman and Duncan J Watts.
Renormalization group analysis of the
small-world network model. Physics
Letters A, 263(4-6):341–346, 1999
provides a simple visualization. To use a more formal language, in
the first step of a small world model you put nodes into a single
dimensional space and connect them with their k nearest neighbors –
with k being the first parameter of the model that you can specify.
Figure 17.3: The second step of
a small world model: random
individuals can talk to someone
in the network, no matter their
physical locations.
However, sometimes, two folks can talk at distance, maybe because
they have each other phone number. And so a shortcut is made, as I
show in Figure 17.3. Formally, you establish a rewiring probability p
– the second parameter of the model. For each edge you toss a coin: if
it lands on heads you delete the edge and you rewire it by picking a
random destination. In variants of the model3 you do not delete the
original edge: for each existing edge you have a certain probability to
pick an additional random destination for one of the two connected
nodes.
(a)
(b)
(c)
Figure 17.4: The steps of the
small world mode: (a) Place
nodes in a one-dimensional
ring space. (b) Connect each
node with its k nearest neigh-
bors. (c) Randomly rewire
edges according to the parame-
ter p.
Figure 17.4 shows the full process. Again, by construction we
don’t need fancy math to prove that this model generates a single
component. Since each node connects to a few nearest neighbors we
have one component by default. In the rewiring model you could
divide the network in separated components by unlucky rewiring

<!-- p.250 -->
250
the atlas for the aspiring network scientist
4 Unless you set k = 2, then the
clustering would be zero. But why
would you set k = 2 in a small world
model? People are weird.
draws, but this is pretty unlikely, especially for high k values. Any-
how, given how unlikely this is, we can say that the small world
model properly recovers the giant connected component property of
real world networks.
Differently from cavemen, this time we have short paths. They are
regulated by the rewiring probability p. Rewiring creates bridges that
span across the network. Even a tiny bridge probability can connect
parts of the network that are very far away. Thousands of shortest
paths will use it and will be significantly shorter.
Still, the degree distribution of a small world model is very weird.
If p is low, it looks like a cavemen graph, because almost all nodes
will have the same number of neighbors. If p is high it means that
we are practically rewiring every edge in the graph. At that point,
randomness overcomes every other feature of the model, and the
result would be almost indistinguishable from a Gn,p model. We have
high clustering because each connection that we don’t rewire will
create triangles with some of the neighbors of the connected nodes4.
Figure 17.5: A small world
graph with 200 nodes, aver-
age degree ¯k equal to 8, and
rewiring probability p = 0.01.
However, high clustering does not necessarily mean that you are
going to have communities. In fact, a small world model typically
doesn’t have them. The triangles are distributed everywhere uni-
formly in the network. There are no discontinuities in the density,
no differences between denser and sparser areas. This is especially
evident for high k and low p: as I show in Figure 17.5, small world
networks with such parameter combinations just look like odd
snakes without clear groups of densely connected nodes. This is a
precondition to have communities, and so you cannot find them in a
small world model.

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
