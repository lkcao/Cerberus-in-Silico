# X Communities > Bipartite Community Discovery > Direct Bipartite Module Detection

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 563-568. Cite as [Atlas/300_direct_bipartite_module_detection.md p.N].

<!-- p.563 -->
bipartite community discovery
563
6 David Melamed. Community struc-
tures in bipartite networks: A dual-
projection approach. PloS one, 9(5):
e97823, 2014
bipartite networks into its two unipartite versions and then you
analyze them at the same time with specialized techniques. This dual
projection approach has been applied to community discovery6, with
encouraging results.
Figure 39.1: Examples showing
different bi-structures project-
ing to the same uni-structures.
Both a 1,4-clique (top) and six
1,2-cliques (bottom) project into
a 4-clique.
There is an additional, more subtle, issue with this strategy.
There are a number of different structures in bipartite networks
that projects into the same unipartite graphs. This means that a
proper bipartite community discovery algorithm and its hypothetical
unipartite version will return different results, even if someone runs
the mirror algorithm on the projection of the bipartite graph. Figure
39.1 shows two different bipartite networks that project to the same
result. As the figure shows, projecting always means losing informa-
tion. If we were to perform such projection we wouldn’t be able to
distinguish between the two cases Figure 39.1 shows, while a proper
bipartite community detection algorithm could.
39.3
Direct Bipartite Module Detection
Bi-Clique Percolation
The solution is to perform the community discovery directly on the
bipartite structure. Here, we use the concept of bi-clique we saw
earlier. Remember that a clique is a set of nodes in which all possible
edges are present. A bi-clique is the same thing, considering that
some edges in a bipartite network are not possible. For instance, a
5-clique in a unipartite network is a graph with five nodes and ten
edges. In a bipartite network, a 2,3-clique has two nodes of type 1,
three nodes of type 2, and all nodes of type 1 are connected to nodes

<!-- p.564 -->
564
the atlas for the aspiring network scientist
Two 1,3-cliques
sharing a 0,2-clique
Two 2,2-cliques
sharing a 1,1-clique
Two 2, -cliques
sharing a 0,1-clique
4
Figure 39.2: Examples of bi-
clique percolation. The top two
examples will lead to percola-
tion because they satisfy the
n −1,m −1 constraint. The last
example on the bottom does
not.
7 Masoumeh Kheirkhahzadeh, Andrea
Lancichinetti, and Martin Rosvall.
Efficient community detection of
network flows for varying markov
times and bipartite networks. Physical
Review E, 93(3):032309, 2016
8 Taher Alzahrani, Kathy J Horadam,
and Serdar Boztas. Community
detection in bipartite networks using
random walks. In Complex Networks V,
pages 157–165. Springer, 2014
of type 2 – six edges in total. This is the starting point of bipartite
community discovery.
Bi-clique percolation works in the same way as the unipartite
k-clique percolation algorithm – described in Section 38.3 –, with
the added headache of having two numbers of nodes to keep track,
because now it’s a biclique. Communities are n,m-cliques (again, n
and m are parameters) and they get merged if they share an (n −
1)(m −1)-clique. Figure 39.2 shows some examples of bi-clique
percolation. Note that any combination of n nodes of the same type
can be a 0,n-clique, thus allowing percolation.
The bi-clique percolation algorithm inherits from its predecessor
the ability of returning overlapping communities. Thus in this case
we get not only bipartite communities, but these communities can
also share nodes.
Adapting Classical Approaches
As we already got used to see, many of the classical approaches to
community discovery can be adapted to take into account complica-
tions in the network structure. Bipartite community discovery is no
exception. So let’s see what we can do to transform random walks,
label propagation, and stochastic blockmodels to the bipartite case.
There are a couple of ways to exploit random walks and find
bipartite communities7,8. We already considered one: simply project
the network as unipartite and perform the random walks normally.
The issue is that the abundance of links will lower the power of
random walkers, because the network will be too dense and the

