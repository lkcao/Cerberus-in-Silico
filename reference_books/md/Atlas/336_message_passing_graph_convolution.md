# XI Graph Mining > Message-Passing & Graph Convolution

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 636-637. Cite as [Atlas/336_message_passing_graph_convolution.md p.N].

<!-- p.636 -->
1 Li Deng, Dong Yu, et al. Deep learning:
methods and applications. Foundations
and Trends® in Signal Processing, 7(3–4):
197–387, 2014
2 Yann LeCun, Yoshua Bengio, and
Geoffrey Hinton. Deep learning. nature,
521(7553):436–444, 2015
3 Ian Goodfellow, Yoshua Bengio, and
Aaron Courville. Deep learning. MIT
press, 2016
44
Message-Passing & Graph Convolution
In this chapter we start dealing with the development of deep learn-
ing methods that work on a graph. The difference with what we’ve
seen so far is that the embedding methods from the previous chap-
ters encode the graph’s structure so that we can use non-graph deep
learning methods to learn something about the graph. Here we scrap
that approach and try to adapt the deep learning methods to be able
to work and learn directly on the graph. Which is why the organiza-
tion of this chapter and the next has one section per deep learning
approach, explaining how that specific deep learning approach can
be performed on a graph.
For these two chapters to make most sense and to understand
most of the lingo, you’d be required to know more about what deep
learning is. This is outside the scope of this book, as it deserves a
(couple of) book(s) on its own. For this reason, I suggest you some
readings1,2,3, which might help you figuring out better what is going
on.
A note about terminology. Formally speaking, graph convolutional
networks and other more sophisticated approaches such as graph
attention networks are all part of the family of message-passing
graph neural networks, which is the most general model and it
includes the two. However, to take things step by step and make
them more digestible, I’ll slightly abuse the terminology. For now
on, “message-passing graph neural network” in this book refers
not to the general class, but to the basic class. This makes it easier to
introduce graph convolutional networks for the special thing they
do. But, technically speaking, there is no difference between graph
convolutional networks and message-passing graph neural networks,
because graph convolutional networks are a type of message-passing
graph neural networks.

<!-- p.637 -->
message-passing & graph convolution
637
4 Franco Scarselli, Sweah Liang Yong,
Marco Gori, Markus Hagenbuchner,
Ah Chung Tsoi, and Marco Maggini.
Graph neural networks for ranking web
pages. In The 2005 IEEE/WIC/ACM In-
ternational Conference on Web Intelligence
(WI’05), pages 666–672. IEEE, 2005
5 Marco Gori, Gabriele Monfardini,
and Franco Scarselli. A new model
for learning in graph domains. In
Proceedings. 2005 IEEE International Joint
Conference on Neural Networks, 2005.,
volume 2, pages 729–734. IEEE, 2005
6 Christian Merkwirth and Thomas
Lengauer. Automatic generation
of complementary descriptors with
molecular graph networks. Journal of
chemical information and modeling, 45(5):
1159–1168, 2005
7 Justin Gilmer, Samuel S Schoenholz,
Patrick F Riley, Oriol Vinyals, and
George E Dahl. Neural message passing
for quantum chemistry. In ICML, pages
1263–1272. JMLR. org, 2017
44.1
Message-Passing Graph Neural Networks
Before I start throwing math at you, I’ll start with a simple graphical
example of what a message-passing graph neural network (MPGNN)
is. The reason is that this type of architecture is the basis of all the
variants that will follow. Understanding this will provide the foun-
dation to figure out what happens in graph convolution networks
and in other models. The example I give here is pretty cartoonish,
but is should help understanding. It is based on the early attempts
to define graph neural networks4,5,6, which have been constantly
refined over time7.
One key component in this framework is that the nodes start
with some feature matrix, which we will call H0. H0 is a |V| × d
matrix, associating each node with a vector of length d of features. If
your graph doesn’t have node attributes, you can always use some
structural properties as attributes, for instance their degree.
The key process of a message-passing graph neural network is...
message passing. At each iteration – which we call layer – we do
three things:
1. Each node formulates a message based on its current node at-
tributes and passes it to all its edges;
2. Each node receives the messages from its neighbors and aggregates
them;
3. Each node updates its own attributes based on the aggregated
messages.
Figure 44.1 shows this process graphically for a node, and the final
result for the whole network.
Note how I emphasized the words “message” “aggregate” and
“update”. That is because those are the functions that power the
3
4
5
6
7
1
2
[0.8, 0.2]
[0.9, 0.1]
[1.0, 0.0]
[0.4, 0.6]
[0.1, 0.9]
[0.0, 1.0]
[0.2, 0.8]
3
4
5
6
7
1
2
[0.818, 0.182]
[0.832, 0.168]
[0.802, 0.198]
[0.475, 0.525]
[0.198, 0.802]
[0.154, 0.846]
[0.182, 0.818]
3
5
7
[1.0, 0.0]
[0.55, 0.45]
[0.475, 0.525]
[0.4, 0.6]
[0.1, 0.9]
AVG
Sum + Softmax
Figure 44.1: A potential
message-passing graph neu-
ral network architecture. From
left to right: a network with 2D
node attributes; the message-
passing procedure for node
7; the result of the message-
passing for all nodes. The
different colors in the message-
passing procedure highlight
the three steps: message com-
position and passing in purple,
aggregation in blue, and update
in green.
