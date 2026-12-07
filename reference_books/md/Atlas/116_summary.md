# IV Centrality > Node Ranking > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 223-224. Cite as [Atlas/116_summary.md p.N].

<!-- p.223 -->
node ranking
223
centralization differ. For the network on the left, degree centrality
overestimates centralization when compared to betweenness central-
ity. For the network on the right, the opposite happens.
There are variants of centralization measures. For instance, you
can allow the graph to have multiple central points, not just the one
with the maximum centrality. Once you add this degree of freedom,
you can also ask yourself: given that the graph has multiple centers,
are these centers close together, or are they scattered far apart? In the
former case the graph is more centralized than in the latter.
14.9
Summary
1. We’ve seen many alternatives to the degree to estimate a node’s
importance. Many are based on shortest paths. The first measure
is closeness centrality, answering the questions: how far is on av-
erage a node from every other node in the network? Betweenness
centrality, instead, asks: how many shortest paths would become
longer if this node were to disappear?
2. Alternatively, you can look at random walks, since they’re less
computationally expensive to calculate. You can calculate a family
of eigenvector centralities, of which PageRank is one of the most
famous examples.
3. HITS is another famous eigenvector centrality measure for di-
rected networks, which divides nodes in two classes: hubs, who
dominate out-degree centrality; and authorities, who dominate
in-degree centrality.
4. Harmonic centrality is a version of closeness centrality which
solves the issue of networks with multiple connected components.
In such networks, there are pairs of nodes that cannot reach each
other, thus other approaches based on shortest paths and random
walks wouldn’t work.
5. k-Core decomposition also works with networks with multiple
components. It recursively removes nodes from the network with
increasing degree thresholds. At iteration k, we say that surviving
nodes are part of the kth core.
6. Regardless of your centrality measure, you can estimate how
centralized your network is by comparing the highest observed
centrality with the theoretical maximum centrality of a network
with the same number of nodes: a star graph.

<!-- p.224 -->
224
the atlas for the aspiring network scientist
14.10
Exercises
1. Based on the paths you calculated for your answer in the previous
chapter, calculate the closeness centrality of the nodes in Figure
13.12(a).
2. Calculate the betweenness centrality of the nodes in Figure
13.12(a). Use to your advantage the fact that there is a bottle-
neck node which makes the calculation of the shortest paths easier.
Don’t forget to discount paths with alternative routes.
3. Calculate the reach centrality for the network in http://www.
networkatlas.eu/exercises/14/3/data.txt. Keep in mind that
the network is directed and should be loaded as such. What’s the
most central node? How does its reach centrality compare with the
average reach centrality of all nodes in the network?
4. What’s the most central node in the network used for the previous
exercise according to PageRank? How does PageRank compares
with the in-degree? (for instance, you could calculate the Spear-
man and/or Pearson correlation between the two)
5. Which is the most authoritative node in the network used for
the previous question? Which one is the best hub? Use the HITS
algorithm to motivate your answer (if using networkx, use the
scipy version of the algorithm).
6. Based on the paths you calculated for your answer in the previous
chapter, calculate the harmonic centrality of the nodes in Figure
13.12(a).
7. Calculate the k-core decomposition of the network in http://www.
networkatlas.eu/exercises/14/7/data.txt. What’s the highest
core number in the network? How many nodes are part of the
maximum core?
8. What’s the degree of centralization of the network used in the
previous question? Compare the answer you’d get by using, as
your centrality measure, the degree, closeness, and betweenness
centrality.
