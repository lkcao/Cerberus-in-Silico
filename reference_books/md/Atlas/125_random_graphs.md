# V Synthetic Graph Models > Random Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 237-238. Cite as [Atlas/125_random_graphs.md p.N].

<!-- p.237 -->
1 Just like searching in a dark room
for a black cat that isn’t there (https:
//en.wikipedia.org/wiki/Black_cat_
analogy).
16
Random Graphs
To explore the properties of a network – the degree distribution, the
clustering, the centrality of its nodes – there is one fundamental re-
quirement. You have to have a network. If you don’t have a network,
you’re going to look pretty silly when you try to analyze it1. At the
very beginning of network analysis, there was a widespread lack of
data. Thus, some of the most brilliant mathematical minds in the
field determined different ways to create synthetic network data by
defining network models. These models are the subject of this part of
the book.
There are fundamentally three reasons to generate synthetic data
today. The first is explanatory in nature. After you analyze a bunch
of real world networks, you may realize they all seem to have a com-
mon property. Maybe they have a broad degree distribution (Section
9.3), incredibly high clustering (Section 12.2), or they contain commu-
nities (Part X). And you ask yourself: how did these properties arise?
You might want to apply very simple rules, to see if they can repro-
duce the property of interest. If you succeed, you might be closer to
explain their origins. This is what I explore in Chapter 17.
The second reason is to have a way to test your algorithms and
analyses. If that’s your aim, you want to generate fake networks that
are as similar as possible to real world networks. They must have the
same properties, especially the ones that are important for testing
your method. This is what I explore in Chapter 18.
The third and final class focuses on description. As I just said,
you might find a network with a peculiar property. You might ask
yourself not how this property arose, but if it is something you’d ex-
pect any network to have, given other characteristics on its topology.
In other words, you want to estimate the statistical significance of
that observation. It’s pretty hard to talk about statistical significance
when you have a single observation – a single network. So you might
want to generate random networks with the same properties of your
observed one and see if they all have that characteristic of interest.

<!-- p.238 -->
238
the atlas for the aspiring network scientist
2 P Erd˝os and A Rényi. On random
graphs. Publicationes Mathematicae
Debrecen, 6:290–297, 1959
3 Paul Erdos and Alfréd Rényi. On the
evolution of random graphs. Publ. Math.
Inst. Hung. Acad. Sci, 5(1):17–60, 1960
4 Paul Erdos and Alfred Renyi. On
random matrices. Magyar Tud. Akad. Mat.
Kutató Int. Közl, 8(455-461):1964, 1964
5 Edgar N Gilbert. Random graphs. The
Annals of Mathematical Statistics, 30(4):
1141–1144, 1959
Chapter 19 is all about this task.
16.1
Building Random Graphs
Before diving deep into these more complex models, I need to spend
some time with the grandfather of all graph models. It is the family
of network generating processes created by Paul Erd˝os and Alfréd
Rényi in their seminal set of papers2,3,4 (some credit goes also to
Gilbert5 for a few variants of the model).
These are simply known colloquially as “Random graphs”. I
can divide them fundamentally in two categories: Gn,p and Gn,m
models. The way they work is slightly different, but their results
are mathematically equivalent. The difference is there simply for
convenience in what you want to fix: Gn,p allows you to define the
probability p that two random nodes will connect, while Gn,m allows
to fix the number of edges in your final network, m.
Ok, but... what is a random graph? We’re all familiar to the con-
cept of random number. You toss a die, the result is random. But
what does “random” mean in the context of a graph? What’s ran-
domized here? For this chapter, I will answer these questions assum-
ing uncorrelated random graphs – meaning that you can mentally
replace “random” with “statistical independence”. This is not strictly
speaking necessary: in the same way that you can study the statistics
of correlated coins, you can study correlated random graphs. How-
ever, that would make for a nasty math, and it isn’t super useful for
the aim of this book.
Let me
introduce you
to my friend!
Figure 16.1: In a social setting,
friends introduce each other,
thus edges are correlated: hav-
ing a common friend increases
the chance of being connected
(see example on the left). In
random graphs, edges are in-
dependent: blindfolded people
establish the connections, as in
the example on the right.
For network scientists, “random” applies to the edges. In a social
setting, connections are not independent: it is more likely for you to
know people your friends know, because they can introduce you. In
random graphs, this is strictly forbidden, as I show in the vignette
in Figure 16.1. If you are getting into a random graph and deciding
where to put your new connection, you’re going in completely blind.
