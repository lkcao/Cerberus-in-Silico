# IX Mesoscale > High-Order Dynamics > High Order with Simplicial Complexes

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 475-481. Cite as [Atlas/258_high_order_with_simplicial_complexes.md p.N].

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

<!-- p.476 -->
476
the atlas for the aspiring network scientist
1
2
3
4
5
6
7
8
Figure 34.2: An example of
simplicial complex. The blue
shades represent the two sim-
plices in the complex.
There is a special generalized degree that we call “incidence”. This
is kd,d−1 −1, i.e. the number of d dimensional simplices incident
on a face that is one dimensional step below them, so a d −1 face.
Incidence is important to define manifolds, but before we do that
we also need to expand the concept of connected component in a
simplicial complex.
A d-connected component is the set of adjacent facets of at least
dimension d. Two facets of dimension d are connected if there is
a sequence of simplices of at least dimension d that allows you to
go from one to the other. A 0-connected component is the same as
the notion of connected component in a normal network, since 0-
simplices are vertices and thus any edge connecting two 0-simplices
will make them part of the same 0-connected component. The 1-
connected component is a little more tricky. Consider Figure 34.3.
3
7
9
8
11
12
13
6
4
14
1
10
5
15
2
Figure 34.3: A simplicial com-
plex. The blue shades represent
the two simplices in the com-
plex. A darker shade indicates
simplices that overlap.
The simplicial complex has three 1-components: {1, 4, 5, 6, 7, 8, 9, 10},
{10, 11, 12, 13, 14, 15}, and {1, 2, 3}. That is because nodes 1, 3, and 4
make up a triangle but not a simplex, so there is no simplex of di-
mension at least 1 connecting those 1-simplices together – there are
only 0-simplices, the nodes themselves. The complex only has a 2-
component: {5, 6, 7, 8, 9}. There are other facets of dimension 2, but
they are only connected by a 1-simplex, so they do not make up a
2-component.
Now we can define a manifold. A manifold is a simplicial complex
that is d connected and all its d faces have incidence of either 0 – i.e.

<!-- p.477 -->
high-order dynamics
477
they are not connected – or 1 – i.e. they only have a single incident
face. Figure 34.4(a) shows a case that is not a manifold, because there
is a face with incidence larger than one, while Figure 34.4(b) shows a
manifold.
(a)
(b)
Figure 34.4: Simplicial com-
plexes with simplices shaded in
blue. (a) Not a manifold. (b) A
manifold.
High Order Processes on Simplicial Complexes
The reason why you want to work with simplicial complexes is not
because of slightly fancier network measures: it is because you want
to study processes where these high order interactions can make a
difference. Of course, there are too many to report on them all, so I
picked three that can hopefully give you a taste of the possibilities in
front of you. We’re going to see briefly the problems of synchroniza-
tion, percolation, and epidemics.
Networks have been used to study synchronization for a long
time. One classical example is thinking of nodes as neurons who are
firing at random intervals. Each node fires with a frequency that is
drawn uniformly at random. However, nodes that are connected will
influence each other. At each pulse, their frequencies will get closer
and closer together – a process regulated by a synchronization speed
parameter σ. Figure 34.5 shows a simple example, where nodes get
synchronized over time.
Figure 34.5: Synchronization on
a network. The shaded portion
of each node is proportional
to its firing frequency. From
left to right we progress over
time, with nodes changing their
frequencies according to the
ones of their neighbors.
This process has a phase transition. If σ is too low, no or very few
nodes will synchronize. Beyond a critical value of σ, the fraction of
nodes that is firing at the same rate will start to increase abruptly,
until it reaches almost the entirety of the network. Figure 34.6(a)

