# IV Centrality > Node Roles > Node Embeddings

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 233-235. Cite as [Atlas/121_node_embeddings.md p.N].

<!-- p.233 -->
node roles
233
Figure 15.9: The regular equiv-
alence of the nodes from the
network in Figure 15.8. The
rows and columns of the matrix
are sorted according to the
numerical id of the node.
8 Jie Zhou, Ganqu Cui, Zhengyan
Zhang, Cheng Yang, Zhiyuan Liu, and
Maosong Sun. Graph neural networks:
A review of methods and applications.
arXiv preprint arXiv:1812.08434, 2018
9 Zonghan Wu, Shirui Pan, Fengwen
Chen, Guodong Long, Chengqi Zhang,
and Philip S Yu. A comprehensive
survey on graph neural networks. arXiv
preprint arXiv:1901.00596, 2019
have the same relationships with the same people (in fact, they would
be the same person – although this is not a necessary requirement
for structural equivalence). Two women can be automorphically
equivalent if they have the same number of husbands and the same
number of children. Finally, to be regularly equivalent to a married
woman with children you have to be a married woman with children,
even if you have a different number of relations – the woman with
fewer husbands will definitely lead a less frustrating life.
There are many other measures of node similarity. Researchers
usually define new ones to better solve a problem called “link predic-
tion”, under the assumption that two similar nodes are more likely
to connect to each other. We will see more node similarity measures
than you want to know in Chapter 23. Node similarity can be used to
estimate network similarity, which is the topic of Chapter 48.
15.3
Node Embeddings
So far we’ve been pretty rigid in the way we wanted to classify nodes
into roles. Either we explicitly defined the roles with strict rules, or
we adopted the similarity approach, finding which node plays a
similar structural role to which other node. This is a sort of “zero-
dimensional” approach, where everything collapses in a single label.
One could use instead node embeddings, which determine the role
of a node with a vector of numbers and then classifies the node with
it. Recently, the most common way to discover such roles has become
the use of graph neural networks. I will explain more in detail how
they work much later in the book – if you think what follows is a
bunch of gobbledygook, you should check out Part XI. Here I will
just show the general shape of the problem they are solving and how
it can be used to infer node roles.
When it comes to detect node roles, graph neural networks use
machine learning techniques (Chapter 4) to learn a function classify-
ing nodes8,9. Figure 15.10 shows a general schema for graph neural
networks. We start from some training data. This could be the graph
itself with some nodes labeled and some not, or a graph or a collec-
tion of graphs with labeled nodes. We pass this graph as the input to
the hidden layers. The role of the hidden layers is to learn a function

<!-- p.234 -->
234
the atlas for the aspiring network scientist
Input Layer
Output Layer
Learning f
Hidden Layers
?
?
?
Figure 15.10: A general schema
for graph convolutional learn-
ing. The gray nodes in the
input network are unclassified.
By learning the function f be-
hind the classification of nodes,
we can classify the rest of the
network (yellow outline in the
output layer).
10 Yaguang Li, Rose Yu, Cyrus Shahabi,
and Yan Liu. Diffusion convolutional
recurrent neural network: Data-driven
traffic forecasting. arXiv preprint
arXiv:1707.01926, 2017b
11 Bing Yu, Haoteng Yin, and Zhanxing
Zhu. Spatio-temporal graph convo-
lutional networks: a deep learning
framework for traffic forecasting. In
IJCAI, pages 3634–3640. AAAI Press,
2018
12 Sijie Yan, Yuanjun Xiong, and Dahua
Lin. Spatial temporal graph convo-
lutional networks for skeleton-based
action recognition. In Thirty-Second
AAAI Conference on Artificial Intelligence,
2018
13 Ashesh Jain, Amir R Zamir, Sil-
vio Savarese, and Ashutosh Saxena.
Structural-rnn: Deep learning on spatio-
temporal graphs. In Proceedings of the
IEEE Conference on Computer Vision and
Pattern Recognition, pages 5308–5317,
2016
f that can explain why each node has a specific label/value. Once f
is learned, you will obtain the labels of the non-classified nodes, or
you’ll be able to classify a new, previously unseen, graph.
Typically, f assumes that each node can be represented by a vector,
called state. We’re going to see in Chapter 44 more than you want to
know on how to make smart fs.
But modifying the way you learn f is not the only possible variant.
You could also modify the input and output layers, to change the
task itself. For instance, you could try to predict spatiotemporal
networks10,11,12,13: by having as input a dynamic network with
changing node states, you could predict a future node state. Figure
15.11 shows a simplified schema for the task. Think, for instance,
about traffic load: given the way traffic evolves, you want to be able
to predict how many cars will hit a specific road straight (edge) or
intersection (node).
Other possible applications are the generation of a realistic net-
work topology (Chapter 18), the prediction of a link (Chapter 23), or
summarizing the graph (Chapter 46). Given that these are not related
to node roles, I’ll deal with such applications in the proper chapters.
Input Layer
Output Layer
Hidden Layers
Learning f
1,2,1,2,1,?
1,2,1,2,1,2
Figure 15.11: A schema for
spatial-temporal neural net-
works. We have an activation
timeline for each node (here
showing only one). The task is
predicting the activation state in
the next timestep.

<!-- p.235 -->
node roles
235
15.4
Summary
1. Going beyond node centrality, we can attach to nodes qualitative
roles, rather than quantitative estimations of their importance.
These qualitative roles are dependent on the node’s position in
the network topology. Traditionally, this is an “unsupervised”
learning task, in which you don’t know any node role and you’re
substantially inventing your own definition.
2. There are many ways to define roles, some well known are brokers
– in between communities –, gatekeepers – on the border of a
community –, and more. A popular algorithm to detect node roles
is Rolx.
3. We can detect nodes playing the same role in a topology by esti-
mating their structural similarity: their tendency of connecting to
the same set of neighbors.
4. Node role could also be a supervised learning problem, where
you have some node roles in your data and you want to discover
the latent rules that determine them. Graph neutral networks
are a popular way to do so. In this technique, we don’t have
(necessarily) a definition of what the role is, but some already
labeled data on which we can train the algorithm.
15.5
Exercises
1. For the network at http://www.networkatlas.eu/exercises/15/
1/data.txt, I precomputed communities (http://www.networkatlas.
eu/exercises/15/1/comms.txt). Use betweenness centrality to
distinguish between brokers (high centrality nodes equally con-
necting to different communities) and gatekeepers (high centrality
nodes connecting with different communities but preferring their
own).
2. Use the network from the previous question to distinguish be-
tween core community nodes (high degree nodes with all their
connections going to members of their own community) and
peripheral community nodes (low degree nodes with all their
connections going to members of their own community).
3. Calculate the structural equivalence of all pairs of nodes from the
network used in the previous question. Which two nodes are the
most similar? (Note: there could be ties)
