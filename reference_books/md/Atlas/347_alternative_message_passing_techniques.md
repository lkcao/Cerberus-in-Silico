# XI Graph Mining > Deep Graph Learning Models > Alternative Message-Passing Techniques

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 661-662. Cite as [Atlas/347_alternative_message_passing_techniques.md p.N].

<!-- p.661 -->
deep graph learning models
661
26 Manzil Zaheer, Satwik Kottur, Siamak
Ravanbakhsh, Barnabas Poczos, Russ R
Salakhutdinov, and Alexander J Smola.
Deep sets. NeurIPS, 30, 2017
27 Charles R Qi, Hao Su, Kaichun Mo,
and Leonidas J Guibas. Pointnet:
Deep learning on point sets for 3d
classification and segmentation. In
CVPR, pages 652–660, 2017
45.4
Alternative Message-Passing Techniques
So far I’ve only discussed the same type of message-passing tech-
nique. This is the case where the messages from all nodes are aggre-
gated in discrete steps and summed up in a single-valued summary.
For instance, consider Figure 45.7. Here node v aggregates the mes-
sages from the neighbors by averaging them with its own embedding.
There are a couple of ways to challenge this approach.
v
[1, 0]
[0.8, 0.2]
[0.7, 0.3]
[0, 1]
(a)
v
[0.625, 0.375]
(b)
Figure 45.7: (a) A network with
2D node embeddings next to
their corresponding nodes. (b)
The resulting embedding for
node v, using average as the
aggregation function.
The first is by using set aggregators. In practice, this replaces the
average function we just used. You take the three embeddings as
a set and you use a function that, given a set, produces an output.
One example of such function is the hash we used for the Weisfeiler-
Lehman isomorphism test. To give you an idea of how it might work,
Figure 45.8(a) shows you a stupid set aggregator. Here we simply
say that the result of the message-passing for node v is a list of two
unordered sets. Unordered means that, in this case, {0, 1, 0.8, 0.7}
would be identical to {0.7, 1, 0, 0.8} – and any possible permutation.
We need this property because the message-passing still needs to be
a permutation-invariant operation – it doesn’t matter the order in
which we look at the neighbors.
There are, of course, smarter way to define set aggregators26,27.
And, with Janossy pooling, you can actually use a function that is not
v
[{0, 1, 0.8, 0.7},
{1, 0, 0.2, 0.3}]
(a)
v
[0.5, 0.5]
(b)
Figure 45.8: (a) The resulting
embedding for node v from
Figure 45.7(a), using a set ag-
gregation function. (b) Same as
(a), but by using a continuous
aggregation function.

<!-- p.662 -->
662
the atlas for the aspiring network scientist
28 Ryan L Murphy, Balasubramaniam
Srinivasan, Vinayak Rao, and Bruno
Ribeiro. Janossy pooling: Learning
deep permutation-invariant functions
for variable-size inputs. arXiv preprint
arXiv:1811.01900, 2018
29 Ben Chamberlain, James Rowbottom,
Maria I Gorinova, Michael Bronstein,
Stefan Webb, and Emanuele Rossi.
Grand: Graph neural diffusion. In
International Conference on Machine
Learning, pages 1407–1418. PMLR, 2021a
30 Benjamin Chamberlain, James Row-
bottom, Davide Eynard, Francesco
Di Giovanni, Xiaowen Dong, and
Michael Bronstein. Beltrami flow and
neural diffusion on graphs. Advances in
Neural Information Processing Systems, 34:
1594–1609, 2021b
31 Cristian Bodnar, Francesco Di Gio-
vanni, Benjamin Chamberlain, Pietro
Lio, and Michael Bronstein. Neural sheaf
diffusion: A topological perspective on
heterophily and oversmoothing in gnns.
Advances in Neural Information Processing
Systems, 35:18527–18541, 2022
32 Fabrizio Frasca, Emanuele Rossi,
Davide Eynard, Ben Chamberlain,
Michael Bronstein, and Federico Monti.
Sign: Scalable inception graph neural
networks. arXiv preprint arXiv:2004.11198,
2020
33 Rex Ying, Ruining He, Kaifeng
Chen, Pong Eksombatchai, William L
Hamilton, and Jure Leskovec. Graph
convolutional neural networks for
web-scale recommender systems. In
Proceedings of the 24th ACM SIGKDD
international conference on knowledge
discovery & data mining, pages 974–983,
2018a
34 Will Hamilton, Zhitao Ying, and Jure
Leskovec. Inductive representation
learning on large graphs. In NIPS, pages
1024–1034, 2017
35 Hanqing Zeng, Hongkuan Zhou,
Ajitesh Srivastava, Rajgopal Kannan,
and Viktor Prasanna. Graphsaint: Graph
sampling based inductive learning
method. arXiv preprint arXiv:1907.04931,
2019
36 Wei-Lin Chiang, Xuanqing Liu,
Si Si, Yang Li, Samy Bengio, and Cho-
Jui Hsieh. Cluster-gcn: An efficient
algorithm for training deep and large
graph convolutional networks. In
Proceedings of the 25th ACM SIGKDD
international conference on knowledge
discovery & data mining, pages 257–266,
2019
permutation invariant, and then average it over all permutations28.
Normally, there will be too many permutations to be able to do this
exhaustively. So you can randomly sample some permutations, or
deploy a canonical ordering of nodes – so there is only one order and
this operation becomes permutation invariant.
The second alternative is to use normal aggregation functions, but
refusing to run them in a discrete way. You can simulate a continu-
ous flow of information and then discretize it at an arbitrary moment.
This is a technique that we call continuous message passing29,30,31,32
and has relations with the more generic form of geometric deep
learning – of which graph neural networks are a special, discrete,
case.
To give an oversimplified example, in Figure 45.8(b) I only pass
half of the messages from the neighbors, which results in node v
preserving more of its own original embedding.
45.5
Practical Considerations
Computational Efficiency
In practically all cases, you don’t want to implement deep graph
neural network architectures by naively applying the operations I
explained to you so far. Consider the message-passing model: a node
can only send the same message to the MPGNN architecture. If you
have a hub with thousands of connections, you’re going to repeat the
same operation thousands of times, to achieve the same result. In a
GCN, since you’re doing a single matrix multiplication, you don’t
have this problem, but you have another one: if your graph is huge,
so are your matrices, and they might not fit in memory.
One thing you can do is to apply the sampling and mini-batching
strategies33,34,35,36 (Section 4.4). In a graph you need specific ways
of sampling. You know the intricacies of network sampling from
Chapter 29. As a refresher, Figure 45.9(a) shows that sampling nodes
randomly will most likely lead to disconnected samples where any
message-passing strategy won’t have anything to work with.
In the figure we were even lucky that the randomness lead to
somewhat connected patches, but each patch cannot communicate
with the others and we have wasted the time to sample and to com-
pute the messages to essentially receive no information whatsoever.
One minibatching strategy – which I show in Figure 45.9(b) – will
get the messages for node v from a given number of nodes from
v’s neighborhood, and then recursively sample the neighbors of the
neighbors and so on, until we reached the desired depth. In the fig-
ure, we want to receive messages from up to two neighbors, up to a
