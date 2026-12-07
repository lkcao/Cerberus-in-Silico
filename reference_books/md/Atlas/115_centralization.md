# IV Centrality > Node Ranking > Centralization

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 221-223. Cite as [Atlas/115_centralization.md p.N].

<!-- p.221 -->
node ranking
221
34 Christos Giatsidis, Dimitrios M
Thilikos, and Michalis Vazirgiannis.
D-cores: Measuring collaboration of
directed graphs based on degeneracy.
In Data Mining (ICDM), 2011 IEEE
11th International Conference on, pages
201–210. IEEE, 2011
35 Shai Carmi, Shlomo Havlin, Scott
Kirkpatrick, Yuval Shavitt, and Eran
Shir. A model of internet topology using
k-shell decomposition. Proceedings of
the National Academy of Sciences, 104(27):
11150–11154, 2007
36 Alexander V Goltsev, Sergey N Doro-
govtsev, and Jose Ferreira F Mendes.
k-core (bootstrap) percolation on com-
plex networks: Critical phenomena and
nonlocal effects. Physical Review E, 73(5):
056101, 2006
37 Linton C Freeman. Centrality in social
networks conceptual clarification. Social
networks, 1(3):215–239, 1978
38 Matthias Dehmer and Abbe Mow-
showitz. A history of graph entropy
measures. Information Sciences, 181(1):
57–78, 2011
use it to define a centrality measure. Among popular examples we
find D-cores34 (for directed networks), k-shells35, k-coronas36, and
more.
14.8
Centralization
This chapter is all about knowing which nodes are central in a net-
work. So it is a node-centric chapter. To wrap it up, let’s change the
perspective a little. Let’s see how node centrality can say something
about your network as a whole. This would be the centralization
of the network. A network is centralized when there is one node
in it that is so much more central than everything else. Consider a
star, where one node is in the middle, it is connected to every other
node in the network and there are no other connections between its
neighbors. A network cannot get more centralized that that37.
There are two main ways to detect centralization. The first ap-
proach is information-theoretic. You can look at the degree distribu-
tion and transform it into a probability distribution. This distribution
answers the question “What is the probability that an edge will be
attached to this node?”. For instance, if you have the degree sequence
[4, 2, 2, 1, 1], you divide every entry by the sum: [0.4, 0.2, 0.2, 0.1, 0.1].
Now you can calculate Shannon’s information entropy. As Figure
14.13 shows, a more centralized network will generate lower en-
tropies38 given that there are few nodes connected to everything.
(a) 2.98
(b) 3.30
Figure 14.13: Two networks
with different levels of cen-
tralization. The node size is
proportional to its degree.
Entropy values in the captions.
One issue with this approach is that it’s not immediately obvious
how centralized a network is by simply looking at the entropy value.
Larger networks will generate higher entropies without necessarily
being more centralized, because you need more bits to encode more
entries – check Section 3.5 for a refresher. You could normalize the
entropy with the maximum entropy you’d get with |V| entries –
the number of nodes in your network – which is log |V|. However,
it’s not that simple. The maximum entropy for a graph of 30 nodes
like the ones in Figure 14.13 is 3.40. This means that the apparently

<!-- p.222 -->
222
the atlas for the aspiring network scientist
39 Stijn Cambie and Matteo Mazza-
murro. Resolution of yan’s conjecture
on entropy of graphs. arXiv preprint
arXiv:2205.03357, 2022
40 Stijn Cambie, Yanni Dong, and Matteo
Mazzamurro. Extremal values of degree-
based entropies of bipartite graphs.
Information Sciences, 676:120737, 2024
41 Filippo Passerini and Simone Severini.
The von neumann entropy of networks.
arXiv preprint arXiv:0812.2597, 2008
42 David Simmons, Justin Coon, and
Animesh Datta. The quantum theil
index: characterizing graph centraliza-
tion using von neumann entropy. arXiv
preprint arXiv:1707.07906, 2017
43 Lin Han, Francisco Escolano, Edwin R
Hancock, and Richard C Wilson. Graph
characterizations from von neumann
entropy. Pattern Recognition Letters, 33
(15):1958–1967, 2012
44 Giorgia Minello, Luca Rossi, and
Andrea Torsello. On the von neumann
entropy of graphs. Journal of Complex
Networks, 7(4):491–514, 2019
45 Ginestra Bianconi. Statistical mechan-
ics of multiplex networks: Entropy and
overlap. Physical Review E, 87(6):062806,
2013
46 Kartik Anand and Ginestra Bianconi.
Entropy measures for networks: Toward
an information theory of complex
topologies. Physical Review E, 80(4):
045102, 2009
centralized graph in Figure 14.13(a) still has 87% of the maximum
entropy, which would lead you to conclude that it’s decentralized.
So you also need to figure out what is the minimum possible entropy
given a graph, which can be tricky39,40.
Note that Shannon’s entropy is not the only option if you want to
go this way: there’s also Von Neumann’s entropy41,42. However, it’s
not the easiest thing in the world to calculate or interpret43,44. And
it tends to return similar values to Shannon’s entropy anyway, so I
personally stick with the version of entropy I explained.
One can also characterize the entropy of network ensembles45,46 –
i.e. what is the general entropy of all graphs generated with a given
set of rules (which we’ll see in Part V). This leads to interesting
discoveries, such as that most naturally occurring graphs are part of
families with lower entropy, which is not what you’d expect given the
first expectation about entropy in the physical world – entropy tends
to be maximized.
If you don’t want to go the information-theory route, you can
calculate any centrality measure and see how skewed the maximum
is with everything else. The procedure follows two steps. First, you
sum the centrality differences between the most central node in the
network and all other nodes. Then you calculate what would be the
largest theoretical sum of differences in networks of comparable size.
Usually the maximum is obtained by a star graph with the same
number of nodes of your original network. The ratio between the two
is the degree of centralization.
Note that, depending on the centrality measure you picked, you’re
going to obtain different results. Figure 14.14 shows a case using
degree, betweenness, and closeness centrality.
While the centralization measures agree that the network on the
left is more centralized than the network on the right, the levels of
Centralization
Centralization
Figure 14.14: The bar chart
below the network indicates
its three centralization values
according to degree (red), be-
twenness (blue) and closeness
(green) centrality.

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
