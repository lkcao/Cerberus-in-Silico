# XI Graph Mining > Message-Passing & Graph Convolution > Convolution

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 643-650. Cite as [Atlas/339_convolution.md p.N].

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

<!-- p.644 -->
644
the atlas for the aspiring network scientist
H0
A
Layer 1
Layer 2
H1
A
Figure 44.7: The basic archi-
tecture of a MPGNN in matrix
form. The blue rectangle rep-
resents the matrix for node
features, red rectangle for the
adjacencies, and green rectangle
for the hidden features.
Note how in the figure I use different colors for H0 and H1, stress-
ing that the former is data while the latter is a representation of
what we’ve learned in the first layer. This process – and equation
– describes the aggregation step of the MPGNN I described at the
beginning of Section 44.1 – except that here the aggregation function
is the sum and not the average.
There are some issues with this formulation which you can solve
by implementing the update step of the MPGNN. If Hk = Hl−1A,
then each node v completely forgets its l −1 features – which is a
problem especially for the first layer, since in that case the H0 features
we’re forgetting are literally node v’s actual real features. To fix this
issue we add self loops in the update step, assuming that each node v
is a neighbor of itself. This is also a matrix operation! It is equivalent
to adding the identity matrix I to A. So now we have:
Hl = (I + A)Hl−1.
Using a different perspective, this is equivalent to sum to the result
Hl−1 to Hl−1A. This would lead to Hl = Hl−1 + AHl−1, and we can
group the Hl−1 terms, since Hl−1I = Hl−1 – with I being the identity
matrix.
Great, but we’re not done reproducing the basic MPGNN I showed
you at the beginning of the chapter. The first thing we need to solve
is that, in my original MPGNN, the aggregation function was not
the sum, but the average. Why might we prefer the average over the
sum? Well, if you have a lot of layers, constantly summing features
will lead them to eventually blow up in scale. All values will diverge
to infinity. You might want to keep each Hl within the same scale.
You can actually see this problem happening in the example from
Figure 44.3, with the resulting embedding being much larger than the
original one.
You might think to solve this problem by using the adjacency
matrix, normalized by the degree – yet another thing you can do
with matrix multiplications: D−1A. However, sometimes a more

<!-- p.645 -->
message-passing & graph convolution
645
23 Thomas Kipf and Max Welling. Semi-
supervised classification with graph
convolutional networks. In ICLR, 2017
sophisticated approach can help you. For instance, the symmetric
normalization D−1/2AD−1/2 still produces a stochastic matrix, but
here you’re normalizing the values coming from your neighbors,
taking into account how many neighbors they themselves have23. So:
Hl = ˆD−1/2(I + A) ˆD−1/2Hl−1,
with ˆD = D + I, i.e the degree matrix which takes into account
the fact that you added self loops to A. Note that you don’t have to
always normalize: in fact, normalizing by the degree reduces the
number of structures you can distinguish (Section 44.2) because now
all of a sudden you can’t distinguish nodes with different degrees
any more.
We’re so close to reproduce the initial MPGNN, we are only miss-
ing one step: the final activation function in the update step. You
might want to apply any activation function σ to the result – see Sec-
tion 4.2 for some options. The reason is that matrix multiplications
can only allow you to learn linear functions – this is linear algebra,
after all! However, more often than not, you might want to learn non-
linear functions. An activation function such as ReLU or the sigmoid
can allow you to inject nonlinearity in the system. The result is:
Hl = σ

ˆD−1/2(I + A) ˆD−1/2Hl−1
.
This is a big pile of linear algebra already, but we can still de-
mystify it a bit with a graphical representation. That formula is
equivalent to the operation I depict in Figure 44.8.
3
4
5
6
7
1
2
(a)
5
4
3
2
1
7
6
(b)
Figure 44.8: (a) The original
network. (b) The network af-
ter the ˆD−1/2(I
+
A) ˆD−1/2
operation. The thickness of
an edge is proportional to the
weight it gets as a result of the
transformation.
Now we’re getting somewhere, but this somewhere still isn’t
very far. Up until this moment we have reproduced the MPGNN
framework. It is now time to really go deep.

