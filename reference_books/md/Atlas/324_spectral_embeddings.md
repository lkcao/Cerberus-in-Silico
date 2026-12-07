# XI Graph Mining > Shallow Graph Learning > Spectral Embeddings

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 613-615. Cite as [Atlas/324_spectral_embeddings.md p.N].

<!-- p.613 -->
shallow graph learning
613
Figure 42.8: A way of thinking
about image convolution as a
graph neural network problem.
Each square in the grid repre-
sents a pixel. Each pixel can be
though of as a node connected
to its adjacent pixels.
We now take a look at specialized ways to build graph embed-
dings. I decided to focus on two main families of approaches. Here
we focus on spectral embeddings. Then, in the next chapter, we’ll see
a random walk embeddings, which has proven to be a popular and
powerful way of building embeddings.
42.3
Spectral Embeddings
This is the oldest category of graph embeddings techniques. The
objective of the researchers working in this early definition of the
problem was simple dimensionality reduction. In other words, they
were mainly interested in having small vectors representing the
topology around a node without having to look at the entirety of its
neighborhood – that is to say, its adjacency vector. In practice, they
were trying to have some sort of network-aware Principal Component
Analysis (Section 5.6).
Let’s repeat the general idea of embedding nodes: if nodes u
and v are connected to each other by a strong link Auv, then their
embeddings Zu and Zv should be similar. In spectral embeddings
you want to find a good loss function that approximates well your
objective which can be optimized by solving an eigenvector problem.
In practice, you want to find the right matrix representation of your
graph corresponding to that specific loss function.
These matrix representations are sometimes transformations of A,
but most often of the Laplacian L. Let’s look at a simple example to
warm up. Figure 42.9(a) shows a graph. Here, I choose to transform
A into D−1/2AD−1/2 – see Figure 42.9(b)). The first step to get the
embedding is to calculate the Single Value Decomposition (SVD) of
that transformed matrix – see Section 5.6.
Remember that SVD produces three outputs – the singular values
and two matrices with the singular vectors. For now, I only show you
the singular values in Figure 42.9(c), which give you an idea of the

<!-- p.614 -->
614
the atlas for the aspiring network scientist
(a)
(b)
 0
 0.2
 0.4
 0.6
 0.8
 1
 1.2
 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14
Singular Value
Rank
(c)
Figure 42.9: (a) A graph. (b) Its
D−1/2AD−1/2 matrix. (c) The
singular values of (b), sorted on
the x axis in descending order.
explanatory power of a given singular vector. You can see that, to
describe D−1/2AD−1/2 the first two single vectors are more powerful
than the rest. This is equivalent in saying that you can represent each
node with a 2D embedding, composed by the values corresponding
to that node in the first two single vectors.
Figure 42.10 shows you how those 2D embeddings look like, high-
lighting the difference between nodes in one community and the
ones in the other. In practice, if you decided you want 2D embed-
dings, you can take the first two singular values and those will make
your Z embedding matrix.
Figure 42.10: On the right you
have the two singular vectors
corresponding to the top two
singular values. Each node
corresponds to a row in this
matrix.
This could be familiar to you, it is practically equivalent to solving
min-cut by using the eigenvectors of the Laplacian – something we
saw all the way back in Section 11.5. So that’s why L is a popular
solution here. But building spectral embeddings is more general
than just finding the mincut solution. A community structure is
not necessary to create spectral embeddings. You can do that with
arbitrary networks, provided you have a good loss function. Different
loss functions will lead to slightly different transformations of L
before its decomposition. As far as I can tell, this is the main thing
differentiating spectral embedding approaches.
Let’s take a look at a couple of examples. There are other ap-

<!-- p.615 -->
shallow graph learning
615
10 Xiaotong Zhang, Han Liu, Xiao-Ming
Wu, Xianchao Zhang, and Xinyue
Liu. Spectral embedding network for
attributed graph clustering. Neural
Networks, 142:388–396, 2021
11 Sam T Roweis and Lawrence K Saul.
Nonlinear dimensionality reduction by
locally linear embedding. Science, 290
(5500):2323–2326, 2000
12 Mikhail Belkin and Partha Niyogi.
Laplacian eigenmaps and spectral tech-
niques for embedding and clustering. In
Advances in neural information processing
systems, pages 585–591, 2002
proaches, most notably ways to include node attributes in the con-
struction of the embedding10. But, once you got a few basic examples
laid down, you’re equipped to think about spectral embeddings
techniques in general.
Locally Linear Embedding
In Locally Linear Embedding11, assume that you have your Z embed-
dings. Then, the loss function you want to minimize is:
∑
u
Zu −∑
v
ZvAuv

2
.
Here, the straight bars mean that we are taking the length of
the vector Zu −∑
v ZvAuv and then we square it. In practice, your
loss is the difference between Zu and Zv, weighted by how strongly
they are connected in the graph (Auv). If u and v are connected by
a high Auv link strength, we better have a low Zu −Zv difference
to cancel it out! It turns out that finding Z, the matrix containing
the embeddings Z for all our nodes can be solved as an eigenvector
problem. Specifically, you can take the smallest eigenvectors of the
matrix (I −A)T(I −A) – but discarding the actual smallest one –,
with I being the identity matrix.
Laplacian Eigenmaps
Laplacian Eigenmaps12 change the loss function, which means the
objective is still the eigenvector decomposition of a matrix, but the
matrix itself is built differently. In this case, the loss function is:
1
2 ∑
u
|Zu −Zv|2 Auv,
which gives more weight to the Zu −Zv difference than before –
because it squares it before multiplying it with the Auv link strength.
Also in this case you can solve the problem by taking the smallest
eigenvector of the normalized Laplacian D−1/2LD−1/2, with D being
the degree diagonal matrix of the graph G.
42.4
Pooling
You might have noticed that so far I have exclusively talked about
generating node embeddings. However, in many cases, you don’t
want to have node embeddings. Maybe you want to have edge em-
beddings to do link prediction – trying to figure out if there is a key
function distinguishing the embedding of edges that exists from
