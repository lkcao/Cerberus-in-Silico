# XI Graph Mining > Message-Passing & Graph Convolution > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 652-653. Cite as [Atlas/341_summary.md p.N].

<!-- p.652 -->
652
the atlas for the aspiring network scientist
=
+
a*
b*
Figure 44.14: The Fourier trans-
form. The original signal (top)
in red can be thought as the
weighted sum of eigenvectors
of the Laplacian (bottom).
44.5
Summary
1. Deep learning on graphs uses the message-passing graph neural
network (MPGNN) framework: each node aggregates messages
from its neighbors’ features and uses them to update its own
features. One can repeat this aggregation-update operation many
times, each of which being a layer in the MPGNN.
2. Limitations of this approach come from the fact that there are
structures MPGNNs aren’t able to distinguish, that piling up
too many layers will usually result in all nodes having the same
embeddings, and that messages from peripheral nodes are usually
lost.
3. A MPGNN can be described as a series of matrix operations in
linear algebra, for instance: Hl = σ

ˆD−1/2(I + A) ˆD−1/2Hl−1
,
which means to add self loops, normalize edge weights, then pass
messages through edges, and update with a non-linear σ function
such as ReLU.
4. In graph convolutional networks (GCNs), you add another matrix
family Wl to the multiplication. Wl can weight how much a node’s
embedding depends on each of its neighbors, and it can reduce the
dimensions of your embeddings.
5. Wl can also allow you to predict specific node features you’re
interested in. At the beginning, Wl is random, but training it via
backpropagation can lead to find the Wl that minimizes your loss
with any prediction target you might have.
6. One can go from a spatial approach with A to a spectral approach
with Φ – the matrix of eigenvectors of the Laplacian – performing
a graph Fourier transform, processing each embedding via the
entire graph rather than only the immediate neighborhood.

<!-- p.653 -->
message-passing & graph convolution
653
44.6
Exercises
1. Implement the MPGNN described in Section 44.1. You need to
define an “aggregate” function which takes a list of nodes and
their embeddings and returns the element-wise mean of those
embeddings. You need to define an “update” function which takes
two vectors, sums them, and return their softmax. Finally, you
need a message-passing function which loops over all nodes of the
network, applies aggregate to its neighbors, and applies update
with the result of the aggregation and the node’s embedding. Run
a single layer of it on the network at http://www.networkatlas.
eu/exercises/44/1/network.txt, with node features at http:
//www.networkatlas.eu/exercises/44/1/features.txt. Do you
get the same results as Figure 44.1?
2. Run the MPGNN you designed in the previous exercise. Make
a scatter plot of the node embeddings using the two dimensions
as x and y coordinates at the first, fifth, tenth, and twentieth layer.
What do you observe?
3. Implement a MPGNN as a series of matrix operations, imple-
menting Hl = σ

ˆD−1/2(I + A) ˆD−1/2Hl−1
, with σ being
softmax. Apply it to the network at http://www.networkatlas.
eu/exercises/44/3/network.txt, with node features at http:
//www.networkatlas.eu/exercises/44/3/features.txt. Compare
its running time with the MPGNN you implemented in the first ex-
ercise, running each for 20 layers and making several runs noting
down the average running time.