<!-- p.478 -->
478
the atlas for the aspiring network scientist
Fraction of Nodes in Sync
Critical
Threshold
(a)
Fraction of Nodes in Sync
Critical
Threshold ~ 0!
(b)
Figure 34.6: Different synchro-
nization dynamics: fraction of
nodes at the same frequency (y
axis) at a given σ value (x axis).
(a) No many-to-many interac-
tions. (b) With many-to-many
interactions.
2 Per Sebastian Skardal and Alex
Arenas. Abrupt desynchronization
and extensive multistability in globally
coupled oscillator simplexes. Physical
review letters, 122(24):248301, 2019
3 Ana P Millán, Joaquín J Torres, and
Ginestra Bianconi. Explosive higher-
order kuramoto dynamics on simplicial
complexes. Physical Review Letters, 124
(21):218301, 2020
4 Reza Ghorbanchian, Juan G Restrepo,
Joaquín J Torres, and Ginestra Bianconi.
Higher-order simplicial synchroniza-
tion of coupled topological signals.
Communications Physics, 4(1):120, 2021
5 Ginestra Bianconi and Robert M Ziff.
Topological percolation on hyperbolic
simplicial complexes. Physical Review E,
98(5):052308, 2018
6 Nicholas W Landry and Juan G
Restrepo. The effect of heterogeneity on
hypergraph contagion models. Chaos:
An Interdisciplinary Journal of Nonlinear
Science, 30(10), 2020
7 Iacopo Iacopini, Giovanni Petri, Alain
Barrat, and Vito Latora. Simplicial
models of social contagion. Nature
communications, 10(1):2485, 2019
shows how the fraction of synchronized nodes evolves for increasing
values of σ.
When you run this model on a simplicial complex, you enable
many-to-many interactions: now nodes in a simplex will all influence
each other at the same time. There are many ways to define such a
model2,3,4, but one key result is that the critical σ threshold tends to
go to zero – as Figure 34.6(b) shows. In practice, when you enable
many-to-many interactions, you will always see at least some syn-
chronization in the system, even for small synchronization strength σ,
which you would not see it if many-to-many interactions were to be
disabled.
With percolation, I intend the catastrophic network failures I
discussed in Chapter 22. In that case, we saw that nodes or edges
could fail, and their failures could propagate (= percolate) through
the network, causing a chain reaction. In simplicial complexes, you
can have simplices failing as well. The classical case of node or edge
failure is a d = 1 type of failure. But you can have also simplices
failing at d = 2, which means you have a certain probability triangles
will fail5. And it goes without saying that you can experience failures
at higher dimensions d.
Finally, in epidemics you can expand the SI and related models
I explained to you in Chapters 20 and 21. In the basic model, you
have a certain probability of transitioning β if you have a contact with
an infected individual. When you have simplices, you can have a
different transition probability if you are involved in a simplex with
an infected individual. This models well the case when you enter
a room and you don’t particularly interact with anyone, but you’re
in the same space with someone infected. That’s a many-to-many
interaction, given that there could be multiple (potentially infected)
people in the room.
So now you have, say, a β1 for the normal face-to-face interactions
– which are a d = 1 simplex –, a β2 for a many-to-many interaction
with two people – because that’s a d = 2 simplex –, and so on6,7...
What we normally do when we ignore many-to-many interactions is

<!-- p.479 -->
high-order dynamics
479
8 Zhihao Wu, Giulia Menichetti,
Christoph Rahmede, and Ginestra
Bianconi. Emergent complex network
geometry. Scientific reports, 5(1):10073,
2015
that we only study the fraction of infected individuals for different
values of β1. This basically means we assume β2 = 0, and we get
a given function telling us how much we’re screwed given how
infective at the face-to-face level a disease is.
However, Figure 34.7 shows you that, if β2 > 0, then the contagion
will happen faster and will infect more nodes than we would expect
for the same value of β1.
Fraction of Infected Nodes
Figure 34.7: The fraction of in-
fected nodes (y axis) for a given
value of β1 (x axis) and β2 (line
color).
Generating High Order Networks
Another reason to love manifolds – besides enabling the interesting
high order dynamics we just saw – lies in their generative power.
For the rest of the section we assume a manifold with d = 2. In any
d-manifold, you can classify links as either saturated or unsaturated.
A link is saturated if it is part of exactly d simplices. If not, it is
unsaturated. Once you classify the links you have, you can grow the
manifold in two ways. First, you can pick a single unsaturated link
with probability 1/|Eu|, with Eu being the set of saturated links, and
saturate it by gluing a triangle to it – which implies that you need
to also add a node with which to close the triangle. Second, with
probability p – which is a parameter you can choose – you can find
two unsaturated links and add the simplex to saturate them – this
does not add a node. Figure 34.8 shows how these two moves look
like.
If you do this, you can grow a manifold8. The reason why this is
cool is because, with properly defined parameters d and p, you can
reproduce a lot of real world properties in your manifold – which
was the holy grail of Chapter 17. For some specific d and p values –
for Figure 34.9 I set p = 0.5 and d = 2 – you obtain a small world
network, with a broad degree distribution, high clustering, and high
modularity as well. This hints at the fact that these sort of high order
interactions might play a role in the formation of many real world
networks.
The cool thing about generating manifolds this way is that, with
a slightly more advanced model, you can have a single network

