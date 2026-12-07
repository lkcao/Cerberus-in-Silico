# V Synthetic Graph Models > Random Graphs > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 245-247. Cite as [Atlas/132_exercises.md p.N].

<!-- p.245 -->
random graphs
245
14 Béla Bollobás. Random graphs. In
Modern graph theory, pages 215–252.
Springer, 1998
a rockstar feature of many real world networks: communities.
To recap, Gn,m and Gn,p models correctly estimate the emergence
of giant components and the relatively small diameters of real world
systems. However they fail three of the most crucial tests: degree
distribution, clustering, and communities. This is cause enough for
researchers to push forward in the quest for better graph models.
You can find a deeper treatment of random graph models in
Bollobás’s seminal work14.
16.6
Summary
1. Random graph models are useful for testing your algorithms,
explain how specific properties might arise in real world networks,
and test whether an observed network is really as special as you
think it could be, or if its properties are due to random chance.
2. The oldest and most venerable random graph model is the Gn,p
(or Gn,m) model, where we fix the number of nodes n and the
probability p of connecting a random node pair, and we extract
edges uniformly at random.
3. These random graphs have a binomial degree distribution, which
is very different from the broad degree distributions of real world
networks.
4. There is a phase transition when it comes to the largest connected
component: if your random graph has an average degree higher
than one, you’ll have a connected component including most of
the nodes; if the average degree is lower, you won’t have such
component.
5. Random graphs have a short average path length just like real
world networks typically have. However, they have a much lower
clustering coefficient than what you find in the wild.
16.7
Exercises
1. Consider the network in http://www.networkatlas.eu/exercises/
16/1/data.txt. Generate an Erd˝os-Rényi graph with the same
number of nodes and edges. Plot both networks’ degree CCDFs,
in log-log scale. Discuss the salient differences between these
distributions.
2. Generate a series of Erd˝os-Rényi graphs with 1, 000 nodes and
an increasing p value, from .00025 to .0025, with increments of
.000025. Make a plot with the p value on the x axis and the size of

<!-- p.246 -->
246
the atlas for the aspiring network scientist
the largest connected component on the y axis. Can you find the
phase transition?
3. Generate a series of Erd˝os-Rényi graphs with p = .02 and increas-
ing number of nodes, from 200 to 1, 400 with increments of 200.
Make a plot with the |V| value on the x axis and the average path
length on the y axis. Since the graph might not be connected, only
consider the largest connected component. How does the APL
scale with the number of nodes?
4. Generate an Erd˝os-Rényi graph with the same number of nodes
and edges as the network used for question 1. Calculate and
compare the networks’ clustering coefficients. Compare this with
the connection probability p of the random graph (which you
should derive from the number of edges and number of nodes
using the formula I show in this chapter).

<!-- p.247 -->
1 Duncan J Watts. Networks, dynamics,
and the small-world phenomenon.
American Journal of sociology, 105(2):
493–527, 1999
17
Understanding Network Properties
We now move on to the class of network models developed primarily
to explain network properties. The two most famous examples in this
class are the small world model proposed by Watts and Strogatz and
the preferential attachment model, independently discovered in many
variants multiple times across many decades but usually attributed
to Albert and Barabási. The first aims at explaining the high level of
clustering and small diameter of real world networks. The second
focuses on power law degree distributions.
The interest in these models is twofold. First, it is a historic in-
terest: these models were the first developed in the new wave of
network science in the late 90s. Their impact in the development
of the field was huge – the original papers both accumulated more
than 46 thousand citations. Second, they give an idea of what are
some of the original guiding principles of a certain flavor of network
science: the hunt for universal patterns that apply to any network
representation of a complex system. In practice, nowadays you’d
seldom use these vanilla models, as they have been superseded by
more sophisticated – albeit often less mathematically tractable – ones.
17.1
Clustering
Before the Stone Age, a caveman society was very simple. You had
tribes living in their own caves. The tribes were very small, they were
families. Everybody knew everyone else in their cave, but between
caves there was almost no communication. Maybe there could have
been one weak link if the two caves were close enough.
This metaphor was the starting point for Watts in developing
his “cavemen” model1. The cavemen model is part of the family of
simple networks (see Section 6.4). It takes two parameters: the cave
size (Figure 17.1(a)) and the number of caves (Figure 17.1(b)). The
cave size is the number of people living in each cave. A cave is a
clique: as said, everyone in the cave knows every cavemate (Figure
