# IX Mesoscale > Core-Periphery > Models

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 451-454. Cite as [Atlas/242_models.md p.N].

<!-- p.451 -->
core-periphery
451
6 Stephen P Borgatti and Martin G
Everett. Models of core/periphery
structures. Social Networks, 21(4):
375 – 395, 2000. ISSN 0378-8733.
doi: https://doi.org/10.1016/S0378-
8733(99)00019-2
communities in complex networks. Finally, I’ll connect core-periphery
structures with a few real world dynamics that might be able to
generate them.
32.1
Models
There are many ways to extract core-periphery structures from
your networks. However, two methods dominate in the literature,
especially in sociology. These are the discrete and the continuous
model6.
Discrete
Core-periphery networks emerge when all nodes belong to a single
group. Some nodes are well connected while others, while still
being part of that group, are not. In a pure idealized core-periphery
network the nodes can be classified strictly into two classes. The
core nodes are the one with a high degree of interconnectedness.
The periphery nodes are the rest, the ones that are only sparsely
connected in the network.
C
p
p
Nothing
here
Figure 32.1: A toy example of
the Discrete Model for core-
periphery structures. This
adjacency matrix shows, high-
lighted in blue, a dense area of
the network with many connec-
tions. In green, a sparser area:
the periphery. Connections only
go to (or from) a core member,
meaning that in the main diago-
nal in the peripheral area there
are no entries larger than zero.
There can be only two types of connections: between core nodes
– which is the most common edge type, since the core is densely
connected – and between a core-periphery pair. Peripheral nodes do
not connect to each other. In the adjacency matrix, which I show in
Figure 32.1, there’s a big area with no connections. This is known
as the “Discrete Model”. It is a very strict one, and rarely real world
networks comply with this standard. A perfect discrete model in
which the core is composed by a single node is a star.
If you want to detect the core-periphery structure using the dis-
crete model, you have a simple quality measure you want to maxi-
mize. This is ∑
uv
Aij∆uv, with A being the adjacency matrix, and ∆a
matrix with a value per node pair. An entry in ∆is equal to one if
either of the two nodes is part of the core.

<!-- p.452 -->
452
the atlas for the aspiring network scientist
Since A is immutable, your quest is to find the best ∆such that
the sum is maximized, i.e. you are capturing all edges established
between a core node and all other nodes in the network. In a network
following the perfect discrete model, this sum is equal to |E| the
number of edges in a network.
Of course, you cannot compare the “coreness” of two different
networks unless they have the same number of nodes and edges,
because this measure will take different expected values. That is
why, sometimes, you can simply calculate the Pearson correlation
coefficient between A and ∆.
Without going into details of specialized algorithms, one can find
the best ∆using classical randomization algorithms. Options are
genetic algorithms, simulated annealing, or basin hopping.
Continuous
Reality rarely conforms with strict expectations. Having only two
classes in which to put nodes is exceedingly restrictive. What if nodes
can be sorted in three classes? What if a semi-periphery exists? This
is an enticing opportunity, until you realize that you could also ask:
why three classes? Why not four? Why not five? Why not... you get
the idea.
Figure 32.2: A toy example
of the Continuous Model for
core-periphery structures.
This network shows a densely
connected core (blue), a pure
periphery whose nodes do not
connect to each other (green),
and an intermediate stage
which is not dense enough to
be part of the core, but whose
nodes still connect to each other
(purple).
This is where the Continuous Model comes into play. Looser than
the Discrete Model, in the Continuous Model we have an arbitrary
number of classes for the nodes beyond the core. The intermediate
classes can interconnect with each other and with the periphery
proper, just in a looser way than the core proper. I show an example
in Figure 32.2.
To be more precise, rather than creating an arbitrary number of
classes, we assign to each node a “coreness” value. Mathematically
speaking, the difference with the discrete model is tiny. The quality

