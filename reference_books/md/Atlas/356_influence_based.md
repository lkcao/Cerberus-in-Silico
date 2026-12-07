# XII Holistic Network Analysis > Graph Summarization > Influence Based

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 675-677. Cite as [Atlas/356_influence_based.md p.N].

<!-- p.675 -->
graph summarization
675
20 Surajit Chaudhuri and Umeshwar
Dayal. An overview of data warehousing
and olap technology. ACM Sigmod record,
26(1):65–74, 1997
21 Yuanyuan Tian, Richard A Hankins,
and Jignesh M Patel. Efficient aggre-
gation for graph summarization. In
Proceedings of the 2008 ACM SIGMOD
international conference on Management of
data, pages 567–580, 2008
22 Chen Chen, Xifeng Yan, Feida Zhu,
Jiawei Han, and S Yu Philip. Graph olap:
Towards online analytical processing on
graphs. In ICDM, pages 103–112. IEEE,
2008
23 Peixiang Zhao, Xiaolei Li, Dong Xin,
and Jiawei Han. Graph cube: on ware-
housing and olap multidimensional
networks. In Proceedings of the 2011 ACM
SIGMOD International Conference on
Management of data, pages 853–864, 2011
24 Ning Zhang, Yuanyuan Tian, and
Jignesh M Patel. Discovery-driven graph
summarization. In ICDE, pages 880–891.
IEEE, 2010
25 Kook Jin Ahn, Sudipto Guha, and
Andrew McGregor. Graph sketches:
sparsification, spanners, and subgraphs.
In SIGMOD-SIGACT-SIGAI, pages 5–14,
2012
26 Edo Liberty. Simple and deterministic
matrix sketching. In SIGKDD, pages
581–588, 2013
27 Mina Ghashami, Edo Liberty, and
Jeff M Phillips. Efficient frequent
directions algorithm for sparse matrices.
In SIGKDD, pages 845–854, 2016
network sampling.
Product
Place
Time
Full Database
Time
Place
Slice
Dice
Product
Place
Time
Drill
Product
Which products sold
when and where
Time and place of
all purchases across
all products
What sold when and
where, for a subset
of products, places,
& times
Which products
a place sold
Figure 46.6: An example of op-
erations on an OLAP database.
When not necessarily focusing on visualization, the simplifica-
tion approach uses a database metaphor to help the user navigate
between different “views” of the network data. A classical database
infrastructure is OLAP20, which stands for OnLine Analytical Pro-
cessing. In an OLAP database you have data that is inherently mul-
tidimensional, for instance sales can happen in different shops, at
different times, via different product categories, and customer classes,
etc. OLAP allows you to represent this with a “data cube” that you
can slice and dice to aggregate the dimensions. Figure 46.6 shows
you a visual representation of what different operations look like –
and mean.
Graph OLAP21,22,23 is fundamentally the same thing applied to
networks, using node/edge attributes and characteristics to drive the
simplification procedure. While traditional graph OLAP works best
with categorical node attributes, there are also ways to dice and slice
your graph using numeric attributes24, allowing you to also consider
node properties such as the degree.
Another related category of approaches is “graph sketches”25,26,27.
46.4
Influence Based
In influence-based summarization one is interested in having a sum-
marized graph in which influence events follow the same dynamics
as in the original graph. That is: if something is flowing through the
graph, percolating node to node, the percolation in the summarized
graph follows the same dynamics as in the original graph.
There are a few ways to wrap your head around this concept. I
feel that I can provide two very different approaches for you, that
should serve different types of understanding graph dynamics. The

