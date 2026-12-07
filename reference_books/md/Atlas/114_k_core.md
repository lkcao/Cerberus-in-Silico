# IV Centrality > Node Ranking > k-Core

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 220-221. Cite as [Atlas/114_k_core.md p.N].

<!-- p.220 -->
220
the atlas for the aspiring network scientist
32 Stephen B Seidman. Network structure
and minimum degree. Social networks, 5
(3):269–287, 1983
33 Vladimir Batagelj and Matjaz Zaver-
snik. An o (m) algorithm for cores
decomposition of networks. arXiv
preprint cs/0310049, 2003
14.7
k-Core
When it comes to node centrality, one common term you’ll hear
thrown around is one of “core” node. This is usually a qualitative
distinction – see Chapter 32, but sometimes we need a quantitative
one. With k-core centrality we look for a way to say that a node
is “more core” than another. A k-core in a network is a subset of
its nodes in which all nodes have at least k connections to each
other32. A connected component of a network is always a 1-core:
each node in the component has at least one connection to the rest
of the component. In a 2-core, each node must have at least two
connections to the other nodes in the 2-core.
One can easily identify the k-core of a network via the k-core
decomposition algorithm33. In Figure 14.12 we represent a stylized
version of it. Figure 14.12(a) shows the original network.
(a)
1
(b)
1
1
(c)
2
2
1
1
2
(d)
3
2
3
1
2
2
3
1
3
3
3
(e)
Figure 14.12: The steps to de-
termine the k-core value for
each node in the network. (a)
The starting network. (b-e) The
steps of the algorithm.
The first step is identifying the nodes with degree one. They
are labeled as part of the 1-core of the network, and removed from
the structure. – Figure 14.12(b). We need to apply this step recur-
sively: there could be nodes that originally had degree two, but now
have lower degree because we removed one of their neighbors (or
both!). Also these nodes are part of the 1-core of the network – Figure
14.12(c).
Once the minimum degree in the network is higher than one we
can proceed to the next phase. In this phase we identify the nodes
that are part of the 2-core of the network. These are, unsurprisingly,
the nodes with degree two – and all nodes whose degree lowers to
two or less once we remove their neighbors during this step (Figure
14.12(d)). We continue the procedure to detect 3-, 4-, ..., k-cores until
there are no remaining nodes in the network – Figure 14.12(e).
Note that the k-core decomposition approach is only the most
famous among many similar which define a structure of interest and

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
