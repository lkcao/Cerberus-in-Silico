# VIII The Hairball > Bipartite Projections > Vectorized Projection

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 372-373. Cite as [Atlas/196_vectorized_projection.md p.N].

<!-- p.372 -->
372
the atlas for the aspiring network scientist
9 Menghui Li, Ying Fan, Jiawei Chen,
Liang Gao, Zengru Di, and Jinshan
Wu. Weighted networks of scientific
communication: the measurement and
topological role of weight. Physica A:
Statistical Mechanics and its Applications,
350(2-4):643–656, 2005
The main difference is that this backboning is specially defined to
clean up the result of bipartite projections. One can define a series
of null bipartite network models, either via exponential random
graphs (Section 19.2) or configuration model (Section 18.1). These
null models will give birth to a bunch of null projections, which
will give an expected weight for all possible edges in the unipartite
network. Then, you can keep in your projection only those links
significantly exceeding random expectation.
26.2
Vectorized Projection
There are many criticisms of the simple counts as a weighting ap-
proach. Here we see the one called saturation problem9. Another
issue is the bandwidth problem, which I explain in Section 26.3,
along with the projection methods designed to fix it.
Some authors noticed that the simple count scheme has what they
call a “saturation” problem. As an illustration, consider the following
example: suppose you are an author and you collaborated with
another scientist on a new paper. The contribution of that new paper
to your similarity is not linear. If in your previous history you only
had a single other paper with this person, then the new paper is your
second collaboration. This is a strong contributor: it represents 50%
of your entire scientific output. If, instead, this was your hundredth
collaboration, this new paper only adds little to your connection
strength. Giving the same weight in these two different scenarios is
not a good proxy to estimate the similarity in the original network.
We can exploit edge weights to solve the saturation problem. Edge
weights are something that simple counting cannot handle easily,
and if you try to handle them by doing a weighted simple counting,
you probably end up doing something similar to what I present in
this section anyway. In this scenario, you don’t want to count each
common V2 neighbor equally. You need your adjacency matrix to
contain non-zero values different than one. For simplicity, I’m going
to make the following examples with a binary matrix anyway, also to
show that these techniques can handle this simpler scenario as well.
Our sophisticated needs imply that we need to change the way
we look at the problem. As the title of this section suggests, we
are considering nodes as vectors. Specifically, consider the binary
adjacency matrix of our bipartite network. Each row is a node of type
V1. Each entry tells us whether it is connected to a node of type V2.
So we can see a node as a vector of zeroes and ones.
Once we do – as Figure 26.6 shows –, we discover that we can
apply a large number of distance metrics between two numerical
vectors. If these numerical vectors represent two V1 nodes, then the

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
