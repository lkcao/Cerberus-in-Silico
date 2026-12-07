# X Communities > Overlapping Coverage > Adapted Approaches

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 546-548. Cite as [Atlas/289_adapted_approaches.md p.N].

<!-- p.546 -->
546
the atlas for the aspiring network scientist
13 James C Bezdek. Pattern recognition
with fuzzy objective function algorithms.
Springer Science & Business Media,
2013
14 Alcides Viamontes Esquivel and
Martin Rosvall. Compression of flow can
reveal overlapping-module organization
in networks. Physical Review X, 1(2):
021025, 2011
Mentioning “belonging” coefficients allows me to make a distinc-
tion here. You can perform overlapping community discovery in two
different ways. The first is by saying that nodes fully belong to mul-
tiple communities – i.e. that all the communities they belong to are
equal for them. There is no way to say that a node is “more” part of
one community or another. This is in contrast with fuzzy clustering13,
in which nodes have such belonging coefficients and thus can tell you
whether they really feel like they’re strongly part of a community or
not.
u
Overlapping Communities:
u: 
Fuzzy Communities:
u: 
(60%)
(40%)
Figure 38.3: Comparing overlap-
ping and fuzzy clustering for
node u: the size of the square is
proportional to u’s “belonging”
coefficient, in share of number
of u’s edges connected to the
community.
Figure 38.3 depicts this distinction. Fuzzy communities are more
difficult to calculate, but they are also more precise. However, you
should be careful in not relying on the coefficients you get from fuzzy
clustering too much. Is there really a difference in saying that 49% of
a node “belongs” to a community, versus saying that 51% of the node
belongs to it? In some cases it might be, but you need to have trust in
the fact that your data allows you such level of confidence.
38.2
Adapted Approaches
On the basis of having an overlapping version of modularity, over-
lapping community discovery needs not to be a separated problem
with specialized solutions. We already have delineated a procedure
to solve the problem: trying to maximize a target function. So we can
take all the algorithms which maximize modularity, and make them
maximize overlapping modularity instead.
This move can be applied to multiple other algorithms. For in-
stance, we have an adaptation of Infomap14. If you remember Section
35.2, in Infomap we’re looking for a smart way to encode random
walks. We do so by using short binary codes to identify nodes inside
modules and special codes to indicate when the random walk crosses
between communities.
In such strategy, the communities are disjoint, because if a node is
part of two communities you would have to use the code for crossing
between communities when you visit it. However, there is a way to
make this encoding compatible with overlapping communities. That

<!-- p.547 -->
overlapping coverage
547
00
11
11
101
100
01
00
01
100
101
1100100101
010011100
Figure 38.4: The encoding of
two random walks in the over-
lapping version of Infomap.
Note that in neither the red nor
the blue path we’re crossing
community boundaries, so
we don’t use the community
crossing code.
15 Steve Gregory. Finding overlapping
communities in networks by label
propagation. New Journal of Physics, 12
(10):103018, 2010
is giving to a node part of multiple communities a different code per
community. Figure 38.4 shows an example.
For instance, if the Reykjavik airport is part of both the North
American and the European community, it will have two codes.
We would use one code if the random walk approaches Reykjavik
from a North American airport, and the other code if it approaches
Reykjavik from a European one. You would then use the community
crossing code only if you actually transition between clusters in the
next step.
Finally, let’s consider label propagation. There is a way to extend
the classical label propagation algorithm to allow for overlapping
communities15. The idea is that nodes will not just adopt the single
most common label among their neighbors. They will adopt all
labels, each weighted by a “belonging coefficient”, which is the
weighted average of the belonging coefficient of that label across all
neighbors.
Labels that are below a specific belonging coefficient threshold
are removed from the node at each step, preventing the nodes to
converge to a single global status where all nodes belong to all
communities at the same level of belonging.
Figure 38.5 shows a small run of this principle. Let’s suppose
that we set our minimum belonging coefficient to 0.5. In the first
step (from Figure 38.5(a) to 38.5(b)), the two fully red nodes stay
fully red, because they both receive 0.5 of the red label, 0.33 of the
blue and 0.16 of the purple label. The only label clearing the 0.5
threshold is the red one, thus they become fully red. The half red half
purple node becomes red because that’s the only label around it. The
central node is also red, receiving 0.5 red, 0.25 blue and 0.25 orange.
From Figure 38.5(b) to 38.5(c) though, the central node will correctly
split between red and blue, because they both contribute half of its
neighborhood.

<!-- p.548 -->
548
the atlas for the aspiring network scientist
(a)
(b)
(c)
Figure 38.5: A simple run of the
overlapping label propagation.
The node’s color is a pie chart
representing the belonging
coefficient of the node to a
label.
16 Imre Derényi, Gergely Palla, and
Tamás Vicsek. Clique percolation in
random networks. Physical review letters,
94(16):160202, 2005
38.3
Explicit Structural Approaches
In the class of structural approaches we find methods that have a
definition of what an overlapping community should look like, and
try to find such a structure in the network. The idea is different
from modularity maximization, because it is not primarily driven
by the optimization of a function. I add the word “explicit” because
these approaches exclusively look at the structure as it is, and try
to find the communities there. In the next section we’ll see “latent”
structural approaches which assume that the observed structure is
the result of a hidden one driving the connections.
The explicit structural approach is historically the oldest solution
to overlapping community discovery. I can think of fundamentally
two subclasses: the famous clique percolation approach, and node
splitting.
Clique Percolation
Clique percolation starts from the observation that communities
should be dense. What is the densest possible subgraph? The clique.
In a clique, all nodes are connected to all other nodes. So the problem
of community discovery more or less reduces to the problem of
finding all cliques in the network. However, this is a bit too strict:
there are subgraphs in the network that, while being very dense and
close to being a clique, are not fully connected. It would be a pity to
split them into many small substructures.
Thus researchers developed the more sophisticated k-clique perco-
lation algorithm16. Clique percolation says that communities must be
cliques of at least k nodes, with k being a parameter you can freely
set. In the first step, the algorithm finds all cliques of size k, whether
they are maximal or not. Then, it attempts to merge two communities
in the same community if the two communities share at least a k −1
