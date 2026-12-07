# XI Graph Mining > Random Walk Embeddings > Limitations

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 632-634. Cite as [Atlas/333_limitations.md p.N].

<!-- p.632 -->
632
the atlas for the aspiring network scientist
27 Namyong Park, Andrey Kan,
Xin Luna Dong, Tong Zhao, and
Christos Faloutsos. Estimating node
importance in knowledge graphs using
graph neural networks. In Proceedings
of the 25th ACM SIGKDD International
Conference on Knowledge Discovery &
Data Mining, pages 596–606, 2019
28 Elias Khalil, Hanjun Dai, Yuyu Zhang,
Bistra Dilkina, and Le Song. Learning
combinatorial optimization algorithms
over graphs. In Advances in Neural
Information Processing Systems, pages
6348–6358, 2017
29 Mark Heimann, Haoming Shen,
Tara Safavi, and Danai Koutra. Regal:
Representation learning-based graph
alignment. In Proceedings of the 27th
ACM International Conference on Informa-
tion and Knowledge Management, pages
117–126, 2018
30 Zhouhan Lin, Minwei Feng, Cicero
Nogueira dos Santos, Mo Yu, Bing
Xiang, Bowen Zhou, and Yoshua
Bengio. A structured self-attentive
sentence embedding. arXiv preprint
arXiv:1703.03130, 2017
31 Sijie Yan, Yuanjun Xiong, and Dahua
Lin. Spatial temporal graph convo-
lutional networks for skeleton-based
action recognition. In Thirty-Second
AAAI Conference on Artificial Intelligence,
2018
32 Marinka Zitnik, Monica Agrawal, and
Jure Leskovec. Modeling polypharmacy
side effects with graph convolutional
networks. Bioinformatics, 34(13):i457–i466,
2018
nodes have very similar embeddings, we could just collapse them
into the same node. The benefit would be to have a smaller structure
to analyze – less memory and time consumption for your algorithm
– while still preserving the general properties of the network as a
whole.
One common way is to do the following. First, take your graph
and calculate its node embeddings. These, as we saw, are spatial
representations in d dimensions. Then, calculate the pairwise dis-
tance between all these points. You can use the Euclidean distance
or whatever floats your boat. At this point, you can establish a cer-
tain distance k. Nodes that are closer than k get connected together,
otherwise they remain disconnected. This is a graph reconstructed
from the embeddings. You can compare the reconstructed graph with
the original one. The more similar they are, the better the embedding
worked. Figure 43.10 shows an example of this procedure.
You can consider closer points as the same node and summarize
your graph this way. For instance, nodes 7, 8, 9 have the same embed-
ding and thus they could be considered to be the same node, just like
nodes 1, 2, 3.
Other classical applications of graph embeddings are node rank-
ing27, solving classical combinatorial problems like the traveling
salesman problem28, and network alignment29, the problem of fig-
uring out which nodes from two distinct networks might refer to
the same real world entity. This is still limited to the realm of net-
work analysis for network analysis’ sake, but we know we can use
networks – and, therefore, graph embeddings – to solve many more
problems. Some include natural language processing30, computer
vision31, and bioinformatics32, to cite a few pointers.
43.5
Limitations
The classical node embeddings approaches had a lot of issues: they
didn’t capture structural similarity, they ignored node and edge
attributes, etc. These issues were fixed with various new methods,
3
7
8
5
9
2
4
6
1
(a)
7,8,9
6
5
4
1,2,3
(b)
5
6
2
8
9
3
7
4
1
(c)
Figure 43.10: (a) An example
graph. (b) One of the possible
embeddings of (a). The dashed
circles encapsulate the radius
inside which we consider the
nodes as connected together.
(c) The version of graph (a)
reconstructed through its two
dimensional embedding.