<!-- p.646 -->
646
the atlas for the aspiring network scientist
From Message-Passing to Convolution
The key ingredient to really start with deep learning on graphs
looks innocuous. We just add another matrix multiplication to the
framework. We call this mysterious family of matrices W, and we
have a different Wl matrix for each layer l. So:
Hl = σ

ˆD−1/2(I + A) ˆD−1/2Hl−1Wl
.
This is starting to become a handful, isn’t it? Yet, it’s still matrix
multiplications all the way down. And we know what each piece
means, except W and what its role is, so let’s take it step by step.
Fundamentally, W does three things:
1. By multiplying it to the other matrices it weighs the results –
that’s why it’s called W, W for Weights.
2. It changes the dimensions of the embeddings, as we’re free to
decide one of its dimensions.
3. It allows to the neural network to learn in a supervised task.
In other words, W is the primary ingredient of the secret sauce
that allows to move from MPGNN to actual Graph Convolutional
Networks (GCNs). The first point is the least interesting: multiplying
W to any matrix will change the matrix, over- or under-weighting
parts of it – unless W is the identity matrix.
How do we achieve the second point? Well, W is a d × d′ matrix.
We’re multiplying it to a |V| × d matrix, so you know that you’re
going to end up with a |V| × d′ matrix in the end. Unless d = d′,
you will end up with a set of node features that is different than the
original set. Stripping away complexity that is not necessary to get
to the point, Figure 44.9 shows you how this dimensionality change
happens.
W1
W2
W3
H1
H2
H3
H0
Figure 44.9: The dimensionality
reduction that one can apply
to Hl by multiplying Hl−1 to
Wl. The length of the sides
of the rectangles are propor-
tional to the dimensions of their
matrices.

<!-- p.647 -->
message-passing & graph convolution
647
24 Seppo Linnainmaa. The representation
of the cumulative rounding error of an
algorithm as a Taylor expansion of the local
rounding errors. PhD thesis, Master’s
Thesis (in Finnish), Univ. Helsinki, 1970
25 David E Rumelhart, Geoffrey E
Hinton, and Ronald J Williams. Learning
representations by back-propagating
errors. nature, 323(6088):533–536, 1986
26 Herbert Robbins and Sutton Monro. A
stochastic approximation method. The
annals of mathematical statistics, pages
400–407, 1951
Each Wl must share one dimension with Hl and will determine
the shape of Hl+1. In most cases, you want d′ < d, for instance
because the original set was sparse and you want it to be denser.
Often, for the last layer, you want d′ = 1, so that you end up with a
single number per node, and use it to classify the nodes.
If these two things – weighting and dimensionality reduction
– were all that W does, you could still technically remain within
the bounds of MPGNNs. If we only have fixed weights, it is as if
our graph was weighted from the beginning. And as long as you
always keep d = d′, we still have our familiar MPGNN. But the
burning question you might have, and the one which will mark our
permanent departure to GCNs is: what’s actually inside W? We
know what H, A, I, and D contain. But W seems mysterious.
To understand W we need to unpack its third role in the GCN: to
allow the neural network to learn. In this scenario, we have some sort
of ground truth we want to predict, so we’re performing a supervised
learning task. Let’s assume that we have this ground truth in matrix
T – for simplicity assuming it is merely a |V| × 1 vector. Ideally, we
want the final embeddings Hl to also be |V| × 1, and to be identical to
T – plus/minus a constant multiplicative factor. If that’s the case, we
can perfectly predict the T values with Hl.
A MPGNN cannot do this because it doesn’t have W and so it
can’t learn. That is to say, with given starting node features H0,
you’re going to get the same Hl as output. It might be good to pre-
dict T, but switch T with T′ – a different ground truth, a different set
of new node features we want to predict – and the MPGNN won’t be
able to adapt to this new task. But a GCN can, because it has W. At
each layer l, a GCN can calculate how different Hl is to any arbitrary
T. This difference will be estimated using any loss function (Section
4.3) we think is appropriate.
Then the GCN can perform one trick, which is so powerful we
gave it a cool name: backpropagation24,25. The GCN can backprop-
agate the errors. Basically this means that, after each layer l has
computed the value of its loss function, it can call up layer l −1 and
tell it: “you dummy! Look what a bad job you did! Do it better so
that my loss function is lower!” And layer l −1, very embarrassed,
will get to work to minimize the loss function. How can it do it? By
changing the only thing it can change: Wl−1.
Backpropagation is a bit more complicated than this: it is a clever
way to figure out how the loss function is changing given the changes
in the parameters – in technical terms you call the landscape of
such changes “gradients” and you want to “descend” them, i.e. to
find the minimum value of the loss function. One way to do it is by
stochastic gradient descent26. However, you only care about these

