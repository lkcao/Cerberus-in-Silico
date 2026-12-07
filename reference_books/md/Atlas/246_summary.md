# IX Mesoscale > Core-Periphery > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 460-461. Cite as [Atlas/246_summary.md p.N].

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

<!-- p.461 -->
core-periphery
461
ery).
2. The discrete model allows to detect such structures by penalizing
periphery-periphery connections. Other approaches, such as the
continuous model, are more flexible and allow for varying degrees
of “coreness”.
3. Core-periphery structures are ubiquitous just as community
structures are, yet a pure core-periphery structure is incompatible
with the general notion of community. In reality, these two meso-
scale organizations of complex networks co-exist on a spectrum.
4. Many real world dynamics may be at the basis of a core-periphery
structure. For instance, geographical agglomeration – i.e. the
creation of a localized core – makes sense when combining skills
to provide complex services in an economy.
5. Nestedness in ecology and economics is another classical core-
periphery structure for bipartite networks. In an archipelago,
islands with the most species have all species, while islands with
few species only have the species that are present in all islands.
32.6
Exercises
1. Install the cpalgorithm library (sudo pip install cpalgorithm)
and use it to find the core of the network using the discrete model
(cpa.BE) and Rombach’s model (cpa.Rombach) on the network
at http://www.networkatlas.eu/exercises/32/1/data.txt. Use
the default parameter values. (Warning, Rombach’s method will
take a while) Assume that Rombach’s method puts in the core all
nodes with a score higher than 0.75. What is the Jaccard coefficient
between the cores extracted with the two methods?
2. The network at http://www.networkatlas.eu/exercises/32/
2/data.txt has multiple cores/communities. Use the Divisive
algorithm from cpalgorithm to find the multiple cores in the
network.
3. http://www.networkatlas.eu/exercises/32/3/data.txt contains
a nested bipartite network. Draw its adjacency matrix, sorting
rows and columns by their degree.
