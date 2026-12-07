# X Communities > Bipartite Community Discovery > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 571-572. Cite as [Atlas/303_exercises.md p.N].

<!-- p.571 -->
bipartite community discovery
571
at a time. We can also adapt label propagation by performing it
asynchronously and refining its results.
4. We can also redefine the local clustering coefficient, so that it is
based not on the number of triangles around a node (which cannot
exist in a bipartite network), but on the number of its surrounding
squares.
5. Alternatively, one could simply infer node similarity measures
by looking at their neighbors, or perform simple data clustering.
However, all these strategies show how our classical definition of
communities in networks cannot really capture the bipartite case.
39.6
Exercises
1. The network at http://www.networkatlas.eu/exercises/39/
1/data.txt is bipartite. Project it into unipartite and find five
communities with the Girvan-Newman edge betweenness al-
gorithm (repeat for both node types, so you find a total of ten
communities). What is the NMI with the partition proposed at
http://www.networkatlas.eu/exercises/39/1/nodes.txt?
2. Now perform asynchronous label propagation directly on the
bipartite structure. Calculate the NMI with the ground truth. Since
asynchronous label propagation is randomized, take the average of
ten runs. Do you get a higher NMI?
3. Consider the bi-adjacency matrix as a data table and perform
bi-clustering on it, using any bi-clustering algorithm provided in
the scikit-learn library. Do you get a higher NMI than in the
previous two cases?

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
