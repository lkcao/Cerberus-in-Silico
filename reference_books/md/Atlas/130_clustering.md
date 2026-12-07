# V Synthetic Graph Models > Random Graphs > Clustering

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 244-245. Cite as [Atlas/130_clustering.md p.N].

<!-- p.244 -->
244
the atlas for the aspiring network scientist
p is really low. Which is another thing that Gn,p graphs have in
common with real world networks. It seems that these random
graphs are not too shabby when it comes to reproducing real world
properties!
16.5
Clustering
What’s the clustering of a Gn,p network? Remember Section 12.2:
the local clustering CCv of a node v is number of triangles over the
number of triads centered in v. The number of triads, as we saw then,
is the number of possible edges among neighbors: ¯k(¯k −1)/2. We can
use ¯k instead of kv, because any v in a Gn,p graph is expected to have
an average degree. That’s the denominator of CCv.
The numerator of CCv is the number of triangles centered of
v. This is the probability an edge exists (p), times the number of
possible edges among neighbors. Again, on the basis of Section 12.2,
we know that the number of possible edges among neighbors is
¯k(¯k −1)/2.
CCv =
# Trianglesv
# of Tripletsv
# Triplets = n * (n - 1)
2
# neighbors = k
# edges among
neighbors
p * # possible
edges among
neighbors
p
k * (k - 1)
2
p *
k * (k - 1)
2
Every node has the same
(So it’s also the average cc)
Much lower than the
one of real world networks!
Figure 16.7: The derivation of
the clustering coefficient of a
random Gn,p network.
If we say, for simplicity, that ¯k(¯k −1)/2 = x, then our CCv formula
looks like: CCv = px/x = p. This means that the clustering coeffi-
cient doesn’t depend on any node characteristic, and it’s expected
to be the same – equal to p – for all nodes. Figure 16.7 provides a
graphical version of this derivation.
Compared to real world networks, p is usually a very low value
for the clustering coefficient. In real world networks, it’s more likely
to close a triangle than to establish a link with a node without com-
mon neighbors. Thus the clustering coefficient tends to be higher
than simply the probability of connection. This is a second pain point
of Erd˝os-Rényi graphs when it comes to explain real world prop-
erties, after the lack of a realistic degree distribution, as we saw in
Section 16.2. Such a low clustering usually implies also the absence of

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
