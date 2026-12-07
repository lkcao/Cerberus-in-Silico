# VIII The Hairball > Bipartite Projections > Hyperbolic Weights

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 373-374. Cite as [Atlas/197_hyperbolic_weights.md p.N].

<!-- p.373 -->
bipartite projections
373
Simple Weight = 2
CosineSim = 0.66
Pearson + 1 = 1.52
1 / (Euclidean + 1) = 0.41
Figure 26.6: An example of
vectorized bipartite projection,
where we connect nodes of one
type with the inverse of some
vector distance measure of their
rows in the bipartite adjacency
matrix.
10 https://docs.scipy.org/doc/scipy/
reference/spatial.distance.html
11 Baruch Barzel and Albert-László
Barabási. Network link prediction by
global silencing of indirect correlations.
Nature biotechnology, 31(8):720–725,
2013a
distance between them must be – inversely – related to how similar
they are. Popular choices to establish the strength of the connection
between these two nodes are the Euclidean distance, cosine similarity
and Pearson correlation – but the list could be much longer and
you can get inspiration from the set of vector distance measures
implemented in any statistical library10.
One nice thing about many of these measures, besides properly
handling edge weights, is that they handle also common zeroes. In
simple weighting, you only count common neighbors. However,
two nodes might be similar also based on the neighbors they don’t
connect to. This is elegantly handled in the Pearson correlation, for
instance. Such indirect effects are not always good: for instance they
are a problem when performing link prediction11.
You need to be aware of a few problems with this approach. First,
it’s not always immediately obvious how to translate a distance
into a similarity while preserving its properties. You cannot always
take the inverse, or multiply by minus one, or doing one minus the
distance. Each of these solutions might work with some measures,
but catastrophically fail with others.
The second issue is more subtle. None of these measures were
really developed with network data in mind. So they might not work
because they don’t take into account what the edge creation process
of the bipartite network looks like. They are not going to necessarily
solve the issues simple weighting has, because they’re still prone to
fall into the trap of large hubs and very skewed degree distributions.
26.3
Hyperbolic Weights
The second problem is similar to the saturation one, but cannot
be solved by looking at edge weights. If you’re in a CERN paper,
you coauthor with hundreds of people, but you don’t really know
all of them. In practice, we’re acknowledging that “bandwidth” is
finite: having too many coauthors implies having only a superficial
relationship with all of them. This bandwidth argument is not new,

<!-- p.374 -->
374
the atlas for the aspiring network scientist
12 Mark EJ Newman. Scientific collab-
oration networks. ii. shortest paths,
weighted networks, and centrality.
Physical review E, 64(1):016132, 2001c
13 Tao Zhou, Jie Ren, Matúš Medo, and
Yi-Cheng Zhang. Bipartite network pro-
jection and personal recommendation.
Physical Review E, 76(4):046115, 2007
we saw a similar one when we introduced link prediction methods
like Adamic-Adar in Section 23.3 and Resource Allocation in Section
23.4.
Nu∩Nv
1
kz
Wu,v = Σzϵ
4
3
2
1
7
6
5
8
7
6
5
4
8
3
1
2
.46
.46
.46
.46
.79
Figure 26.7: An example of
Hyperbolic Weight bipartite
projection, where each common
neighbor z contributes k−1
z
to
the sum of the edge weight.
In hyperbolic weight we recognize that hubs contribute less to the
connection weight than non-hubs12. Such a weight scheme is similar
to the link prediction strategies I just mentioned: each common
neighbor z contributes k−1
z
rather than 1 to the weight of the edge
connecting the two nodes: wu,v =
∑
z∈Nu∩Nv
1
kz −1. The final result
in this example is similar to simple weight – see Figure 26.7 –, but it
exaggerates the differences, so that thresholding becomes easier.
Note that the minus one in the denominator – which we do be-
cause u never checks its similarity with itself – means that we’re
effectively ignoring all papers with only one author. And, if an au-
thor only wrote with herself, she won’t appear in the network. This
makes sense at some level – how can you connect with anybody else
if you never collaborate? – but it also implies that there is going to be
no information in the diagonal of the resulting adjacency matrix.
Again, this projection is simple to implement as a matrix operation.
Rather than multiplying the bipartite adjacency matrix with its trans-
pose, you multiply it with the transpose of its degree normalized
stochastic version. If you do so, rather than counting the common
ones, you sum up all the 1/kz entries. Again, pay attention to the
dimension over which you project, because normalizing by row sum
or by column sum will change the result.
26.4
Resource Allocation
In resource allocation we do the same thing as hyperbolic weight,
but considering two steps instead of one. Rather than only looking
at the degree of the common neighbor, we also look at the degree
of the originating node13. In the paper-writing example, not only
it is unlikely to be strongly associated with a co-author in a paper
