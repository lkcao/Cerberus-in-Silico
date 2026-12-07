# X Communities > Multilayer Community Discovery

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 572-572. Cite as [Atlas/304_multilayer_community_discovery.md p.N].

<!-- p.572 -->
1 Jungeun Kim and Jae-Gil Lee. Com-
munity detection in multi-layer graphs:
A survey. ACM SIGMOD Record, 44(3):
37–48, 2015
2 Obaida Hanteer, Roberto Interdonato,
Matteo Magnani, Andrea Tagarelli, and
Luca Rossi. Community detection in
multiplex networks, 2019
3 Michele Berlingerio, Michele Cos-
cia, and Fosca Giannotti. Finding
and characterizing communities in
multidimensional networks. In 2011
International Conference on Advances in
Social Networks Analysis and Mining,
pages 490–494. IEEE, 2011a
4 Jungeun Kim, Jae-Gil Lee, and Sungsu
Lim. Differential flattening: A novel
framework for community detection in
multi-layer graphs. ACM Transactions on
Intelligent Systems and Technology (TIST),
8(2):27, 2017
40
Multilayer Community Discovery
The last chapter of community discovery, at least for this book, fo-
cuses on multilayer networks. In multilayer networks, nodes can
belong to different layers and thus they can connect for different
reasons. In multilayer networks we want to find communities that
span across layers. For example, we want to figure out communities
of friends even if your friends are spread across multiple social media
platforms.
There are a few review works you can check out to have a more
in-depth exploration of the topic1,2. Here, I go over briefly the main
approaches and peculiar problems of community discovery in multi-
layer networks.
40.1
Flattening
Similar to the bipartite case, there is a relatively simple solution. You
can flatten the network by collapsing nodes across layers3, meaning
that you reduce the multilayer network to a network with a single
layer and weighted edges. The weights on the edges depend on the
multilayer connections. In practice, you’re collapsing a qualitative in-
formation – in which layer a connection appears – into a quantitative
one – an edge weight. This assumes that every edge type is equally
important. Then you can perform a normal mono-layer community
discovery. Figure 40.1 shows an example.
There are a few choices for your edge weights. The simplest
one could be to simply count the number of layers in which the
connection between the nodes appear. However, you might want to
take into account some interplay between the layers. For instance,
you can count the number of common neighbors that two nodes
have and use that as the weight of the layer, under the assumption
that a layer where two nodes have many common neighbors should
count for more when discoverying communities. Or you could use
“differential flattening4”: flatten the multilayer graph into the single