<!-- p.565 -->
bipartite community discovery
565
9 Lovro Šubelj and Marko Bajec. Robust
network community detection using
balanced propagation. The European
Physical Journal B, 81(3):353–362, 2011
10 Xin Liu and Tsuyoshi Murata. Com-
munity detection in large-scale bipartite
networks. Transactions of the Japanese
Society for Artificial Intelligence, 25(1):
16–24, 2010
boundaries between communities will be difficult to find. That is
why you might also want to perform network backboning (Chapter
27).
Alternatively, you could perform high-order random walks. We
saw in Chapter 34 that we can add a parameter to a random walker,
telling it how much time it passes between one step and another.
You can effectively model 2-steps random walks this way, which will
allow you to find the communities for nodes of one type – and then
of the other type, by repeating the process with a different starting
point.
6
2
4
1
5
3
(a)
1
3
2
4
5
6
(b)
Figure 39.3: (a) Communities
from a synchronous label prop-
agation at an hypothetical time
t (the node color is the commu-
nity label). Each node of circle
type has a blue label majority
in its neighborhood, and each
triangle has a red majority. (b)
At time t + 1 the labels oscillate
according to the label majority
at time t. The system will oscil-
late forever between (a) and (b)
without converging.
Classical label percolation community discovery can be tricky. The
first reason is that synchronous label percolation has one problem
known as a label oscillation. Figure 39.3 provides an example. After a
few iterations, it might be that a community of nodes has a majority
label on one side and a different majority label on the other side. The
algorithm will be then stuck oscillating the labels at each time step.
In such a scenario, it will never converge9.
One could solve the issue in various ways. First, one could simply
use asynchronous updating. However, traditional asynchronous up-
dating will update nodes in a random order. This might impact the
stability of the resulting partition, because the order in which nodes
are updated matters. Two subsequent runs of the algorithm could
yield very different results. Moreover, it might impact convergence
time, because there are many node orders which will still result in
label oscillation. The most sure way to prevent label oscillation is to
update first all nodes of one type and then all nodes of the other.
There are a few other ways to prevent oscillation. First, one could
integrate label propagation with the modularity approach10. In
this scenario, one doesn’t run label propagation until convergence,
but only for a few steps. Then they would refine the communities
by maximizing bipartite modularity. Alternatively, one could put
constraints on how we allow labels to propagate. For instance, we

<!-- p.566 -->
566
the atlas for the aspiring network scientist
11 Michael J Barber and John W Clark.
Detecting network communities by
propagating labels under constraints.
Physical Review E, 80(2):026129, 2009
12 Daniel B Larremore, Aaron Clauset,
and Abigail Z Jacobs. Efficiently
inferring community structure in
bipartite networks. Physical Review E, 90
(1):012805, 2014
13 Zhong-Yuan Zhang and Yong-Yeol
Ahn. Community detection in bipartite
networks using weighted symmetric
binary matrix factorization. International
Journal of Modern Physics C, 26(09):
1550096, 2015
could force communities to be of comparable sizes in number of
nodes or edges11.
Finally, we can adapt stochastic blockmodels to the bipartite case,
creating a biSBM12. This has some similarities with the MMSB we
saw for overlapping community discovery in Section 38.4. First, we
don’t look directly at the |V1| × |V2| biadjacency matrix B. It is more
convenient to look at its adjacency matrix equivalent:
A =
 
0
B
BT
0
!
The zeros on the main diagonal mean that nodes of the same type
cannot connect to each other, enforcing the bipartite structure (see
Section 8.1).
Then, just like in the overlapping case, we can have a special
community-community matrix that tells us the probability of nodes
in two distinct communities to connect to each other. The special
condition here is that communities grouping nodes of the same type
will have zero probability of connecting to each other, respecting the
bipartite constraint.
Once we have these two special structures in place, one can pro-
ceed finding the most likely blockmodel that explains the observed
data, which is the one with the best community partition, with the
same strategies as in vanilla SBM. Note that this method can be triv-
ially extended to multi-partite networks, modifying the fundamental
structures accordingly.
The biSBM clusters the two modes separately, so you get a mixing
matrix that tells you how the groups in the V1 nodes interact with the
groups in the V2 nodes. In contrast, bipartite modularity and some
other approaches will produce mixed groups, which contain nodes
from both V1 and V2. This makes biSBM a co-clustering method, like
the ones we’ll see in Section 39.4. The difference with those methods
is that they find communities discovery via neighbor similarity,
which is not the philosophy of biSBM.
A related method uses matrix factorization13. It starts by noticing
that zeroes in A have different meanings. The zeroes in the main
diagonal block represent impossible connections, connections that
shouldn’t be penalized. The zeroes in the off-diagonal block instead
represent edges that could exist. Thus, the authors define a mask
matrix M, with the same dimensions as A, with zeros on the main di-
agonal blocks and ones in the off diagonal blocks. By factorizing the
product of M and A together with our best guess at the community
organization of A, we obtain a function we can maximize to find the
best community partition, knowing that we’re only penalizing zeroes
corresponding to connections that could exist.