<!-- p.480 -->
480
the atlas for the aspiring network scientist
(a)
(b)
Figure 34.8: Two rules to grow
a manifold. The blue shade is
for the simplices already in the
manifold, the added simplex
is in green. (a) Adding a sim-
plex to an unsaturated link. (b)
Saturating two links.
Figure 34.9: A manifold grown
with the rules from Figure 34.8.
The node color is its community.
The node size is proportional to
its degree.
9 Owen T Courtney and Ginestra
Bianconi. Weighted growing simplicial
complexes. Physical Review E, 95(6):
062301, 2017
generating process that generates a wide variety of other models.
With suitable choices of d and p, you can have Gn,p model, or a
preferential attachment one, and you get clustering and communities
for free.
Just like edges, simplices can also have weights, and these weights
can be used meaningfully to enhance the network generating pro-
cess9. Even more interestingly, we can assign an energy value to
each node – an arbitrary non-negative number. The nodes pass their
energy to the face they belong to. This energy acts like a weight but,
since it comes from the node, will lead to different dynamics when
growing the network – again regulated by a parameter of your choice.
Depending on the values of this parameter, your manifold’s proper-
ties will approach the ones of different quantum states: Fermi-Dirac,
Boltzmann, or Bose-Einstein – which, admittedly, sounds unbeliev-
ably cool, but I will stop here because my quantum physics isn’t
exactly up to the standards required to discuss this. The excellent

<!-- p.481 -->
high-order dynamics
481
10 Ginestra Bianconi. Higher-order
networks. Cambridge University Press,
2021
11 Hanlin Sun and Ginestra Bianconi.
Higher-order percolation processes on
multiplex hypergraphs. Physical Review
E, 104(3):034306, 2021
book by Bianconi10 is what you should use to quench your knowl-
edge thirst.
Additionally, there are models that can generate multilayer simpli-
cial complexes11.
Suppose that you find simplices cool, but you already have your
network – so generating a manifold is not an option, However, your
network is not a simplicial complex. What do you do? Technically,
you can make any arbitrary network into a simplicial complex. You
can consider every clique in the network as a simplex and perform
the analyses I described on that structure.
You should be careful about one thing, though. As I told you
in Section 7.3, you can do the opposite operation: every simplicial
complex can be reduced to a normal complex network by ignoring
the simplices and treating them like cliques. However, these two
operations – simplices to cliques and cliques to simplices – are not
commutative. If you apply them one after the other, you’re not going
to go back to your original simplicial complex – bar weird coinci-
dences. Figure 34.10 shows you a case in which a clique of four
nodes was actually made up by two 2-simplices rather than being
a 3-simplex, and therefore the reconstruction by cliques leads to a
different simplicial complex.
Figure 34.10: From left to right:
a simplicial complex with two 2-
simplices, its skeleton, the sim-
plicial complex reconstructed
by assuming each clique in a
network is a simplex.
34.2
Embedding Memory into the Structure
A natural way to have higher order memory in your network anal-
ysis is by embedding it into the structure itself. This is a powerful
approach, because it allows you to use any non-high-order algorithm
you want. You have the entirety of the network analysis toolbox at
your disposal. The price you have to pay is that you need to keep
track of your operation. You need to reconstruct the original structure
if you want to properly interpret your results.
This practically boils down to performing a pre-processing on your
data structure and a post-processing on your results. Here we focus
mainly on the pre-processing as, hopefully, how to post-process the
results should be straightforward. Unfortunately, the pre-process is
not going to be as simple as I make it to be in Figure 34.1. You cannot
simply re-weight your edges, because the re-weighting would be
dependent on the current position of the agent in the network. Thus