<!-- p.676 -->
676
the atlas for the aspiring network scientist
28 Yasir Mehmood, Nicola Barbieri,
Francesco Bonchi, and Antti Ukkonen.
Csi: Community-level social influence
analysis. In Joint European Conference
on Machine Learning and Knowledge
Discovery in Databases, pages 48–63.
Springer, 2013
29 Manish Purohit, B Aditya Prakash,
Chanhyun Kang, Yao Zhang, and
VS Subrahmanian. Fast influence-based
coarsening for large networks. In
Proceedings of the 20th ACM SIGKDD
international conference on Knowledge
discovery and data mining, pages 1296–
1305, 2014
30 Michael Mathioudakis, Francesco
Bonchi, Carlos Castillo, Aristides Gio-
nis, and Antti Ukkonen. Sparsification
of influence networks. In Proceedings
of the 17th ACM SIGKDD international
conference on Knowledge discovery and
data mining, pages 529–537, 2011
first rests on a data-driven approach. Suppose you have a social
network, where nodes are people. Some users are early adopters
of a new product. As they perform an action, some of their friends
will see it and will imitate them. This means that you can detect
“tribes” of people reacting with the same timing to the same stimuli.
This is basically like doing community discovery, with the difference
being that you’re not maximizing internal density, but simply the
synchronization of an action. What I described is, for instance, what
GuruMine detects, and you can use Section 21.2 as a refresher.
(a)
(b)
Figure 46.7: (a) An influence
graph. The edge direction tells
you who influences whom.
The node color tells you the
detected “tribes”. (b) The sum-
mary graph, compressing all
tribes into a node, to preserve
influence dynamics.
Visually, this would look like Figure 46.7. The central hubs influ-
ence each other, and each is responsible for influencing their branch.
Thus one could summarize the graph as a clique of interacting tribes.
Of course, you don’t have to use GuruMine for this. In some cases, re-
searchers have used special adaptations to estimate community-level
influence28.
There’s a completely different way to interpret summarization
by influence preservation. We have seen that the spectrum of the
Laplacian can be used to partition a graph – solving the cut problem
(Section 11.5). This is related to diffusion processes: the reason why
the eigenvectors of the Laplacian help you with cutting is because
they are a sort of simulation of a diffusion process, and the edges to
cut are the bottlenecks though which things cannot flow efficiently.
For now, let’s take this for granted, but we’ll see more about this rela-
tionship in Section 47.2, where we’ll talk about using the Laplacian to
estimate distances between sets of nodes by releasing a flow from the
nodes in the origin to the nodes in the destination.
If we want to summarize the graph to preserve these diffusion
properties, we can use the Laplacian to guide our process. What
we’re after, in the simplest possible terms, is a smaller Laplacian ma-
trix, with fewer rows and columns, that has the same eigenvectors29.
Among other interesting approaches there is SPINE30. In SPINE,
one analyzes many influence events in the network. Then, SPINE
only keeps in the network the edges that are able to better explain

<!-- p.677 -->
graph summarization
677
(a)
(b)
Figure 46.8: (a) An influence
graph. The edge color rep-
resents the path taken by an
hypothetical spreading event.
(b) The summary graph, includ-
ing only the edges used in the
spreading process.
the paths of influence you observe. You might realize that an edge
is never used to transport information, and thus you could remove
it from the structure without hampering your explanatory power.
Figure 46.8 shows an example of this.
46.5
Summary
1. Graph summarization is the task of reducing the size of your
graph so that you can facilitate different operations, such as analy-
sis, storage, data cleaning, and/or network visualization.
2. There are many ways to perform summarization. One is to do so
via aggregation: you find coherent modules in your network and
you collapse them into the same node, aggregating all incoming
and outgoing edges.
3. A second category is compression: you similarly try to aggregate
the graph, but this time you record your operation in a model.
The model also has to be encoded, and thus you have to find the
simplest possible model that best represents your original graph.
4. The third approach is simplification. This is especially relevant for
visualization: you want to simplify the graph so that motifs that
would clutter its representation are reduced and do not cross each
other.
5. Finally, you might have influence in mind: some process is spread-
ing on your network and you want to keep only the connections
that are most likely responsible for that process to percolate
through the nodes.
6. Making a summary of a chapter about summarization is delight-
fully meta and I’m having a hell of a good time.
