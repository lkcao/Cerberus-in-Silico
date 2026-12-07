# II Graph Representations > Extended Graphs > Multilayer Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 105-110. Cite as [Atlas/054_multilayer_graphs.md p.N].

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

<!-- p.106 -->
106
the atlas for the aspiring network scientist
(a)
(b)
(c)
Figure 7.3: (a) A simple graph.
(b) A multigraph, with multiple
edges between the same node
pairs. (c) A multilayer network,
where each edge has a type
(represented by its color).
19 Alessio Cardillo, Jesús Gómez-
Gardenes, Massimiliano Zanin, Miguel
Romance, David Papo, Francisco
Del Pozo, and Stefano Boccaletti.
Emergence of network features from
multiplexity. Scientific reports, 3:1344,
2013
of connections between the two nodes. However, in this case, we can
add a “type” to each connection, making them qualitatively different:
one edge type for Facebook, one for Twitter, one for Linkedin (Figure
7.3(c)), etc.
In practice, every edge type – or label – represents a different layer
of the network. A pair of nodes can establish a connection in any
layer, even at the same time. Each layer is a simple graph. In this
book – and generally in computer science – the most used notation
to indicate a multilayer network is G = (V, E, L). V and E are the
sets of nodes and edges, as usual. L is the set of layers – or labels.
An edge is now a triple (u, v, l) ∈E, with u, v ∈V as nodes, and
l ∈L as the layer. This might seem similar to the notation used for
weighted edges – which was (u, v, w). The key difference is that w is
a quantitative information, while l is a qualitative one: a class, a type.
We can make the two co-exist in weighted multigraphs, by specifying
an edge as (u, v, l, w).
The model that we introduce in Figure 7.3(c) is but the simplest
way to represent multilayer networks. This strategy rests on the
assumption that there is a one-to-one node mapping between the
layers of the network. In other words, the entities in each layer are
always the same: you are always you, whether you manage your
Facebook account or your Linkedin one. Such simplified multilayer
networks are sometimes called multiplex networks.
Studies have shown how layers in a multiplex network could be
complementary19. This means that a single layer in the network
might not show the typical statistical properties you would expect
from a real world network – the types of things we’ll see in this book.
However, once you stack enough layers one on top of the other, the
resulting network does indeed conform to our structural expectations.

<!-- p.107 -->
extended graphs
107
In other words, multilayer networks have emerging properties.
Multiplex networks, don’t necessarily cover all application scenar-
ios: sometimes a node in one layer can map to multiple nodes – or
none! – in another. This is what we turn our attention to next.
Many-to-Many
To fix the insufficient power of multiplex networks to represent true
multilayer systems we need to extend the model. We introduce the
concept of “interlayer coupling”. In this scenario, the node is split
into the different layers to which it belongs. In this case, your identity
includes multiple personas: you are the union of the “Facebook
you”, the “Linkedin you”, the “Twitter you”. Figure 7.4(a) shows
the visual representation of this model: each layer is a slice of the
network. There are two types of edges: the intra-layer connections –
the traditional type: we’re friends on Facebook, Linkedin, Twitter –,
and the inter-layer connections. The inter-layer edges run between
layers, and their function is to establish that the two nodes in the
different layers are really the same node: they are coupled to – or
dependent on – each other.
(a)
(b)
Figure 7.4: The extended mul-
tilayer model. Each slice rep-
resents a different layer of the
network. Dashed grey lines rep-
resent the inter-layer coupling
connections. (a) A multilayer
network with trivial one-to-one
coupling. (b) A multilayer net-
work with complex interlayer
coupling.
Formally, our network is G = (V, E, L, C). V is still the set of
nodes, but now we split the set of edges in two: E is the set of classi-
cal edges, the intra-layer one – connections between different people
on a platform –; and C is the set of coupling connections, the inter-
layer one, denoting dependencies between nodes in different layers.
Having a full set of coupling connections enables an additional
degree of freedom. We can now have nodes in one layer expressing
coupling with multiple nodes in other layers. In our social media
case, we are now allowing you to have multiple profiles in one plat-
form that still map on your single profile in another. For instance,
you can run as many different Twitter accounts as you want, and they
are still coupled with your Facebook account. To get a visual sense
on what this means, you can look at Figure 7.4(b).

<!-- p.108 -->
108
the atlas for the aspiring network scientist
Same Actor
Figure 7.5: An actor in a many-
to-many coupled multilayer
network. The orange outline
surrounds nodes with coupling
edges connecting them.
This new freedom comes to a cost. While in the one-to-one map-
ping it is easy to identify a node among layers, because all identities
of a node are concentrated in a single point in a layer, in the many-to-
many coupling that is not true any more. So we introduce the term
“actor”, which is the entity behind all the multiple identities across
layers and within a layer. In practice, the actor is a connected compo-
nent (see Section 10.4), when only considering inter-layer couplings
as the possible edges. If my three Twitter profiles all refer to the same
person, with maybe two Flickr accounts and one Facebook profile,
all these identities belong to the same actor: me. Figure 7.5 should
clarify this definition.
Note that there can be many ways to establish inter-layer cou-
plings between the different nodes belonging to the same actor.
As far as I know, when analyzing networks people usually use a
“cliquey” approach: every node belonging to the same actor is con-
nected to every other node as, for instance, in Figure 7.6(a). This
effectively creates a clique of inter-layer coupling connections – for
more information about what a clique is, see Section 12.3.
(a) Clique
(b) Chain
(c) Star
Figure 7.6: Different coupling
flavors for your multilayer net-
works. Showing a network with
a single actor and a single node
per actor per layer (represented
by the border-colored polygon).
I color the coupling edges in
purple.
However, this is usually too cumbersome to draw. So, for illustra-
tion purposes, the convention is to use a “chainy” approach (Figure
7.6(b)): you sort your layers somehow, and you simply place a line
representing your coupling connections piercing through the lay-
ers. We don’t really have to stop there. One could imagine using a
“starry” approach: defining one layer as the center of the system, and
connecting all nodes belonging to that actor to the node in the cen-

