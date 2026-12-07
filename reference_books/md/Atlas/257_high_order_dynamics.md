# IX Mesoscale > High-Order Dynamics

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 474-475. Cite as [Atlas/257_high_order_dynamics.md p.N].

<!-- p.474 -->
34
High-Order Dynamics
Networks are a great tool to represent a complex system in a simple
and elegant way. They embed most of their subtleties into a coherent
structure. However, if you only look at the structure you might
miss part of the story. This is especially true if you’re interested in
knowing how different agents act in it.
For instance, consider air travel. The airlines give you the structure,
by deciding from where their planes take off and to where they land.
And, if you’re interested only in studying how different airports
connect together, that is all you need to know. But you might instead
want to study the behavior of the passengers taking those flights.
In this case, the structure itself might be misleading. If you ever
made some air travel, you know that, in most cases and especially for
long trips, you would take connecting flights. Meaning that you will
hop through one or more airports before you reach your intended
destination from your origin.
But, if all you look at is the structure of flights, you’re not going to
be able to recover such information. When a traveler boards in u and
jumps off in v, if all you have is the structure, you only know that
they are going to either stay in v or go to one of v’s neighbors, maybe
even back to u. If you want to really model the traveler’s behavior,
you need some sort of memory, you need to know they arrived from u
into v. The next step is not dependent exclusively on the fact we’re in
v.
Figure 34.1 shows an example of this. The network might have
equal weights on the edges, because from the central airport there is
an equal number of flights or passengers in each link. Thus, all we
can say is that all steps from the central node are equally likely (left).
However, from observed data, we might see that some second steps
– from our given origin – are much more likely than others (right).
In this case, we cannot trust the unweighted edges at face value: we
need to take this additional information into account.
When you start talking about memory, you’re talking about higher

<!-- p.475 -->
high-order dynamics
475
No Memory
With Memory
Figure 34.1: An example of pos-
sible high order dynamics. The
blue arrow shows the first step,
while the green arrows show
the potential second steps.
1 Ginestra Bianconi and Christoph
Rahmede. Network geometry with
flavor: from complexity to quantum
geometry. Physical Review E, 93(3):032315,
2016
order dynamics – for a refresher on the terminology, see Chapter 2.
In this chapter, we’ll explore three ways of embedding high-order
interactions in your network. The first two are structural, the latter is
algorithmic. The first is by using simplicial complexes. These don’t
have memory, but have a way to encode many-to-many relationships,
which can handle a large variety of high order interactions. Then
we’re moving to explicitly encoding memory into your network anal-
ysis workflow. You can either modify your network data, embedding
the higher order dynamics into the structure; or you can modify your
algorithm.
34.1
High Order with Simplicial Complexes
I defined the terminology and some basic facts about simplicial
complexes in Section 7.3, and showed how to generate one in Section
18.1. We’re focusing on complexes here even though, technically,
some of the things you can do with simplicial complexes you can also
do with hypergraphs. But simplicial complexes are more flexible and
completely contain hypergraphs.
Simple High Order Statistics
There are a bunch of simple analyses you can do with simplicial
complexes. The first is generalizing the degree. In a network without
simplices, the degree is only a property of a node. But in a simplicial
complex, each face has a generalized degree1. With kd,m we can
indicate the number of d dimensional simplices incident on an m-face
– with m < d. Consider Figure 34.2. The k2,0 of node 4 is four. That’s
because we’re looking at d = 2, i.e. 2-simplices – also known as
triangles –, on an m = 0 face – which is a node. Node 4 gets three
2-simplices from its 3-simplex connecting it to nodes 6, 7, and 8, and
another 2-simplex with nodes 2 and 3. On the other hand, the k2,1
of edge (4, 8) is two. The 1-simplex – i.e. edge – (4, 8) participates in
two 2-simplices – i.e. triangles – with nodes 6 and 7.