<!-- p.648 -->
648
the atlas for the aspiring network scientist
27 Petar Velickovic, William Fedus,
William L Hamilton, Pietro Liò, Yoshua
Bengio, and R Devon Hjelm. Deep graph
infomax. ICLR (Poster), 2(3):4, 2019
details if you’re doing machine learning, so we skip some nitty-gritty
here. This is more or less the general picture you need as a network
scientist.
There might still be one last thing worrying you. Backpropagation
is cool, but it only tells you how to update W to go from a high to a
low loss. It doesn’t tell you how to initialize W. To initialize W you
need to apply the strategy I depict in Figure 44.10.
Figure 44.10: The initialization
algorithm for W in a graph
convolutional network.
That is to say: you can start with a random W and backpropaga-
tion will lead any random W to predict T with minimal loss27. Sure,
some people will tout the idea of pre-training, which is to do a train-
ing phase to get a great W before you actually run your GCN. But
that’s not necessarily going to help.
To give you an example of the flexibility of GCNs against MPGNNs
consider Figure 44.11. Here we assume the nodes are papers, connec-
tions are citations, and nodes have features connecting them to the
words in their abstracts. Our T here might be a binary matrix, telling
us whether a paper is about a specific subfield. This is a fairly clas-
sical test case of graph neural networks. And MPGNNs can do well
here, as the figure shows. Since papers citing each other also have
fairly similar abstracts, the messages will be able to detect this syn-
ergy between the network’s structure and the node embeddings.
Note how the GCN can produce 1D embeddings even if we started
with 2D ones, which here works fine because we only have two
classes to predict, so we can place the node in a spectrum. One dif-
ference is how much more confident the GCN is with respect to the
MPGNN: the scores are much closer to zero and to one, which means
the GCN is sure about the label assignment. Also, the GCN doesn’t
distinguish between nodes that are structurally equivalent, such as
nodes 4 and 6, even if they started with different embeddings.
But these are mere details: the MPGNN here worked equally as
well as the GCN. But suppose that the same network – same nodes,
same citations, same abstracts – now wants to predict a different T′:

<!-- p.649 -->
message-passing & graph convolution
649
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
4
5
6
7
1
2
[0.0005]
[0.0005]
[0.002]
[0.5]
[0.999]
[0.9994]
[0.9994]
Data
MPGNN
GCN
Figure 44.11: (Left) The initial
data: nodes are papers con-
nected by undirected edges
if the papers cite one another.
Each node starts with two at-
tributes. The node’s color tells
us the field of the paper it rep-
resents, with node 7 belonging
to both the red and the blue
class. (Right) The numbers next
to the node represent the node’s
embeddings obtained from the
last layer of the MPGNN and
GCN.
28 I’m begrudgingly crediting Sune
Lehmann for the best joke of the
chapter.
a binary vector telling us whether the paper was authored by Jure
Leskovec. A MPGNN is condemned to run the same process, and
would probably perform poorly – as Jure is an eclectic researcher. A
GCN, instead, can make its W into an efficient Leskovec-detector – a
“lesk2vec” if you may28 –, and spot him in no time.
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
4
5
6
7
1
2
[0.023]
[0.023]
[0.958]
[0.994]
[0.961]
[0.025]
[0.025]
Data
MPGNN
GCN
Figure 44.12: (Left) The same
network as Figure 44.11, how-
ever this time we want to
predict the node’s picture rather
than its color. (Right) The em-
beddings produced by the
MPGNN and the GCN.
Figure 44.12 shows you that there is no connection between the
MPGNN embeddings and whether the node is a Leskovec node,
while the GCN only gives high values to the Leskovec node and low
values to all other nodes – a radically different embedding even if
the starting point was exactly the same. Backpropagation lead it to
correctly modify W to adapt to this new T′.
As a final note, so far I talked about deep graph neural networks

