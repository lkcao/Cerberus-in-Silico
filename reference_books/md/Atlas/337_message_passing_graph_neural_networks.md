# XI Graph Mining > Message-Passing & Graph Convolution > Message-Passing Graph Neural Networks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 637-639. Cite as [Atlas/337_message_passing_graph_neural_networks.md p.N].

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

<!-- p.638 -->
638
the atlas for the aspiring network scientist
special juice of MPGNNs. Depending on how you compose the
messages, aggregate them, and use them to update a node, you can
lead your graph neural network to achieve different objectives. In the
figure I decided that the message composition was just the identity,
i.e. the node attributes are passed “as they are”. The aggregation
function was the element-wise average, so nodes 3 and 5 aggregate
to [(1 + 0.1)/2, (0 + 0.9)/2] = [0.55, 0.45]. Then the updating function
was sum and then softmax – to keep the property that the node
attributes for each node sum to 1. So node 7 updates as so f tmax([0.4 +
0.55, 0.6 + 0.45]) = [0.475, 0.525]. Of course you can use any arbitrary
combination of functions here.
One round of messaging, aggregating, and updating constitutes
one layer of the MPGNN. In the figure, that results in building a
new attribute matrix. We call it H1, because it is the result of the
first layer applied to H0. The power of MPGNNs is that you can pile
up multiple layers. Figure 44.2 shows you how we get H2 from the
second layer, which boils down to re-applying the same aggregate
and update functions to H1.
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
(a) H0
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
(b) H1
3
4
5
6
7
1
2
[0.781, 0.219]
[0.783, 0.217]
[0.735, 0.265]
[0.488, 0.512]
[0.257, 0.743]
[0.212, 0.788]
[0.217, 0.783]
(c) H2
Figure 44.2: (a) The original
network. (b) The result of
applying the first layer of
message-passing. (c) The result
of applying the second layer.
You can see how this can be powerful: in H2 we’re starting to
delineate very clearly not only the clustered structure of the network,
but also which nodes are in which position in this clustered structure,
whether on the border or deeply embedded in the community.
Why do we want to have multiple layers? Because in this way,
for each node v, we can pool information from v’s extended neigh-
borhood. At the first layer, we only get information from its direct
neighbors. At the second layer, however, those neighbors have embed-
ded some information from their neighbors, which is now passed to
v as well. At layer l, Hl
v encodes information at l hops from v. More
interestingly, this “information” that is passed is not merely about the

<!-- p.639 -->
message-passing & graph convolution
639
8 Diego Marcheggiani and Ivan Titov.
Encoding sentences with graph con-
volutional networks for semantic role
labeling. arXiv preprint arXiv:1703.04826,
2017
9 Komal K Teru and William L Hamil-
ton. Inductive relation prediction on
knowledge graphs. ICML, Virtual, 2020
10 Koustuv Sinha, Shagun Sodhani, Jin
Dong, Joelle Pineau, and William L
Hamilton. Clutrr: A diagnostic bench-
mark for inductive reasoning from text.
arXiv preprint arXiv:1908.06177, 2019
11 Peter W Battaglia, Jessica B Hamrick,
Victor Bapst, Alvaro Sanchez-Gonzalez,
Vinicius Zambaldi, Mateusz Mali-
nowski, Andrea Tacchetti, David
Raposo, Adam Santoro, Ryan Faulkner,
et al. Relational inductive biases, deep
learning, and graph networks. arXiv
preprint arXiv:1806.01261, 2018
12 Pablo Barceló, Egor V Kostylev,
Mikael Monet, Jorge Pérez, Juan
Reutter, and Juan-Pablo Silva. The
logical expressiveness of graph neural
networks. In 8th International Conference
on Learning Representations (ICLR 2020),
2020
13 Keyulu Xu, Weihua Hu, Jure
Leskovec, and Stefanie Jegelka. How
powerful are graph neural networks?
arXiv preprint arXiv:1810.00826, 2018a
features, but it depends on the structure of the network as well. H1 is
not dependent only on H0 but also on the structure of G! The same
H0 on a different G will produce a different H1. Isn’t that neat?
Before I move on to the sections showing where this neatness
ends, a few concluding remarks. So far we have worked with simple
graphs. However, you know that networks come in various flavors,
and your MPGNN should take that into account. For instance, if
you’re working with multilayer networks, you need your aggregate
and update functions to run over the various different edge types8,9.
However, a more flexible approach is to realize that the edge type is
nothing more than a feature of the edge. So we can treat this as any
other feature, and including it in the aggregate function that we use
to pass the message to the nodes10.
Note also that there’s no one stopping from having edges passing
messages to each other, or to summarize a graph embedding by
updating at each layer the graph’s embedding with a combination of
its node and edge embeddings11,12.
44.2
Limits of the Message-Passing Approach
Relations to Isomorphism Test
It’s worth to make a quick pause and point back to Section 41.3,
where I explained the Weisfeiler-Lehman isomorphism test. In that
section I told you that this isomorphism test is important because it
approximates the behavior of MPGNNs. If you go and read this sec-
tion again, you’ll realize that Weisfeiler-Lehman is exactly a message-
passing network, with specific aggregating and updating functions.
In fact, there are proofs showing that this style of message-passing
network can distinguish – at best – the same structures of Weisfeiler-
Lehman13. That is to say that, in the cases where Weisfeiler-Lehman
fails the isomorphism test, a MPGNN would fail to distinguish struc-
tures – returning the same Hl for different Gs. Bummer.
The full proof is sophisticated and a bit much to include in this
book, but I’ll give you a superficial intuition about it. Consider
Figure 44.3(a). Here I show you the networks I used in Figure 41.5
to show you a case in which Weisfeiler-Lehman gets it wrong: it
says the graphs are isomorphic when they aren’t. I use as simple 1D
embedding the node degrees. The aggregate and update functions
of the MPGNN are the sum. As you can see, once we pass through
a layer, both networks generate the same embeddings, even though
the structures are different and one would expect them to lead to
different embeddings.
On the other hand, in Figure 44.3(b) we have the graphs I used in
