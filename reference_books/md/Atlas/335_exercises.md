# XI Graph Mining > Random Walk Embeddings > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 634-636. Cite as [Atlas/335_exercises.md p.N].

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

<!-- p.635 -->
random walk embeddings
635
2. Use the Word2Vec embeddings reduced to 2D with tSNE you
found in the previous exercise to find 4 clusters in the data using
any clustering algorithm (if kMeans, set k = 4, otherwise you can
use DBSCAN and find the eps parameter giving you 4 clusters).
What is the NMI (use the sklearn function to calculate it) of
the clusters with the ground truth you can find at http://www.
networkatlas.eu/exercises/43/1/nodes.txt?
3. Compare the NMI score from the previous exercise to the one
you would get from a classical community discovery like label
propagation. Note: both methods are randomized, so you could
perform them multiple times and see the distributions of their
NMIs.
4. Use the Word2Vec embeddings reduced to 2D with tSNE you
found in the previous exercise as a link prediction score (if Zu and
Zv are node embeddings, then the score for edge u, v is ZT
u Zv).
Draw the ROC curve of your predictions, assuming that the true
new edges are the ones you can find in http://www.networkatlas.
eu/exercises/43/4/newedges.txt.
5. Is the AUC you get from the previous question better or worse
than the one you’d get from a classical link prediction like Jaccard,
Resource Allocation, Preferential Attachment, or Adamic-Adar?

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
