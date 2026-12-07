# XI Graph Mining > Message-Passing & Graph Convolution > Limits of the Message-Passing Approach

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 639-643. Cite as [Atlas/338_limits_of_the_message_passing_approach.md p.N].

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

<!-- p.640 -->
640
the atlas for the aspiring network scientist
7
8
9
10
11
12
2
3
4
5
6
1
[1, 1, 2, 2, 1, 1]
[4, 4, 6, 6, 4, 4]
[4, 4, 6, 6, 4, 4]
[1, 1, 2, 2, 1, 1]
(a)
12
13
14
15
11
3
4
5
1
2
[3, 2, 3, 2, 2]
[10, 8, 10, 7, 7]
[9, 8, 9, 8, 8]
[3, 2, 3, 2, 2]
(b)
Figure 44.3: Two non-
isomorphic networks with 1D
embeddings passing through
one layer of a simple MPGNN.
(a) Leading to the same result.
(b) Leading to different results.
14 Ryan Murphy, Balasubramaniam
Srinivasan, Vinayak Rao, and Bruno
Ribeiro. Relational pooling for graph
representations. In International
Conference on Machine Learning, pages
4663–4673. PMLR, 2019
15 Christopher Morris, Martin Ritzert,
Matthias Fey, William L Hamilton,
Jan Eric Lenssen, Gaurav Rattan, and
Martin Grohe. Weisfeiler and leman
go neural: Higher-order graph neural
networks. In Proceedings of the AAAI
Conference on Artificial Intelligence,
volume 33, pages 4602–4609, 2019
16 Cristian Bodnar, Fabrizio Frasca,
Yuguang Wang, Nina Otter, Guido F
Montufar, Pietro Lio, and Michael
Bronstein. Weisfeiler and lehman go
topological: Message passing simplicial
networks. In International Conference
on Machine Learning, pages 1026–1037.
PMLR, 2021
Figure 41.4 to show when Weisfeiler-Lehman gets it right. As you can
see, using the same 1D embeddings and the sum as the aggregate
and update functions, the different structures generate different
embeddings, as one would expect.
There are ways to fix this problem. A simple one involves extend-
ing H0 with additional features, specifically features that associate
each node with a unique ID14. In this way, the MPGNN can identify
when two nodes share a neighbor, which will allow it to distinguish
structures Weisfeiler-Lehman cannot. It’s relatively simple to do this:
just concatenate to H0 the |V| × |V| identity matrix I. This is all fine
and dandy, but the problem is that now we lose the permutation
invariance requirement, since now we’re forcing the graph to have a
specific node ordering. This can be solved by aggregating informa-
tion from all possible orderings, basically running the MPGNN for all
possible permutation of nodes. While this will lead to permutation
invariance, one should note that trying all permutations of nodes is
something you can do only for small graphs with few nodes.
More tractable solutions exploit high order dynamics (Chapter
34). For instance, in the k-MPGNN approach15 one realizes that what
I just described is merely a 1-MPGNN, where nodes get messages
individually from their neighbors. But we can imagine a 2-MPGNN
where each pair of nodes receives messages from its neighboring
pairs of nodes – pairs with which they share a node. Then you can
have as many k-MPGNN as you want, with each set of k nodes
communicating with all other sets of k nodes with which they share
k −1 nodes. Figure 44.4(a) shows an example, where you can see the
two graphs should lead to different embeddings, as the node pair in
blue gets updates from a different number of adjacent node pairs – in
green – in the two cases.
Another high-order tactic is to use simplicial complexes16. To cut a
long story short, the idea here is that messages not only pass through
edges, but also through simplicial complexes, with their own cus-
tomized aggregate and update functions. This solves many problems
because, as you can see in Figure 44.4(b), even if Weisfeiler-Lehman

<!-- p.641 -->
message-passing & graph convolution
641
(a)
(b)
Figure 44.4: (a) A 2-MPGNN
where I identify with a green
outline all node pairs adjacent
to the node pair in the blue
outline. (b) A MPGNN with
simplicial complexes of three
nodes, highlighted with a blue
fill.
thinks that the two graphs are isomorphic, a simplicial MPGNN does
not, because it sees that one has two simplicial complexes that the
other does not. This approach of using high order structures connects
to a more general “topological” learning, of which graph neural
networks are a special case.
Smoothing Problems
There’s another issue with MPGNNs. As I told you, more layers
allow you to pool information from farther away in the network. One
thing you might be tempted to do is to pool information from the
entire network. That is to say, you could decide to have l layers so
that l is the diameter of the network. This way you know that, in
the end, even the farthest away pair of nodes will exchange some
information. However, you start to run into troubles, a specific kind
of trouble we call “smoothing”.
To understand smoothing, let’s take the process we started in
Figure 44.2 and let’s keep unfolding it. In Figure 44.2 we stopped
at the second layer, so in Figure 44.5 I start from the third and I
continue for a few layers. What do you observe?
All embeddings are getting more and more similar to each other.
That is, the MPGNN is losing its capability to distinguish the nodes
in the network. A few more layers, and each node will get the same
embeddings. In MPGNN, you either stop early or you run long
enough to become a vector of constants. You knew this was going
to happen, because this is exactly the same dynamics I showed you
back in Section 11.6, when we talked about reaching a consensus in
the network. From that section you know that the eigenvalues of the
Laplacian will tell you when you will reach the consensus, so you
should stop far before that point.
Well, actually there are other things you can do to prevent smooth-

