# XI Graph Mining > Deep Graph Learning Models > Practical Considerations

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 662-665. Cite as [Atlas/348_practical_considerations.md p.N].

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

<!-- p.663 -->
deep graph learning models
663
(a)
v
(b)
Figure 45.9: Two network mini-
batching approaches. The gray
nodes are not sampled and the
blue nodes are sampled. (a)
Random sampling, (b) Mini-
batching around the red focus
node.
37 Li Wan, Matthew Zeiler, Sixin Zhang,
Yann Le Cun, and Rob Fergus. Reg-
ularization of neural networks using
dropconnect. In International conference
on machine learning, pages 1058–1066.
PMLR, 2013
38 Nitish Srivastava, Geoffrey Hinton,
Alex Krizhevsky, Ilya Sutskever, and
Ruslan Salakhutdinov. Dropout: a
simple way to prevent neural networks
from overfitting. The journal of machine
learning research, 15(1):1929–1958, 2014
39 Michael Schlichtkrull, Thomas N Kipf,
Peter Bloem, Rianne Van Den Berg, Ivan
Titov, and Max Welling. Modeling re-
lational data with graph convolutional
networks. In European Semantic Web
Conference, pages 593–607. Springer,
2018
40 Johannes Gasteiger, Aleksandar
Bojchevski, and Stephan Günnemann.
Predict then propagate: Graph neural
networks meet personalized pagerank.
arXiv preprint arXiv:1810.05997, 2018
distance of three steps.
Regularization
As I mentioned in Section 4.1, one of the greatest woes of machine
learning is overfitting. Since you’re learning from a lot of data
bottom-up without imposing a theory top-down, you might end
up just learning the special quirks of the data you use for training.
In neural networks there are a few techniques to avoid overfitting,
which we normally call “regularization”. A classical strategy is called
“dropout”: you take your matrix W and you randomly set to zero
some entries or entire rows37,38.
When working with a graph neural network, you can do a special
variation of this: edge dropout39. Since you also have A besides W,
you can do dropout in A as well. This means to randomly remove
a few edges between layers, which will make it harder for your
framework to overfit to the original A.
Augmentation
Augmentation is something you’d do if your input graph is too
sparse, which means information might have a hard time propagat-
ing through the layers. Curiously, in this case you’d do the exact
opposite of the regularization strategy we just discussed: you’d try
to add virtual edges – or virtual nodes40. It might be difficult some-
times to add proper virtual edges to actually improve the situation
rather than adding noise, but in some cases things can be easier. For
instance, if you deal with a bipartite network, it’s kind of natural to
add virtual edges between nodes of the same type, if they have a lot

<!-- p.664 -->
664
the atlas for the aspiring network scientist
Figure 45.10: A bipartite net-
work, augmented with the
virtual edge in the blue dashed
line.
41 Federico Monti, Fabrizio Frasca,
Davide Eynard, Damon Mannion,
and Michael M Bronstein. Fake
news detection on social media using
geometric deep learning. arXiv preprint
arXiv:1902.06673, 2019
42 Yi Han, Shanika Karunasekera, and
Christopher Leckie. Graph neural
networks with continual learning for
fake news detection from social media.
arXiv preprint arXiv:2007.03316, 2020
43 Jonathan M Stokes, Kevin Yang,
Kyle Swanson, Wengong Jin, Andres
Cubillos-Ruiz, Nina M Donghia,
Craig R MacNair, Shawn French,
Lindsey A Carfrae, Zohar Bloom-
Ackermann, et al. A deep learning
approach to antibiotic discovery. Cell,
180(4):688–702, 2020
of common neighbors – as Figure 45.10, where the nodes sharing two
neighbors are connected with a virtual edge.
Applications
When deeply embedded in this book part, it is easy to lose oneself in
the mountain of ever-evolving details that make up one of the most
prolific publication grounds of the last half decade or so. One should
not lose sight that GNNs are always means to an end. I already
mentioned a few applications of shallow embedding learning in
Section 43.4, so I think it is high time we refresh our minds with a
few successful applications of GNNs out there.
Popular application of deep learning include in general those tasks
that are difficult to approach from a purely theoretical standpoint.
They are mostly scenarios when you’d normally make judgment calls
like “I’ll know it when I see it”. The GNN can try to do it for you.
For instance we have:
• Recommender systems: mostly this is link prediction in a bipartite
network of users consuming some sort of product (movie, book,
song, etc). This is normally done by learning which user embed-
dings are more likely to connect with which product embedding.
• Misinformation detection on social media: hoping to spot differ-
ences in the embeddings of real and fake news, or accounts that
spread misinformation from accounts that do not41,42.
• Network medicine: identifying organisms that could serve as new
antibiotics by figuring out how they would interact with given
pathogens43.
And more.

<!-- p.665 -->
deep graph learning models
665
45.6
Summary
1. Graph Attention Networks (GATs) allow you to weight the con-
tribution of each of node v’s neighbors with a learnable function,
which can help you further minimizing your loss function. This
makes them a more general version of GCNs, which have fixed
attention weights.
2. Graph transformers are GATs with multiple independently initial-
ized and learned attention functions. The results of these functions
are then combined to produce the layer’s output.
3. Graph variational autoencoders can help you generate random
graphs. They first learn the parameters behind the distributions of
the embeddings and then use these parameter to generate realistic
random embeddings, from which they can reconstruct a new
random adjacency matrix.
4. In Generative Adversarial Networks we have a generator and a
detector. The generator tries to make synthetic data as similar to
the real data as possible. The detector tries to distinguish synthetic
data from real one. This can lead to better and better generators.
5. Autoregressive models allow you to represent and learn depen-
dencies between edges when generating a graph, by treating it as
a sequence of zeros and ones whose next entries depend on the
previously generated ones.
6. You can have more sophisticated message-passing techniques that
operate on sets rather than numbers, and run the message-passing
process in a continuous way rather than in discrete steps.
7. Minibatching by sampling the nodes’ neighborhood can help
with computational efficiency, removing random edges can help
avoiding overfitting, and adding virtual edges can help when your
network is too sparse for effective message-passing.
45.7
Exercises
1. Implement a simple attention mechanism by replacing the
ˆD−1/2(I + A) ˆD−1/2 term from the function you developed in the
exercises of the previous chapter. The new α term comes from the
edge weights in the third column of the network at http://www.
networkatlas.eu/exercises/45/1/network.txt. The features are
at http://www.networkatlas.eu/exercises/45/1/features.txt.
Then run it on that network. (For the purposes of this and the
following exercises, you can use a completely random W)
