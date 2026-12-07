# X Communities > Bipartite Community Discovery > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 570-571. Cite as [Atlas/302_summary.md p.N].

<!-- p.570 -->
570
the atlas for the aspiring network scientist
4
5
2
1
7
3
6
8
9
1 0
7
9
8
1 1
1 2
5
4
2
3
6
1
(a)
(b)
(c)
Figure 39.7: (a) A bipartite net-
work. (b) Its adjacency matrix.
(c) A 2D spatial representation
of the circular nodes, using
their adjacencies to determine
the position. Node color is its
cluster, as identified by spatial
clustering (dashed line).
Communities are groups of nodes densely connected to each other and
sparsely connected to nodes outside the community.
The bipartite community discovery introduces another issue with
the standard definition of community based on density. On the one
hand, nodes of the same type cannot connect in a bipartite graph –
so they have density of zero –, but they can and will be part of the
same community. Figure 39.8 has many missing links, but it is still
a valid bipartite community. On the other hand, we are looking at a
community definition that is more based on neighborhood similarity
than on internal density. So again this criterion of internal density is
a bit flaky.
Figure 39.8: A possible bipartite
community.
39.5
Summary
1. In bipartite networks, nodes of the same type cannot connect to
each other. However, they could still be in the same community,
because they have lots of common neighbors. Thus we need to
adapt modularity and other community quality measures to take
this into account.
2. One way to perform bipartite community discovery is by project-
ing the bipartite network into unipartite form and then perform
community discovery there. However, the resulting network will
be too dense and we will lose information in the projection.
3. We can adapt clique percolation by percolating bi-cliques. We
can perform random walks by making them perform two steps

<!-- p.571 -->
bipartite community discovery
571
at a time. We can also adapt label propagation by performing it
asynchronously and refining its results.
4. We can also redefine the local clustering coefficient, so that it is
based not on the number of triangles around a node (which cannot
exist in a bipartite network), but on the number of its surrounding
squares.
5. Alternatively, one could simply infer node similarity measures
by looking at their neighbors, or perform simple data clustering.
However, all these strategies show how our classical definition of
communities in networks cannot really capture the bipartite case.
39.6
Exercises
1. The network at http://www.networkatlas.eu/exercises/39/
1/data.txt is bipartite. Project it into unipartite and find five
communities with the Girvan-Newman edge betweenness al-
gorithm (repeat for both node types, so you find a total of ten
communities). What is the NMI with the partition proposed at
http://www.networkatlas.eu/exercises/39/1/nodes.txt?
2. Now perform asynchronous label propagation directly on the
bipartite structure. Calculate the NMI with the ground truth. Since
asynchronous label propagation is randomized, take the average of
ten runs. Do you get a higher NMI?
3. Consider the bi-adjacency matrix as a data table and perform
bi-clustering on it, using any bi-clustering algorithm provided in
the scikit-learn library. Do you get a higher NMI than in the
previous two cases?
