# II Graph Representations > Extended Graphs > Bipartite Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 103-105. Cite as [Atlas/053_bipartite_graphs.md p.N].

<!-- p.103 -->
7
Extended Graphs
The world of simple graphs is... well... simple. The only thing com-
plicating it a bit so far was adding some information on the edges:
whether they are asymmetric – meaning (u, v)̸ = (v, u) – and whether
they are strong or weak. Unfortunately, that’s not enough to deal
with everything reality can throw your way. In this chapter, I present
even more graph models, which go beyond the simple addition of
edge information.
7.1
Bipartite Graphs
So far we have talked about networks in which relations run between
peers: nodes are all the same to us. But nodes might belong to two
distinct classes. And connections can only be established between
members of different classes. Figure 7.1 provides an example. In
a social network without node attributes nor types, anybody can
be friend with anybody else and there isn’t much to distinguish
two nodes. But if we want to connect cops with the thieves they
catch, then we are establishing additional connecting rules. Thieves
don’t catch each other. And, hopefully, cops aren’t thieves. Another
example could be connecting workers to the buildings hosting their
offices.
Stripping down the model to a minimum, bipartite networks are
(a)
(b)
Figure 7.1: (a) A simple graph
representing a social network
with no additional constraints.
(b) A cop-thief bipartite net-
work: nodes can be either a cop
or a thief, and cops can only
catch (connect to) thieves.