<!-- p.567 -->
bipartite community discovery
567
14 Peng Zhang, Jinliang Wang, Xiaojia
Li, Menghui Li, Zengru Di, and Ying
Fan. Clustering coefficient and com-
munity structure of bipartite networks.
Physica A: Statistical Mechanics and its
Applications, 387(27):6869–6875, 2008
Redefining the Clustering Coefficient
One reasonable way to find communities in unipartite networks is
by exploiting the clustering coefficient. Nodes with high clustering
coefficients are supposedly well embedded in a community, because
all their neighbors are connected to each other. Thus, an algorithm
cutting low local clustering coefficient areas could perform well.
If you recall Section 37.1, one such strategy is to derive an edge
clustering measure from the local node clustering, and then use it
to determine which edges to cut to find a hierarchical community
structure.
Our problem here is that the local clustering coefficient in bipartite
networks is zero for all nodes. This is because in bipartite networks
there cannot be triangles, which are at the basis of the computation of
the local clustering coefficient (Section 12.2). A triangle, by definition,
connects three nodes together. However, in bipartite networks, the
edge closing the triangle cannot exist, because it would connect two
nodes of the same type.
(a)
(b)
Figure 39.4: (a) The structure at
the basis of the clustering coeffi-
cient of unipartite networks: the
triangle. (b) Its equivalent in
bipartite networks: the square.
This needs not to worry us. We can redefine the clustering coeffi-
cient to make sense in a bipartite network. In a unipartite network,
the triangle is the smallest non-trivial cycle, the one that does not
backtrack using the same edge, as you can see in Figure 39.4(a). We
can also have a smallest non-trivial cycle in bipartite networks. It
involves four nodes, as Figure 39.4(b) shows. So we can say that the
local clustering coefficient of a node in a bipartite network is the
number of times such cycles appear in its neighborhood, divided by
the number of times they could appear given its degree14.
Let us assume that we want to know the local square clustering
coefficient of node z. If we say that nodes u, v, and z are involved
in suvz squares, then contribution of nodes u and v to the square
clustering coefficient of z is:
C4u,v(z) =
suvz
suvz + (ku −ηuvz) + (kv −ηuvz),

<!-- p.568 -->
568
the atlas for the aspiring network scientist
15 Simone Daminelli, Josephine Maria
Thomas, Claudio Durán, and Carlo Vit-
torio Cannistraci. Common neighbours
and the local-community-paradigm for
topological link prediction in bipartite
networks. New Journal of Physics, 17(11):
113037, 2015
with ηuvz = 1 + suvz. In practice, the number of possible squares
(in the denominator) is the number of actual squares plus how many
additional squares you could have given u’s and v’s free edges, edges
not involved in any square. Here, u and v are the nodes of the same
type.
a
b
z
d
c
u
v
Figure 39.5: An example of
bipartite network on which we
can calculate the local cluster-
ing coefficient of node z.
Consider Figure 39.5. In the figure, suvz = 1, because nodes u, v,
and z are involved in one square. As a consequence, ηuvz = 2. Since
ku = 4 and kv = 3, we know that there could be suvz + (ku −ηuvz) +
(kv −ηuvz) = 1 + (4 −2) + (3 −2) = 4 squares between the nodes:
uvza (which exists), uvzb, uvzc, and uvzd (which do not exist). Since
z has no additional neighbors, its local clustering coefficient is thus
1/4.
Once you have a properly defined local node clustering measure,
you can use it to derive the corresponding edge clustering measure.
Then, you can apply the same edge splitting algorithm we explored
in the hierarchical community discovery case to find hierarchical
bipartite communities.
39.4
Neighbor Similarity
A wholly different category of approaches tries to look at the adja-
cency matrix of a bipartite graph under a different perspective. The
point of a community in a bipartite network is not that the nodes
connect densely to each other, but that they connect to the same
neighbors – nodes of the other type. Thus it’s not much about inter-
nal density as it is about structural similarity (Section 15.2). Some
approaches use some sort of common neighbor approach15.
Figure 39.6 shows a way to perform such a mental pivot. In a
regular unipartite network – Figure 39.6(a) – we’re looking at a
community as a set of nodes that connect to each other. In a bipartite
network – Figure 39.6(b) – we’re looking at a community as a set of
nodes that connect to the same nodes. Thus, in a bipartite community,
we don’t require two nodes that are part of the same community to
connect to each other.
This is a fully valid definition of community that can be translated