<!-- p.109 -->
extended graphs
109
20 Jacopo Iacovacci, Zhihao Wu, and
Ginestra Bianconi. Mesoscopic structures
reveal the network between the layers of
multiplex data sets. Physical Review E, 92
(4):042806, 2015
21 Gregorio D’Agostino and Antonio
Scala. Networks of networks: the last
frontier of complexity, volume 340.
Springer, 2014
22 Dror Y Kenett, Matjaž Perc, and
Stefano Boccaletti. Networks of
networks–an introduction. Chaos,
Solitons & Fractals, 80:1–6, 2015
23 Ginestra Bianconi. Multilayer Networks:
Structure and Function. Oxford University
Press, 2018
tral layer. To see what I mean, look at Figure 7.6(c). Using different
coupling flavors can be useful for computational efficiency: when you
start having dozens or even hundreds of layers, creating cliques of
layers can add a significant overhead.
Such many-to-many layer couplings are often referred to in the
literature as “networks of networks”, because each layer can be seen
as a distinct network, and the interlayer couplings are relationships
between different networks20,21,22.
Aspects
Do you think we can’t make this even more complicated? Think
again. These aren’t called “complex networks” by accident. To fully
generalize multilayer networks, adding the many-to-many interlayer
coupling edges is not enough. To see why that’s the case, consider
the fact that, up to this point, I considered the layers in a multilayer
network as interchangeable. Sure, they represent different relation-
ships – Facebook friendship rather than Twitter following – but they
are fundamentally of the same type. That’s not necessarily the case:
the network can have multiple aspects.
For instance, consider time. We might not be Facebook friends
now, but that might change in the future. So we can have our mul-
tilayer network at time t and at time t + 1. These are two aspects of
the same network. All the layers are present in both aspects and the
edges inside them change. Another classical example is a scientific
community. People at a conference interact in different ways – by
attending each other talks, by chatting, or exchanging business cards
– and can do all of those things at different conferences. The type of
interaction is one aspect of the network, the conference in which it
happens is another.
I can’t hope to give you here an overview of how many new things
this introduces to graph theory. So I’m referring you to a specialized
book on the subject23.
Signed Networks
Signed networks are a particular case of multilayer networks. Sup-
pose you want to buy a computer, and you go online to read some
reviews. Suppose that you do this often, so you can recognize the
reviewers from past reviews you read from them. This means that
you might realize you do not trust some of them and you trust others.
This information is embedded in the edges of a signed network: there
are positive and negative relationships.
Signed networks are not necessarily restricted to either a single
positive or a single negative relationship – e.g. “I trust this person”

<!-- p.110 -->
110
the atlas for the aspiring network scientist
24 Michael Szell, Renaud Lambiotte,
and Stefan Thurner. Multirelational
organization of large-scale social
networks in an online world. Proceedings
of the National Academy of Sciences, 107
(31):13636–13641, 2010
25 Vitaly Ivanovich Voloshin. Introduction
to graph and hypergraph theory. Nova
Science Publishers Hauppauge, 2009
26 Alain Bretto. Hypergraph theory: An
introduction. Mathematical Engineering.
Cham: Springer, 2013
or “I don’t trust this person”. For instance, in an online game, you
can have multiple positive relationships like being friend or trading
together; and multiple reasons to have a negative relationship, like
fighting each other, or putting a bounty on each other heads.
A key concept in signed networks is the one of structural balance.
Since this is mostly related to the link prediction problem, I expand
on this in Section 24.1.
Positive and negative relationships have different dynamics. For
instance, in a seminal study looking at interactions between players
in a massively multiplayer online game24, the authors studied the dif-
ferent degree distributions (Section 9.2) for each type of relationship.
They uncovered that positive relationships have a marked exponen-
tial cutoff, while negative relationships don’t. You’ll become more
accustomed to what a degree distribution is and all the lingo related
to it in Chapter 9. For now, the meaning of what I just said is: there is
a limit to the number of people you can be friends with, but there is
no limit to the number of people that can be mad at you.
7.3
Many-to-Many Relationships
Hypergraphs
In the classical definition, an edge connects two nodes – the gray
lines in Figure 7.7(a). Your friendship relation involves you and your
friend. If you have a second friend, that is a different relationship.
There are some cases in which connections bind together multiple
people at the same time. For instance, consider team building: when
you do your final project with some of your classmates, the same
relationship connects you with all of them. When we allow the
same edge to connect more than two nodes we call it a hyperedge –
the gray area in Figure 7.7(b). A collection of hyperedges makes a
hypergraph25,26.
(a)
 
 
(b)
Figure 7.7: (a) Classical Graph.
(b) Hypergraph.
To make them more manageable, we can put constraints to hy-
peredges. We could force them to always contain the same number
of nodes. In a soccer tournament, the hyperedge representing a
team can only have eleven members: not one more nor one less, be-