<!-- p.104 -->
104
the atlas for the aspiring network scientist
(a)
(b)
Figure 7.2: (a) An example of
a bipartite network. (b) An
example of a tripartite network.
1 Armen S Asratian, Tristan MJ Denley,
and Roland Häggkvist. Bipartite
graphs and their applications, volume 131.
Cambridge University Press, 1998
2 Jean-Loup Guillaume and Matthieu
Latapy. Bipartite structure of all complex
networks. Information processing letters,
90:Issue–5, 2004
3 César A Hidalgo and Ricardo Haus-
mann. The building blocks of economic
complexity. Proceedings of the national
academy of sciences, 106(26):10570–10575,
2009
4 Brian D Muegge, Justin Kuczynski,
Dan Knights, Jose C Clemente, Antonio
González, Luigi Fontana, Bernard
Henrissat, Rob Knight, and Jeffrey I
Gordon. Diet drives convergence
in gut microbiome functions across
mammalian phylogeny and within
humans. Science, 332(6032):970–974, 2011
5 Renaud Lambiotte and Marcel Aus-
loos. Collaborative tagging as a tripartite
network. In International Conference on
Computational Science, pages 1114–1117.
Springer, 2006
6 Luca Marotta, Salvatore Micciche,
Yoshi Fujiwara, Hiroshi Iyetomi,
Hideaki Aoyama, Mauro Gallegati,
and Rosario N Mantegna. Bank-firm
credit network in japan: an analysis
of a bipartite network. PloS one, 10(5):
e0123079, 2015
7 Pablo M Gleiser and Leon Danon.
Community structure in jazz. Advances
in complex systems, 6(04):565–573, 2003
8 Renaud Lambiotte and Marcel Aus-
loos. Uncovering collective listening
habits and music genres in bipartite
networks. Physical Review E, 72(6):066107,
2005
networks in which nodes must be part of either of two classes (V1
and V2) and edges can only be established between nodes of unlike
type1,2. Formally, we would say that G = (V1, V2, E), and that E can
only contain edges like (v1, v2), with v1 ∈V1 and v2 ∈V2. Figure
7.2(a) depicts an example.
Bipartite networks are used for countless things, connecting:
countries to the products they export3, hosts to guest in symbiotic
relationships4, users to the social media items they tag5, bank-firm
relationships in financial networks6, players-bands in jazz7, listener-
band in music consumption8, plant-pollinators in ecosystems9, and
more. You get the idea. Bipartite networks pop up everywhere.
However, by a curious twist of fate, the algorithms able to work di-
rectly on bipartite structures are less studied than their non-bipartite
counterparts. For instance, for every community discovery algorithm
that works on bipartite networks you have a hundred working on
non-bipartite ones. The distinction is important, because the standard
assumptions of non-bipartite community discovery do not hold in
bipartite networks, as we will see in Part X.
Why would that be the case? Because practically everyone who
works on bipartite networks projects them. Most of the times, you
are interested only in one of the two node types. So you create a
unipartite version of the network connecting all nodes in V1 to each
other, using some criteria to make the V2 count. The trivial way is
to connect all V1 nodes with at least a common V2 neighbor. This
is so widely done and so wrong that I like to call it the Mercator
bipartite projection, in honor of the most used and misunderstood
map projection of all times. We’ll see in Chapter 26 why that’s not
very smart, and the different ways to do a better job.
Why stopping at bipartite? Why not go full n-partite? For instance,
a paper I cited before actually builds a tri-partite network (Figure

<!-- p.105 -->
extended graphs
105
9 Colin Campbell, Suann Yang, Réka
Albert, and Katriona Shea. A network
model for plant–pollinator community
assembly. Proceedings of the National
Academy of Sciences, 108(1):197–202, 2011
10 Yong-Yeol Ahn, Sebastian E Ahnert,
James P Bagrow, and Albert-László
Barabási. Flavor network and the
principles of food pairing. Scientific
reports, 1:196, 2011
11 Michele Coscia, Ricardo Hausmann,
and César A Hidalgo. The structure and
dynamics of international development
assistance. Journal of Globalization and
Development, 3(2):1–42, 2013a
12 Emmanuel Lazega and Tom AB
Snijders. Multilevel network analysis for
the social sciences: Theory, methods and
applications, volume 12. Springer, 2015
13 Mikko Kivelä, Alex Arenas, Marc
Barthelemy, James P Gleeson, Yamir
Moreno, and Mason A Porter. Multilayer
networks. Journal of complex networks, 2
(3):203–271, 2014
14 Manlio De Domenico, Albert Solé-
Ribalta, Emanuele Cozzo, Mikko Kivelä,
Yamir Moreno, Mason A Porter, Sergio
Gómez, and Alex Arenas. Mathematical
formulation of multilayer networks.
Physical Review X, 3(4):041022, 2013
15 Stefano Boccaletti, Ginestra Bianconi,
Regino Criado, Charo I Del Genio, Jesús
Gómez-Gardenes, Miguel Romance,
Irene Sendina-Nadal, Zhen Wang, and
Massimiliano Zanin. The structure
and dynamics of multilayer networks.
Physics Reports, 544(1):1–122, 2014
16 Michele Berlingerio, Michele Coscia,
Fosca Giannotti, Anna Monreale, and
Dino Pedreschi. Multidimensional
networks: foundations of structural
analysis. WWW, 16(5-6):567–593, 2013a
17 Mark E Dickison, Matteo Magnani,
and Luca Rossi. Multilayer social networks.
Cambridge University Press, 2016
18 Matteo Magnani and Luca Rossi.
The ml-model for multi-layer social
networks. In ASONAM, pages 5–12.
IEEE, 2011
7.2(b) depicts an example): users connect to the social media they
tag and with the tags they use. However, the gains you get from
a more precise data structure quickly become much lower than
the added complexity of the model. Even tripartite networks are
a rarity in network science. A couple of examples are the recipe-
ingredient-compound structure of the flavor network10, or the aid
organization-country-issue structure11.
7.2
Multilayer Graphs
In this section I describe models you can use to analyze multilayer
networks. This should not be confused with the similarly-sounding,
but actually completely different, multilevel network analysis12.
This is a whole different way to analyze social network data using
multilevel analysis, of which I know little and I will attempt to cover
in future versions of this book.
One-to-One
Traditionally, network scientists try to focus on one thing at a time. If
they are interested in analyzing your friendship patterns, they will
choose one network that closely approximates your actual social
relations and they will study that. For instance, they will download
a sample of the Facebook graph. Or they will analyze tweets and
retweets.
However, in some cases, that is not enough to really grasp the
phenomenon one wants to study. If you want to predict a new con-
nection on Facebook, something happening in another social media
might have influenced it. Two people might have started working in
the same company and thus first connected on Linkedin, and then
became friends and connected on Facebook. Such scenario could not
be captured by simply looking at one of the two networks. Network
scientists invented multilayer networks13,14,15,16,17,18 to answer this
kind of questions.
There are two ways to represent multilayer networks. The simpler
is to use a multigraph. Remember Euler’s parallel edges in the
Königsberg graph from Figure 6.2? That’s what makes a multigraph.
Differently from a simple graph (Figure 7.3(a)), in which every pair
of nodes is forced to have at most one edge connecting them, in a
multigraph (Figure 7.3(b)) we allow an arbitrary number of possible
connections.
If that is all, there wouldn’t be much difference between multi-
graphs and weighted networks. If all parallel edges are the same, we
could have a single edge with a weight proportional to the number
