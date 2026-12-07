# XI Graph Mining > Message-Passing & Graph Convolution > Spectral Convolution

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 650-652. Cite as [Atlas/340_spectral_convolution.md p.N].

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

<!-- p.651 -->
message-passing & graph convolution
651
=
+
a * 
b * 
Figure 44.13: The Fourier trans-
form. The original signal in red
can be thought as the weighted
sum of frequencies (in blue and
green).
36 Michaël Defferrard, Xavier Bresson,
and Pierre Vandergheynst. Convolu-
tional neural networks on graphs with
fast localized spectral filtering. In NIPS,
pages 3844–3852, 2016
37 Ron Levie, Federico Monti, Xavier
Bresson, and Michael M Bronstein.
Cayleynets: Graph convolutional neural
networks with complex rational spectral
filters. IEEE Transactions on Signal
Processing, 67(1):97–109, 2018
38 Filippo Maria Bianchi, Daniele
Grattarola, Lorenzo Livi, and Cesare
Alippi. Graph neural networks with
convolutional arma filters. IEEE
transactions on pattern analysis and
machine intelligence, 44(7):3496–3507,
2021
the weight you learned by the Fourier transform, you’ll get the exact
value of the signal. Figure 44.13 shows you how to think about this
visually.
In the graph Fourier transform, you want to do the same, but
your signal is Hl−1. How to do it? Well, one key part of the regular
Fourier transform is to calculate the difference between the value of
the signal at a point and the values of the signal in the neighboring
points. This is done with the Laplace operator and you should have
alarm bells ringing in your head right now. The Laplacian does
exactly the same thing on a graph: the −1 entry for each edge gives
you exactly the difference of a node with its neighbor.
The way to use L in the graph Fourier transform is to exploit the
following equivalence: L = ΦΛΦ−1 – this is the eigendecomposi-
tion we saw in Section 5.6. What are Φ and Λ? Λ is L’s eigenvalue
diagonal matrix:
Λ =




λ0
. . .
0
0
...
0
0
. . .
λn




where 0 = λ0 < λ1 ≤λ2 ≤· · · ≤λ|V|−1 are the eigenvalues of L
sorted in increasing order (as usual, we assume G is connected). Φ
is the matrix of L’s eigenvectors, in the same order as Λ. We do this
because in this way we have established that the “frequencies” we
were talking about in the normal Fourier case are the eigenvalues
of L. As a consequence, we can reconstruct any signal on G as the
weighted sum of the eigenvalues of L, as Figure 44.14 depicts.
This means that you can use Φ as a convolution operator instead
of A, and Φ will give you information about how the entire graph
at once processes a single node v’s embeddings. The obvious down-
side here is that calculating Φ is computationally expensive. So it
is no surprise that people have worked on ways to perform this up-
date locally36. Then there are ways to render this approach more
sophisticated and expressive37,38.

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
