# V Synthetic Graph Models > Understanding Network Properties > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 256-257. Cite as [Atlas/137_summary.md p.N].

<!-- p.256 -->
256
the atlas for the aspiring network scientist
18 Petter Holme and Beom Jun Kim.
Growing scale-free networks with
tunable clustering. Physical review E, 65
(2):026107, 2002
You could set the parameter m > 1 to add two or more edges per
new node, but that helps only to a certain point: it’s not so likely
to strike two already connected nodes thus creating a triangle. The
preferential attachment model has a higher clustering than a random
Gn,p one, but not by much. It is still a far cry from the clustering
levels you see in real world networks. Moreover, this is only true for
m > 1. In that case, you add more than one edge per newcomer node,
which means you end up losing the head of your distribution. The
network will not contain a single node with degree equal to one.
Thus the clustering in these cumulative advantage models is much
lower than real world networks, and there are no communities –
because everything connects to hubs which make up a single core.
There are some extensions of the model which try to include clus-
tering18. At every step of this model you have a choice. You either
add a node with its links, or you just add links between existing
nodes without adding a new one. The probability of taking that step
regulates the clustering coefficient of the network.
However, triangles close randomly, thus we have no communities
just like in the small world model. If we want to look at models
which generate more realistic network data, we have to look at the
ones I discuss in the next chapter.
17.4
Summary
1. To explain the high clustering and small diameter in real world
networks we could use the small world model by Watts and Stro-
gatz. In it, we place nodes on a regular distance in a low dimen-
sional space and connect them to k of their neighbors, ensuring
high clustering. We then create few shortcuts connecting pairs of
nodes at random with probability p, ensuring a small diameter.
2. The small world model has no communities, which you could
generate with a caveman graph: a ring of cliques. However, the
caveman graph has a long diameter.
3. To explain power law degree distributions you could use a prefer-
ential attachment model. In it, you grow the network one node at
a time. Each node brings m random connections. The probability
of connecting to a node u already present in the graph is propor-
tional to u’s degree. This model has low diameter, but also low
clustering.
4. Alternative models recreating power law degree distributions are
the link selection and the copying models.

<!-- p.257 -->
understanding network properties
257
5. Another unrealistic effect of the preferential attachment model is
the correlation between a node’s age (how long ago we added it
to the network) and its degree. Such correlation might not exist in
real world networks.
17.5
Exercises
1. Generate a connected caveman graph with 10 cliques, each with
10 nodes. Generate a small world graph with 100 nodes, each
connected to 8 of their neighbors. Add shortcuts for each edge
with probability of .05. The two graphs have approximately the
same number of edges. Compare their clustering coefficients and
their average path lengths.
2. Generate a preferential attachment network with 2, 000 nodes and
average degree of 2. Estimate its degree distribution exponent
(you can use either the powerlaw package, or do a simple log-log
regression of the CCDF).
3. Implement the link selection model to grow the graph in http:
//www.networkatlas.eu/exercises/17/3/data.txt to 2, 000 nodes
(for each incoming node, copy 2 edges already present in the net-
work). Compare the number of edges and the degree distribution
exponent with a preferential attachment network with 2, 000 nodes
and average degree of 2.
4. Implement the copying model to grow the graph in http://www.
networkatlas.eu/exercises/17/4/data.txt to 2, 000 nodes (for
each incoming node, copy one edge from 2 nodes already present
in the network). Compare the number of edges and the degree
distribution exponent with networks generated with the strategies
from the previous two questions.
