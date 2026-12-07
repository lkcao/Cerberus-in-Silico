# XI Graph Mining > Deep Graph Learning Models > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 665-667. Cite as [Atlas/350_exercises.md p.N].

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

<!-- p.666 -->
666
the atlas for the aspiring network scientist
2. Implement a simple transformer by repeating the attention oper-
ation from the previous exercise with the alternative weights in
the third, fourth, and fifth column of http://www.networkatlas.
eu/exercises/45/1/network.txt. Combine them with a final layer
averaging all the attention heads.
3. Implement a simple graph variational autoencoder. Learn the
embeddings with the transformer you just implemented on the
network from the previous exercise. Then calculate each node
embedding’s mean and standard deviation. Then generate ten ran-
dom embeddings with the same average and standard deviations.
4. Implement a basic continuous message-passing. Each node aver-
ages its own embedding with the average of its neighbors times a
factor k. Try k = 0.5, k = 1, and k = 1.33 with the network from the
previous exercises.

<!-- p.667 -->
Part XII
Holistic Network Analysis