<!-- p.642 -->
642
the atlas for the aspiring network scientist
3
4
5
6
7
1
2
[0.747, 0.253]
[0.746, 0.254]
[0.698, 0.302]
[0.492, 0.508]
[0.294, 0.706]
[0.249, 0.751]
[0.250, 0.750]
(a) H3
3
4
5
6
7
1
2
[0.719, 0.281]
[0.719, 0.281]
[0.672, 0.327]
[0.494, 0.506]
[0.321, 0.679]
[0.278, 0.722]
[0.278, 0.722]
(b) H4
3
4
5
6
7
1
2
[0.696, 0.304]
[0.696, 0.304]
[0.653, 0.347]
[0.495, 0.505]
[0.341, 0.659]
[0.300, 0.700]
[0.300, 0.700]
(c) H5
Figure 44.5: The result of ap-
plying several more layers to
the network in Figure 44.2: (a)
third, (b) fourth, and (c) fifth
layer.
17 Andreas Veit, Michael Wilber, and
Serge Belongie. Residual networks
are exponential ensembles of relatively
shallow networks. arXiv preprint
arXiv:1605.06431, 1(2):3, 2016
18 Trang Pham, Truyen Tran, Dinh
Phung, and Svetha Venkatesh. Column
networks for collective classification.
In Proceedings of the AAAI conference on
artificial intelligence, volume 31, 2017
19 Kyunghyun Cho, Bart van Mer-
rienboer, Caglar Gulcehre, Dzmitry
Bahdanau, Fethi Bougares, Holger
Schwenk, and Yoshua Bengio. Learn-
ing phrase representations using rnn
encoder–decoder for statistical machine
translation. In EMNLP, pages 1724–1734,
2014
20 Keyulu Xu, Chengtao Li, Yonglong
Tian, Tomohiro Sonobe, Ken-ichi
Kawarabayashi, and Stefanie Jegelka.
Representation learning on graphs
with jumping knowledge networks.
In International conference on machine
learning, pages 5453–5462. PMLR, 2018b
21 Jiaxuan You, Zhitao Ying, and Jure
Leskovec. Design space for graph neural
networks. Advances in Neural Information
Processing Systems, 33:17009–17021, 2020
ing. One of them is to use the skip-connection approach. The sim-
plest way to do it is by not blindly accepting the message arriving
from the neighbors. For each node v, you can run your update func-
tion on the message v receives plus v’s representation in the previous
layer17. In practice, v remembers what it was and only updates a
little bit with the new information. This makes information propa-
gate more slowly in the MPGNN which, given that our problem is
over-smoothing, it’s a feature, not a bug. The way you combine the
new message with the old representation is up to you, you can figure
out which function works best for your case18. Since you’re using a
node’s embedding to update itself, this is a type of recurrent neural
network19.
Another neat thing you can do is the so-called jumping knowledge
network20. In this approach, the final embedding for node v in your
MPGNN is not the final layer, but a concatenation of v’s intermediate
embeddings from all layers. If you had d dimensional embeddings
and l layers, the final embedding for v has not length d, but length ld.
You could also add layers that do not pass messages among
nodes21, such as ones coming from more classical neural network
designs.
Over-Squashing
So, adding too many layers will cause smoothing, which is a bad
news. The even worse news is that it won’t even help with the orig-
inal problem, which is that there are some nodes in the periphery
whose messages are going to be largely ignored. Even if you have
l layers in a network with diameter l, when the message from the
peripheral node arrives to its most distant nodes, it has changed
so much it became irrecognizable. Figure 44.6 shows you why: the
original message – the pure blue color representing its content – has

<!-- p.643 -->
message-passing & graph convolution
643
Figure 44.6: An example of
oversquashing. Horizontal
arrows represent the passed
message. Loopy arrows repre-
sent the aggregate step of the
receiving node. The color of the
arrow represent what’s being
passed.
22 Jake Topping, Francesco Di Giovanni,
Benjamin Paul Chamberlain, Xiaowen
Dong, and Michael M Bronstein.
Understanding over-squashing and
bottlenecks on graphs via curvature.
arXiv preprint arXiv:2111.14522, 2021
passed through many “aggregate” steps – in green –, each of them
changing it with the current node’s attributes.
It’s like a game of telephone that has ran for too long. By the end,
the message passed to the final recipient node is completely green:
the intermediate nodes have erased all the blue information con-
tained in the original message. Central hubs with high betweenness
are the culprit and can “squash” virtually all messages with their
own attributes, resulting in less expressive embeddings at the end22.
44.3
Convolution
It is now time to go into the dreaded math I foreshadowed at the
beginning of the chapter. There are many reasons why this is a
good idea. One of them is to realize that most of what I said so
far is nothing more than a bunch of matrix multiplications. This
gives you an idea why there has been an explosion of popularity
with neural network approaches: it’s not because these are fancy
algorithms. Matrix multiplication ain’t fancy but it works, and it has
the convenient property that you can do it blazingly fast on a GPU.
It is aligning the neural network approaches with how the hardware
works that led to the gains.
Message-Passing as Matrix Multiplications
Ok, so how is a MPGNN really a matrix multiplication? Remember
the key ingredient: we have a |V| × d matrix H0 with d dimensional
node features. Then we want each node v to look at the features of
all its neighbors. What matrix can tell you the neighbors of a node?
The good ol’ adjacency matrix A. So the most barebone graph neural
network possible can be expressed simply as:
Hl = AHl−1,
that is to say: to get the values for layer l, you take those from
layer l −1 and you aggregate them by multiplying Hl−1 by the
adjacency matrix A. You know from Section 5.2 that the result of
multiplying a |V| × d matrix (H0) to a |V| × |V| matrix (A) is going to
be another |V| × d matrix – so H1 will be just another node attribute
matrix. Figure 44.7 shows an abstract representation of how this
happens.
