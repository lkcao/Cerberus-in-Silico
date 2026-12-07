# IX Mesoscale > Core-Periphery > Emergence from Social Behavior

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 456-458. Cite as [Atlas/244_emergence_from_social_behavior.md p.N].

<!-- p.456 -->
456
the atlas for the aspiring network scientist
13 Jaewon Yang and Jure Leskovec.
Overlapping communities explain core–
periphery organization of networks.
Proceedings of the IEEE, 102(12):1892–
1902, 2014
14 Fabio Della Rossa, Fabio Dercole, and
Carlo Piccardi. Profiling core-periphery
network structure by random walkers.
Scientific reports, 3:1467, 2013
15 Daniel A Hojman and Adam Szeidl.
Core and periphery in networks. Journal
of Economic Theory, 139(1):295–309, 2008
16 Harold Hotelling. Stability in competi-
tion. The Economic Journal, 39(153):41–57,
1929
17 Constantinos Apostolos Doxiadis et al.
Ekistics; an introduction to the science
of human settlements. 1968
related to overlapping communities (Chapter 38). These communities
allow nodes to belong to multiple groups at the same time. These
nodes in between communities can be considered a special core of
the network13, bringing together the community structure with the
core-periphery organization.
Alternative explanations use the power of random walkers to ex-
plain core-peripheries14, an approach that is also commonly used in
community discovery. Other models attempt to embed nodes into a
spatial dimentions, showing how this can create core-periphery struc-
tures15. It is following this example that I’ll try to draw a connection
between core-periphery and some well studied aspects of economics
in the next section.
32.3
Emergence from Social Behavior
The emergence of core-periphery structures can be observed in many
systems. I’ll make one example from economic geography.
Consider Hotelling’s law16. Suppose that you are on a beach
with two ice cream vendors of equal quality. People want ice cream
and, since the two vendors offer the same quality, the customers
will go to the closest vendor. Therefore, a rational vendor would
move their stand so that it can capture the people in the middle. The
other vendor would do the same. The solution is an equilibrium in
which vendors concentrate in the middle, even though that means
increasing the walk length for every customer.
(a) t = 1
(b) t = 2
(c) t = 3
(d) t = 4
Figure 32.6: A depiction of
Hotelling’s Law. Each customer
(circle) walks to the closest
ice-cream stand. As times goes
by, the stands get closer and
closer, to capture the people in
the middle.
Figure 32.6 captures the law in all of its enraging, negative-sum,
glory. The situation hardly changed for the businesses, while the
customers are served less efficiently.
This is observed in reality, at multiple levels. Consider a federal
government structure, where state governments coalesce into state
capitals that need to be visited by their peripheries. In turn, federal
capitals provide even higher level services and thus attract people
from each state.
This is related to ekistics, the science of human settlements17. In
ekistics, Doxiadis shows how improvements in human transporta-
tion have introduced a cumulative advantage for the best connected
city centers. These are swallowing up their surroundings, sparsify-

<!-- p.457 -->
core-periphery
457
18 Walter Christaller. Central places in
southern Germany. Prentice Hall, 1966
ing periphery-periphery connections and attracting all wealth and
connections for themselves, creating a centralized rich club.
(a)
(b)
Figure 32.7: A toy example of
a network built accordingly to
Doxiadis’ ekistics. (Left) Graph
view: the most central 5-clique
is the union of 5 settlements
that make arise the best con-
nected metropolis. The smaller
3-cliques represent other com-
peting cities connecting to their
peripheries, which are bound to
be eventually absorbed by the
core. (Right) Adjacency matrix
view.
If we look at the types of networks generated with such theory
in mind – for instance Figure 32.7 –, we realize they do not conform
very much to the strict core-periphery structure imposed by the
Discrete Model, and they are not quite the same as the Continuous
Model, due to their multi-core nature.
However, their schematic structure brings us some sort of closure
when it comes to the tension between core-periphery and commu-
nity discovery. The networks do have a core, and also some sort of
communities, coalescing around the secondary cores. Figure 32.8
shows a possible model representing a temporary core-periphery
organization – which ekistics predicts to eventually collapse into a
single core. These networks are very similar to the Kronecker graphs
we saw in Section 18.2, in all their fractal glory.
Discrete Model
Communities?
"Ekistics" Model
Figure 32.8: Two schematic
representations of ideal core-
periphery structures: the dis-
crete model on the left and the
ekistics model on the right. The
blue area represents a densely
connected set of nodes, while
the green area is a sparser
periphery.
The Central Place Theory in economic geography18 is an alterna-
tive and less pessimistic interpretation of geographical core-periphery
structures. It says that settlements function as “central places” pro-
viding services to surrounding areas. The more sophisticated the

