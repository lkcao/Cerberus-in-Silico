# XI Graph Mining > Frequent Subgraph Mining > Machine Learning with Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 588-589. Cite as [Atlas/314_machine_learning_with_graphs.md p.N].

<!-- p.588 -->
1 Nino Shervashidze and Karsten
Borgwardt. Fast subtree kernels on
graphs. Advances in neural information
processing systems, 22, 2009
41
Frequent Subgraph Mining
Graph mining is a category of network analysis including the applica-
tion of machine learning and data mining techniques to the analysis
of complex networks. You got your machine learning primer back
in Chapter 4, which you should use as a reference in case you find
something here you don’t understand. This chapter focuses on one
of the traditional ways to do graph mining: to find frequent patterns
in the graph. In further chapters, I will then cover more recent tech-
niques which connect graph mining with the developments in neural
networks: first by transforming the graph in a less complex format
hat can be understood by traditional neural network architectures
(Chapters 42 and 43); and then by creating new neural network ar-
chitectures that can exploit the complex structure of a graph directly
(Chapter 44).
The idea in this chapter is to describe your graph by counting all
the different motifs that compose it – sometimes called graphlets1.
I will start with a brief introductory section connecting machine
learning and network science, and then delve deeper into why and
how we perform frequent subgraph mining.
41.1
Machine Learning with Graphs
The idea of applying machine learning to network science is to
train a model to find something interesting about your network. To
train your model you need to give it some features in some sort of
numerical form. This is important because one key thing you need to
do during training (and then during the evaluation) is to quantify how
well the model is doing. The problem with networks is that they are
structures, and not numbers. It is difficult to quantify something with
them. You need to transform the structure into a (set of) number(s) –
and do it in a smart way.
Traditionally, you would just collect a bunch of characteristics of
your network (or nodes, or edges) and feed them to a classifier. In

<!-- p.589 -->
frequent subgraph mining
589
Figure 41.1, we give the nodes’ degree and betweenness centrality
to a simple logistic regression model. The model can figure out that
blue nodes have high centrality but low degree, so that unclassified
node we have in grey is probably blue. This is how Rolx worked,
all the way back in Section 15.1 – but here we take a more general
approach than simply inferring node structural roles.
?
?
96%
4%
Logistic
Regression
Data
Model
Figure 41.1: An example of
classical machine learning
on graphs. The node colors
represent the node’s classes.
We can shift the perspective from learning something about the
nodes to learning something about the network in its entirety. The
same approach of computing statistics for a classifier can be used
here as well, for instance to estimate the similarity between two
networks (Section 48.1). You can use the degree distribution, the
global clustering coefficient, etc. You can also use a “bag of nodes”
approach, in which a network is described by the list of individual
properties of its nodes. Finally, and more relevantly for this chapter,
you can enumerate all subgraph motifs and their relative occurrences
to compare two networks, boiling down a complex network to the
counts of its substructures.
41.2
Network Motifs
Our experience with modeling real world networks tells us that they
are not random: they are an expression of complex dynamics shaping
their topology. Networks will tend to have overexpressed connection
patterns. Nodes and edges will form different shapes much more
– or less – often than what you’d expect if the connections were
random. For instance, the clustering coefficient analysis tells us that
you’re going to find more triangles than expected given the number
of nodes or edges.
