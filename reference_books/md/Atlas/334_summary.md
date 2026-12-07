# XI Graph Mining > Random Walk Embeddings > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 634-634. Cite as [Atlas/334_summary.md p.N].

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
