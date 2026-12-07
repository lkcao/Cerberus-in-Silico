# V Synthetic Graph Models

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 236-237. Cite as [Atlas/124_v_synthetic_graph_models.md p.N].

<!-- p.236 -->
Part V
Synthetic Graph Models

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
