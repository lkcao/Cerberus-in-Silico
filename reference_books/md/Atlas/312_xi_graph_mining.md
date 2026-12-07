# XI Graph Mining

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 587-588. Cite as [Atlas/312_xi_graph_mining.md p.N].

<!-- p.587 -->
Part XI
Graph Mining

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