<!-- p.453 -->
core-periphery
453
7 M Puck Rombach, Mason A Porter,
James H Fowler, and Peter J Mucha.
Core-periphery structure in networks.
SIAM Journal on Applied mathematics, 74
(1):167–190, 2014
8 Xiao Zhang, Travis Martin, and
Mark EJ Newman. Identification of
core-periphery structure in networks.
Physical Review E, 91(3):032803, 2015
measure we want to optimize is still ∑
uv Auv∆uv. However, now the
entries of ∆are not binary any more. Instead we have ∆uv = cucv,
with cu being the coreness value of node u.
For instance, we could say that, in Figure 32.2, the nodes in the
blue circle have coreness equal to 1, the ones in purple have coreness
equal to 0.5, and the rest has coreness equal to 0. If you force nodes
to have a coreness of either 1 or 0, you’re back in the discrete model.
How could one establish the cu values for the Continuous Model?
I already mentioned the k-core centrality algorithm from Section 14.7
in this chapter. This could be a good choice, because we know that
nodes with low k-core centrality have a low degree, while nodes with
a high k-core value tend to connect to each other in a core.
Of course, that is an a priori approach: it fixes your ∆, which may
or may not fit your data well. The alternative is to use a technique
similar to the ones I mentioned before, to build your ∆via the c
vector in such a way that your quality measure is maximized.
Other Approaches
The continuous model is powerful, but it doesn’t really tell you much
on how you should build your ci values. Rombach et al.7 propose
a way to build such vector, introducing two parameters, α and β. β
determines the size of the core, from the entirety of the network to
an empty core. α regulates the c score difference between the core
classes. If a node u at a specific core level has a score cu, the node v
at the closest highest core level will have cv = α + cu – or, really, any
function taking α as a parameter.
(a) ∆uv = cucv
(b) ∆uv = cu + cv
(c) ∆uv =
5p
c5u + c5v
Figure 32.3: Some matrix masks
you can use to build ∆. The
darkness of the color is directly
proportional to how much
the core value combination
contributes to ∆. Matrices are
sorted so that the top-left corner
shows the value for cu = cv = 1
and the bottom-right corner
shows the value for cu = cv = 0.
Another freedom you can take is to build ∆differently. In the stan-
dard continuous model, we build it via multiplication: ∆uv = cucv.
An alternative is to build it via a p-normalization: ∆uv =
pq
cp
u + cp
v.
The higher p, the more weight you’re putting into a classic discrete
model core. Figure 32.3 shows the different effects of different criteria
to build ∆.
Other approaches in the literature make use of the Expectation
Mazimization or the Belief Propagation algorithms8.

<!-- p.454 -->
454
the atlas for the aspiring network scientist
9 Athen Ma and Raúl J Mondragón.
Rich-cores in networks. PloS one, 10(3):
e0119678, 2015
10 Federico Battiston, Jeremy Guillon,
Mario Chavez, Vito Latora, and Fabrizio
De Vico Fallani. Multiplex core–
periphery organization of the human
connectome. Journal of the Royal Society
Interface, 15(146):20180514, 2018
11 Jeremy Guillon, Mario Chavez, Fed-
erico Battiston, Yohan Attal, Valentina
La Corte, Michel Thiebaut de Schotten,
Bruno Dubois, Denis Schwartz, Olivier
Colliot, and Fabrizio De Vico Fallani.
Disrupted core-periphery structure
of multimodal brain networks in
alzheimer’s disease. Network Neuro-
science, 3(2):635–652, 2019
All methods discussed so far detect the core via a statistical infer-
ence or the development of a null model. Thus there are issues of
scalability when you need to infer the parameters of the model to
make the proper inference. Alternative methods exploit the fact that
the core is densely connected and nodes have a high degree. Thus,
the expectation is that a random walker would be trapped for a long
time in the core9. By analyzing the behavior of a random walker, one
could detect the boundary of the core.
What about multilayer networks (Section 7.2)? Does it make sense
to talk about a core in a network spanning multiple interconnected
layers? The analysis of some naturally occurring multilayer networks,
for instance the brain connectome10,11, suggest that it is. However, I
would say that at the moment of writing this paragraph, a systematic
investigation of core-periphery in multilayer networks, along with
a general method to detect them, is an open problem in network
science.
32.2
Tension with Communities
There is a tension between core-periphery structures (CP) and the
classical community discovery (CD) assumption: in CP there isn’t
space for communities, given that there’s only one dense area and
everything connects to it. In CD, there’s little space for peripheries,
and there are multiple cores.
You can see this mathematically. For simplicity, let’s consider the
discrete model: ∑
uv Aij∆uv. There is a strong correlation between being
an high degree node and being in the core: after all, the nodes in
the core are highly connected. We’ll see that a community is a set of
nodes densely connected to each other. Thus, nodes in a community
have a relatively high degree and should be considered part of the
core. So, for all nodes deeply embedded in a community, ∆uv = 1.
However, a traditional community is also sparsely connected to
nodes outside the community. This means that, if nodes u and v
are in different communities, likely Auv = 0. But we just saw that
their ∆uv should be 1 because they have high degree! All of that
score is wasted! Maximizing the quality function would imply to
put all nodes in the same core, sacrificing the defining characteristic
of a core: the fact that nodes in it should tend to connect to each
other. Figure 32.4 shows the difference between the two archetypal
meso-scale organizations.
This is problematic since we have evidence that core-periphery
structures are ubiquitous, and so are communities. There are a
couple of explanations we can use to restore our sanity.
The first explanation is realizing that every network lives on a
