# V Synthetic Graph Models > Random Graphs > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 245-245. Cite as [Atlas/131_summary.md p.N].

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
