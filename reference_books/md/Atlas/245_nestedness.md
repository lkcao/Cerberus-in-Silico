# IX Mesoscale > Core-Periphery > Nestedness

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 458-460. Cite as [Atlas/245_nestedness.md p.N].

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

<!-- p.459 -->
core-periphery
459
Figure 32.9: A matrix view of
a nested network. The matrix
has species on the columns and
ecosystems on the rows.
25 Wirt Atmar and Bruce D Patterson.
The measure of order and disorder
in the distribution of species in frag-
mented habitat. Oecologia, 96(3):373–382,
1993
26 Paulo R Guimaraes Jr and Paulo
Guimaraes. Improving the analyses of
nestedness for large sets of matrices.
Environmental Modelling & Software, 21
(10):1512–1513, 2006
27 Samuel Jonhson, Virginia Domínguez-
García, and Miguel A Muñoz. Factors
determining nestedness in complex
networks. PloS one, 8(9):e74025, 2013
the top-left of the matrix. That is why we often call nested matrices
“upper-triangular”.
Just like in the discrete model, it’s also rare for a real world net-
work to be perfectly nested. Thus, researchers developed methods
to calculate the degree of nestedness of a matrix25,26,27. I’m going to
give you a highly simplified view of the field.
These measures are usually based on the concept of temperature,
using an analogy from physics. A perfectly nested matrix has a
temperature of zero, because all the “particles” (the ones in the
matrix) are frozen where they should be: in the upper-triangular
portion. Every particle shooting outside its designated spot increases
the temperature of the matrix, until you reach a fully random matrix
which has a temperature of 100 degrees.
A key concept you need to calculate a matrix’s temperature is the
isocline. The isocline is the ideal line separating the ones from the
zeroes in the matrix. You should try to draw a line such that most
of the ones are on one side and most of the zeros are on the other.
Usually, there are two ways to go about it.
The parametric way is to figure out which function best describes
the curve in your upper triangular matrix: a straight line, a parabolic,
a hyperbolic curve, the ubiquitous and mighty power-law. Then you
fit the parameters so that the isocline snugs as close as possible to
said border.
The non-parametric way is to simply create a jagged line following
the row sum or the column sum. If your row (or column) sums to 50,
then you expect a perfectly nested matrix to have 50 ones followed
only by zeros. So your isocline should pass through that point.
Once you have your isocline, you can simply calculate how many
mistakes you made: how many ones are on the side of the zeroes,
and vice versa? Figure 32.10 shows an example of the different levels

<!-- p.460 -->
460
the atlas for the aspiring network scientist
(a)
(b)
Figure 32.10: Two matrices at a
different level of nestedness: (a)
high nestedness (low tempera-
ture), (b) low nestedness (high
temperature). The line in blue is
the best isocline.
28 Sebastián Bustos, Charles Gomez,
Ricardo Hausmann, and César A
Hidalgo. The dynamics of nestedness
predicts the evolution of industrial
ecosystems. PloS one, 7(11):e49393, 2012
29 Matthieu Cristelli, Andrea Tacchella,
and Luciano Pietronero. The het-
erogeneous dynamics of economic
complexity. PloS one, 10(2):e0117174,
2015
30 Diego Pennacchioli, Michele Coscia,
Salvatore Rinzivillo, Fosca Giannotti,
and Dino Pedreschi. The retail market as
a complex system. EPJ Data Science, 3(1):
33, 2014
of nestedness two toy matrices can have.
I’m mentioning nestedness in this book because I have encoun-
tered it a suprisingly high amount of times in my research, in com-
plex systems that have nothing to do with ecology – economics for
instance.
Some colleagues built a bipartite network connecting countries to
the products they can export successfully in the global market28,29.
The most competitive export-oriented economies (Japan, Germany,
...) are able to have an export edge in almost any product, no matter
how complex. As you go down the ladder of competitiveness, the
countries are able to export a subset of what their immediate higher
ranked country can. When you get to the least diversified economies
in the world, you end up with countries that are able to export only
the products that every country in the world can make.
I personally found nested patterns in a supermarket matrix, with
customers and products as the two node types30. A connection goes
from a customer to the product they bought in significant quantities.
Nestedness emerges as there are different customer types, organized
in a continuum: from those who buy everything they need in the
shop we studied, to those who only buy immediate necessities.
Note that I constantly used adjacency matrix pictures to convey
the ideas behind core-peripehry and communities – from Figure
32.1 to Figure 32.10. This is because one could unify core-peripehry
and communities in a single model using a mixing matrix, which
is at the basis of using stochastic blockmodels (Section 18.2) to find
communities (Section 35.1) and/or cores in networks.
32.5
Summary
1. A core-periphery structure is a meso-level organization of a com-
plex network in two parts: one set of nodes densely interconnected
with each other (the core) and a sparsely connected set of nodes
with just one or few connections per node to the core (the periph-