<!-- p.650 -->
650
the atlas for the aspiring network scientist
29 Petar Veliˇckovi´c, William Fedus,
William L Hamilton, Pietro Liò, Yoshua
Bengio, and R Devon Hjelm. Deep graph
infomax. arXiv preprint arXiv:1809.10341,
2018
30 Franco Scarselli, Marco Gori,
Ah Chung Tsoi, Markus Hagenbuchner,
and Gabriele Monfardini. The graph
neural network model. IEEE Transactions
on Neural Networks, 20(1):61–80, 2008
31 James Atwood and Don Towsley.
Diffusion-convolutional neural net-
works. In NIPS, pages 1993–2001,
2016
32 Mathias Niepert, Mathias Ahmed,
and Konstantin Kutzkov. Learning
convolutional neural networks for
graphs. In ICML, pages 2014–2023, 2016
33 Joan Bruna, Wojciech Zaremba,
Arthur Szlam, and Yann Lecun. Spec-
tral networks and locally connected
networks on graphs. In ICLR, 2014
34 Renjie Liao, Zhizhen Zhao, Raquel Ur-
tasun, and Richard S Zemel. Lanczosnet:
Multi-scale deep graph convolutional
networks. arXiv preprint arXiv:1901.01484,
2019b
35 David Shuman, Sunil Narang, Pascal
Frossard, Antonio Ortega, and Pierre
Vandergheynst. The emerging field of
signal processing on graphs: Extending
high-dimensional data analysis to
networks and other irregular domains.
IEEE Signal Processing Magazine, 3(30):
83–98, 2013
for supervised tasks, where we have a ground truth we want to pre-
dict. This is not the only option. There are unsupervised approached
that can be driven by a maximization of mutual information between
local and global graph properties29.
44.4
Spectral Convolution
Before moving on to even more sophisticated methods, I want you
to consider a slight shift in perspective. If you look again at the most
recent pile of matrix multiplications that define a GCN, you’ll notice
that it is only dependent on A, the adjacency matrix:
Hl = σ

ˆD−1/2(I + A) ˆD−1/2Hl−1Wl
.
Even if Hl−1 aggregates information from potentially many steps
away, to determine the new embedding of node v we’re still operat-
ing exclusively on the information that reached the direct neighbors
of v. This is what we call a “spatial” approach30. This is powerful
and has many advantages. One of them is that the information to
determine the status of a node is essentially local: you don’t need to
know the entire topology of the graph to learn a specific node’s em-
bedding. There are many popular GCN methods that are spatial31,32.
This, by the way, solves the transductivity problems of shallow
learning we saw in Section 43.5. If you get a new node in your net-
work, you can determine its new embeddings by only running the
local part of the graph neural network.
However, spatial approaches are not the only game in town, just
like they weren’t when we dealt with shallow learning. In shallow
learning, random walk-based methods are also spatial, and I showed
you there are alternatives, namely by using a spectral approach.
In GCNs we can have a spectral approach as well33,34. If in the
spatial approach we learn the embedding of v only by looking at v’s
neighbors, in the spectral approach v’s updated embedding depends
on the entire graph as a whole.
This is because we see the embedding as a signal that is processed
by the entire graph. To make sense of this sentence you need to un-
derstand a few things about signal processing, the Fourier transform,
and its discrete version on graphs. This is a huge topic, very complex,
so I’m going to give you an extremely simplified and incomplete ver-
sion of what’s going on, and you’d do better reading more advanced
texts on the subject35.
Basically, the Fourier transform is a way to decompose any peri-
odic signal into a weighted sum of frequencies that make it up. If,
for any moment in time, you sum the value of each frequency with