<!-- p.458 -->
458
the atlas for the aspiring network scientist
19 Sang Hoon Lee et al. Network nest-
edness as generalized core-periphery
structures. Physical Review E, 93(2):
022306, 2016
20 Jordi Bascompte, Pedro Jordano,
Carlos J Melián, and Jens M Olesen.
The nested assembly of plant–animal
mutualistic networks. Proceedings of the
National Academy of Sciences, 100(16):
9383–9387, 2003
21 Robert H Mac Arthur and Edward Os-
bornecoaut Wilson. The theory of island
biogeography. Technical report, 1967
22 Bruce D Patterson. The principle of
nested subsets and its implications for
biological conservation. Conservation
Biology, 1(4):323–334, 1987
23 Ugo Bastolla, Miguel A Fortuna,
Alberto Pascual-García, Antonio Ferrera,
Bartolo Luque, and Jordi Bascompte.
The architecture of mutualistic net-
works minimizes competition and
increases biodiversity. Nature, 458(7241):
1018, 2009
24 Claudia Payrató-Borras, Laura
Hernández, and Yamir Moreno. Break-
ing the spell of nestedness: The entropic
origin of nestedness in mutualistic
systems. Physical Review X, 9(3):031024,
2019
service the harder it is to provide, and thus it requires more skill
integration and thus more centralization. If we keep centralizing
sophisticated services, we end up with a high-level central core, sev-
eral secondary lower level cores and various peripheries, in a fractal
way. However, the conceptual jump to core-periphery structures is
larger here, because to explain central place we need to introduce
this service-providing system – with sophistication and skills –, while
ekistics uses the simpler cumulative advantage mechanics that we
already know are a part of many networked systems.
32.4
Nestedness
Core-periphery structures are a generalization of a specific meso-
scale organization of complex systems that is relevant in multiple
fields: nestedness19. A nested system is one where the elements
containing few items only contain a subset of the items of elements
with more items.
In terms of networks, an ideal nested system has a hub which is
connected to all nodes in the network. The node with the second
largest degree is connected to a subset of the neighbors of a hub.
The third largest degree node is connected, in turn, to a subset of
the neighbors of the second node. It rarely connects to nodes not
connected to its antecedent in this hierarchy20.
Nestedness was originally developed in ecology studies21,22,23
– specifically biogeography. It originated from an observation of
related ecosystems. Suppose you have a mainland with a set of
species. Then you have an archipelago, with many islands at an
increasing distance from the coast. The closest island contains all
the species able to cross water. The second island contains species
that can cross water and have a slightly higher range. The third
island contains only species with a further increased range, and so on.
Clearly, the species which did not make it to the second island are
unable to get to the third. Thus the third island is a perfect subset of
the second.
I should point out that this explanation of nestedness is not the
only one in literature: other authors suggest that nestedness could
arise simply from the degree distribution24, and that there are fewer
nested system than we originally thought.
A typical nested network is bipartite. One node type, in our ecol-
ogy case, is the species, and the other is the ecosystem. If you were
to plot the adjacency matrix of such network, you’d end up with a
picture that looks like Figure 32.9. To highlight the nested pattern,
you want to plot the matrix sorting rows and columns by their sum
in descending order. If you do so, most of the connections end up in
