# X Communities > Multilayer Community Discovery > Flattening

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 572-573. Cite as [Atlas/305_flattening.md p.N].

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

<!-- p.573 -->
multilayer community discovery
573
(a)
(b)
Figure 40.1: (a) A multilayer
network. (b) A weighted flatten-
ing of (a). An edge’s width is
proportional to its weight.
5 Marya Bazzi, Mason A Porter, Stacy
Williams, Mark McDonald, Daniel J
Fenn, and Sam D Howison. Community
detection in temporal multilayer
networks, with an application to
correlation networks. Multiscale Modeling
& Simulation, 14(1):1–41, 2016
layer version of it such that its clustering coefficient is maximized.
As with the bipartite case, simplistic solutions create problems.
The issue is the same: we lose information. When we translate a
layer into a weight, we don’t know any more which type of links
we’re looking at. Some types of links might contribute differently
to the communities. Moreover, flattening is not always possible,
or at least not straightforward. If a node in one layer is coupled
with multiple nodes in another layer, how do we represent it in the
flattened network?
40.2
Layer by Layer
There is another solution that is slightly more sophisticated than flat-
tening a multilayer network but that at the same time doesn’t require
you to go fully multidimensional in your analysis. It is performing
community discovery separately on each layer of your network and
then somehow combine your results. This is sort of like the approach
of dynamic community discovery where you perform your detection
on each snapshot of the network and then you aggregate the results
(Section 35.4).
In fact, one could see each snapshot of the network as a layer –
or vice versa: each layer as a snapshot. Thus anything we do on an
evolving network we could also do on a multilayer one. And – why
not? – we could even have evolving multilayer networks, putting
the two together5. The solution is not ideal, though, because there
are many assumptions you have on a dynamic networks that you
might break on a multilayer network – and vice versa. For instance,
in a dynamic graph you have some sort of continuity assumption:
one snapshot should be, in principle, similar to the next. There is no
requirement of similarity between layers: in fact, they can even be
strongly anti-correlated.
For these reasons, you need some specialized community discov-
ery approaches. In one approach, one could build a matrix where
