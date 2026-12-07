# III Simple Properties > Random Walks > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 177-177. Cite as [Atlas/089_summary.md p.N].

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
