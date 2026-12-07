# III Simple Properties > Random Walks > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 177-179. Cite as [Atlas/090_exercises.md p.N].

<!-- p.177 -->
random walks
177
longer time. Moreover, you can use the sign to know on which side
of the cut you are, because the nodes will first tend to converge to the
value of their own community, which is the opposite of the value in
the other community.
11.7
Summary
1. Raising the stochastic adjacency matrix to high powers will make
it converge to the stationary distribution, which is the probability
of ending in a node in the network after an infinite length random
walk. This is also the leading left eigenvector, or the normalized
degree.
2. A non-backtracking matrix is a matrix describing a non-backtracking
random walk, with a row/column per edge telling you whether
you can move from one edge to another. It has zero on its main
diagonal.
3. The hitting time is the number of expected steps you need to take
in a random walk to reach one node starting from another. It is
related to a special eigenvector decomposition of the adjacency
matrix.
4. The commute time of u and v is the hitting time from u to v plus
the hitting time from v to u. It is related to the effective resistance,
which can be calculated by inverting the Laplacian. The effective
resistance is a proper metric on a graph, less affected by random
edge fluctuations than the shortest path distance.
5. The normalized cut problem aims to find the way to partition
the network in n balanced parts such that we “cut” the minimum
number of edges (the ones flowing from one group to another).
You can approximate the solution by looking at the n −1 smallest
eigenvectors of the Laplacian (skipping the first).
6. This is because the eigenvectors of the Laplacian tell you when
a node will reach a consensus, and to which intermediate value
it will converge before doing so. Nodes on the same side of a cut
will converge to the same intermediate value.
11.8
Exercises
1. Calculate the stationary distribution of the network at http://
www.networkatlas.eu/exercises/11/1/data.txt in three ways: by
raising the stochastic adjacency to a high power, by looking at the
leading left eigenvector, and by normalizing the degree. Verify that
they are all equivalent.

<!-- p.178 -->
178
the atlas for the aspiring network scientist
2. Calculate the non-backtracking matrix of the network used for the
previous question. (The network is undirected)
3. Calculate the hitting time matrix of the network at http://www.
networkatlas.eu/exercises/11/3/data.txt. Note: for various
reasons, a naive implementation in python using numpy and scipy
might lead to the wrong result. I would advise to try and do this
in Octave (or Matlab).
4. Calculate the effective resistance matrix of the network at http:
//www.networkatlas.eu/exercises/11/3/data.txt and prove it is
equal to the commute time divided by 2|E|. Note: differently from
above, the effective resistance matrix can be calculated in python
without an issue. But the second part of the exercise might fail if
not done in Octave (or Matlab).
5. Draw the spectral plot of the network at http://www.networkatlas.
eu/exercises/11/5/data.txt, showing the relationship between
the second and third eigenvectors of its Laplacian. Can you find
clusters?

<!-- p.179 -->
12
Density
12.1
Density & Real Networks
In Chapter 9, we saw that there is a quick way to get a sense of how
well connected the nodes of your network are. You can calculate
their average degree, that is to say the average number of edges
each node uses to connect to its neighbors. However, in the same
chapter, we also saw that the degree distribution is usually extremely
broad, which makes the average degree an incomplete information.
Moreover, depending on the size of your network, the same value of
average degree could mean different things. A network with three
nodes and average degree equal to two is fully connected. A network
with the same average degree, but ten thousand nodes is quite sparse.
See Figure 12.1 for a graphical example.
(a)
(b)
Figure 12.1: (a) A network with
three nodes and average degree
equal to two. (b) A network
with around 650 nodes and
average degree equal to two.
To quantify the difference between the two cases, network scien-
tists defined the concept of network density. Informally, this is the
probability that a random node pair is connected. Or, the number of
edges in a network over the total possible number of edges that can
exist given the number of nodes. We can estimate this latter quantity
