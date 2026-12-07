# VIII The Hairball > Network Sampling > Induced

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 414-416. Cite as [Atlas/220_induced.md p.N].

<!-- p.414 -->
414
the atlas for the aspiring network scientist
8 Fred Morstatter, Jürgen Pfeffer, Huan
Liu, and Kathleen M Carley. Is the
sample good enough? comparing data
from twitter’s streaming api with
twitter’s firehose. In Seventh international
AAAI conference on weblogs and social
media, 2013
9 Fred Morstatter, Jürgen Pfeffer, and
Huan Liu. When is it biased?: assessing
the representativeness of twitter’s
streaming api. In Proceedings of the 23rd
international conference on world wide web,
pages 555–556. ACM, 2014
10 Jure Leskovec and Christos Faloutsos.
Sampling from large graphs. In
Proceedings of the 12th ACM SIGKDD
international conference on Knowledge
discovery and data mining, pages 631–636.
ACM, 2006
process humongous structures. The case is different when you rely
on an external data source. Most of the times, such data source will
be a large social media platform. In this scenario, one has to apply
double carefulness. API-based sampling is affected by fundamental
issues. Works in the past have shown that one has to be careful when
working with data sources that potentially yield non-representative
samples of the phenomenon at large8,9.
Note that you are not the only person in the world performing
network sampling. In most cases, you’re going to work with data
that has already been sampled by somebody else and you have no
control over how they extracted that sample from reality. This is true
also if you’re convinced that you are at the data source itself, for
instance the API of the social media platform. But then you should
ask yourself a few questions. Who has decided to use the platform?
Who is active and who is present but inactive? What data does the
provider make available? In such cases, you might need to carefully
consider what you do with the data and/or decide to perform a
network completion process (Section 29.5) – if it is possible at all.
29.1
Induced
Induced sampling works with a guiding principle. You specify a
set of elements that must be in your sample. Then, you collect all
information that is connected to the elements you selected10.
This is related, but not the same thing as, the concept of induced
subgraph, a graph formed from a subset of the vertices of the graph
and all of the edges connecting pairs of vertices in that subset – see
Section 27.4. When performing an induced subgraph, you only focus
on nodes, and you won’t obtain new nodes from your induction
procedure. When performing induced samples, instead, you usually
want to add nodes to your sample as well, besides edges.
Differently from simply making an induced graph, you can do
induced sampling in two ways: by focusing on nodes or by focusing
on edges.
Node Induced
If you focus on nodes, it means that you are specifying the IDs of a
set of nodes that must be in your sample. Then, usually, what you do
is collecting all their immediate neighbors. The issue here is clearly
deciding the best set of node IDs from which to start your sampling.
There are a few alternatives you could consider.
The first, obvious, one is to choose your node IDs completely
at random. Random sampling is a standard procedure in many

<!-- p.415 -->
network sampling
415
(a)
(b)
Figure 29.3: (a) A graph with
a thousand nodes. I select uni-
formly at random 1% of the
nodes, in green. I then induce a
graph with the selected nodes,
all their neighbors, and all con-
nections between them. (b) The
resulting node-induced graph.
other scenarios, and has its advantages. If the properties you’re
interested in studying are normally distributed in your population,
a large enough random sample will be representative. However,
when it comes to real world networks, such expectation might not be
accurate. For two reasons.
First, if your network is large – and if your network isn’t large why
the heck are you sampling it? – choosing node IDs at random might
end up reconstructing a disconnected sample. The likelihood of two
random nodes – or their neighbors – being connected is stupidly
low. Figure 29.3 shows an example of this issue. Even with a very
generous 1% random node sampling – which, in the Twitter example
I made earlier, would mean three million nodes! – the resulting node-
induced graph breaks down in multiple components. This might not
be a problem but, usually, large social networks are connected. Thus
ending up with a disconnected network, by definition, will mean that
you don’t have a representative sample.
Second, one of the properties most network scientists are inter-
ested in is the degree distribution. The degree distribution is emphat-
ically not distributed normally in your population (Section 9.3). Thus,
a random node-induced sample is unlikely to fairly represent the
hubs in your network.
Standard solutions for these two issues are simple. One can weight
their samples. Nodes are more likely to be extracted and be part of
the sample if they have a higher degree or PageRank. However, this
requires knowing this information in advance, which is not feasible if
you’re crawling your network from an API system.
Edge Induced
Another way to generate induced samples is to focus on edges rather
than nodes. This means selecting edges in a network and then crawl

<!-- p.416 -->
416
the atlas for the aspiring network scientist
11 Nesreen Ahmed, Jennifer Neville,
and Ramana Rao Kompella. Network
sampling via edge-based node selection
with graph induction. 2011
12 Nesreen K Ahmed, Jennifer Neville,
and Ramana Kompella. Space-efficient
sampling from social activity streams.
In Proceedings of the 1st international
workshop on big data, streams and heteroge-
neous source mining: algorithms, systems,
programming models and applications,
pages 53–60. ACM, 2012
13 Sang Hoon Lee, Pan-Jun Kim, and
Hawoong Jeong. Statistical properties of
sampled networks. Physical Review E, 73
(1):016102, 2006
their immediate neighbors. There are a few techniques to do so. One
is the obvious extension of random node induced sampling: random
edge induced sampling. You select edges at random and you collect
all their direct neighbors. Two more sophisticated approaches are
Totally Induced Edges Samples (TIES)11 and Partially Induced ones
(PIES)12.
The idea behind edge sampling is that it counteracts the down-
ward bias when it comes to the degree. In a network with a heavy-
tailed degree distribution, most nodes have a low degree. Thus, if
you pick one at random, it’s overwhelmingly likely that it will be
a low degree node. On the other hand, most edges are attached to
large hubs. Thus, if you pick an edge at random, it is likely that
a hub will be attached to it. This is a similar consideration of the
vaccination strategy we saw in Section 21.3.
There is an obvious downside to the edge sampling technique.
You cannot easily use it when interfacing yourself with a social media
API system. Very rarely such systems will allow you to start your
exploration from a randomly selected edge. Thus, in one way or
another, you’re always going to perform some form of node-induced
sampling.
29.2
Topological Breadth First Search Variants
The alternative to induced sampling is topological sampling. In
topological sampling you also start from a random seed, but then
you start exploring the graph. You’re not limited to the immediate
neighborhood of your seed as in the induced sampling, but you can
get arbitrarily far from your starting point. That is why one of the
key differences between induced sampling and topological sampling
is the seed set size. In induced sampling you have to have the largest
possible seed set, while in topological sampling you can start from a
single seed and explore from there.
One of the key advantages of topological sampling is that it works
well with API systems. There is also research showing that topolog-
ical sampling is, in general, less biased than induced sampling13. If
used for sampling purposes, DFS and BFS graph exploration fall into
this category.
There are fundamentally two families of topological sampling. The
first is a modification of the BFS approach. The idea is to perform
a BFS, but then adding a few rules to prevent some of the issues
affecting that strategy. This is what we focus on in this section. The
second big family is based on random walks and it will be the topic
of the next section. Note that this division is largely arbitrary, as
there is cross-pollination between these two categories, but it is a