<!-- p.633 -->
random walk embeddings
633
33 Jundong Li, Harsh Dani, Xia Hu,
Jiliang Tang, Yi Chang, and Huan Liu.
Attributed network embedding for
learning in a dynamic environment.
In Proceedings of the 2017 ACM on
Conference on Information and Knowledge
Management, pages 387–396, 2017a
which we have explored in the past two chapters. There remains
one fundamental issue with the majority of the most popular node
embedding approaches. Throwing some jargon at you, the issue is
that these methods are not inductive, but transductive. What does
that mean?
Figure 43.11 shows an example. Here we’re in a fairly classical
scenario, where we try to train our algorithm by dividing nodes
into a training set Vt and a validation set Vv, to figure out whether
we’re overfitting. If you remember Section 4.1, these two sets are
disjoint: all nodes in the validation set are not part of the training set,
or Vt ∩Vv = ∅. How does that affect your node embeddings?
1
2
3
4
5
6
Training Set
Validation Set
Data
Training Phase
Validation Phase
1
2
3
4
5
6
Embeddings
Embeddings
Figure 43.11: The original net-
work is divided in training
nodes (in blue) and validation
nodes (in green). We create the
embedding (grey outline) using
only the training nodes and
their connections.
If you’re using a spectral approach, you can only calculate the
eigenvectors on the matrix including only the nodes in the training
set. This means Z is a Vt × d matrix. In the Figure 43.11, we have eight
dimensional embeddings, so Z is 4 × 8. Here you have no embeddings
for the nodes in the validation set!
You might be tempted to perform validation on the full network.
But adding the nodes from the validation set means recalculating
all the embeddings, even those of the nodes in the training set –
meaning you just trained on embeddings that are different than the
ones you use in the validation. Oops. The same holds for random
walk embeddings: the presence/absence of new nodes will change
the random walk content, by making some node pairs all of a sudden
much more (or less) likely to appear together in a random walk.
This issue is not limited to the mere practicality of making training
and validation sets, though. This limitation also makes it technically
hard to deal with a network that evolves over time. Every time
some nodes/edge can come in – or out – of your structure, all your
embeddings will change and need to be recalculated from scratch.
There are ways to go around this issue33, but in most cases we’ll need
to dive into different techniques designed specifically for dynamic

<!-- p.634 -->
634
the atlas for the aspiring network scientist
34 Seyed Mehran Kazemi, Rishab Goel,
Kshitij Jain, Ivan Kobyzev, Akshay
Sethi, Peter Forsyth, and Pascal Poupart.
Representation learning for dynamic
graphs: A survey. Journal of Machine
Learning Research, 21(70):1–73, 2020
35 Meng Liu, Yue Liu, Ke Liang, Wenx-
uan Tu, Siwei Wang, Sihang Zhou, and
Xinwang Liu. Deep temporal graph
clustering. ICLR, 2024
graphs34,35, or to solve a specific subproblem.
In the next chapter we’ll see how deep learning can give us more
natural inductive methods that do not suffer from this issue.
43.6
Summary
1. The basic idea of random walk embeddings is to perform many
random walks on a network and to minimize the loss function de-
scribing those random walks. Two nodes have similar embeddings
if they co-appear often in the same random walk.
2. You can get different and meaningful embeddings by modifying
the random walk strategy. You can have high order random walks
exploring the graph either in depth or in width, you can collapse
the network in various ways to explore structural similarities, and
more.
3. With heterogeneous graphs your strategy needs to take into
account that nodes and edges of different types might require
special rules to be traversed.
4. Knowledge graphs are a special case of heterogeneous networks:
they express relations between real world concepts. In this sce-
nario, embeddings can help us to uncover previously unknown
meanings – i.e. groups of nodes in the knowledge graph.
5. Node embeddings can be applied to many problems we saw in
the book: community discovery, link prediction, and more. Visual-
ization is another natural one: by building 2D embeddings we can
interpret them as spatial coordinates to display our network.
6. Many common node embedding methods can only build and use
embeddings for nodes that are already present in the graph. If you
add new nodes – because of a temporal graph or a train-validation
split – you need to recompute all embeddings from scratch.
43.7
Exercises
1. Perform 10, 000 random walks of length 6 in the network at
http://www.networkatlas.eu/exercises/43/1/data.txt. Build
embeddings with d = 32 using Word2Vec (I suggest using the
gensim implementation). Reduce them to two dimensions using
sklearn.manifold.TSNE. Visualize the network by using the 2D
embeddings as spatial coordinates. Use http://www.networkatlas.
eu/exercises/43/1/nodes.txt to determine the node colors.
