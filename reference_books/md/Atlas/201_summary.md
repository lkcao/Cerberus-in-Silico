# VIII The Hairball > Bipartite Projections > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 379-380. Cite as [Atlas/201_summary.md p.N].

<!-- p.379 -->
bipartite projections
379
(a)
(b)
(c)
Figure 26.11: The comparison
between the edge weights ac-
cording to different network
projections. Each point is an
edge. The x-y coordinates
encode its weight in the two
different projections. The color
encodes how many edges share
she same x-y score. (a) Co-
sine vs Jaccard; (b) HeatS vs
Random Walks; (c) HeatS vs
ProbS.
connect to the same nodes of type V2. But that is not the case in this
specific Twitter dataset. Here, it is not true that the people sharing
lots of URLs share the same URLs.
At this point, you might be asking yourself how do you choose
the projection method that is most suitable for your application.
The general guideline is to study what each method does and see
if it aligns with your expected edge generation process. However, I
feel it’s a bit too early to ask this question. That is because network
projection is rarely the only thing you’re going to do. Almost all
these methods return the same set of non-zero weighted edges. They
also return extremely dense projections, as a single common node is
enough to create an edge in the projection.
In fact, the Twitter data I just used has ∼15k users and ∼14k
domains, with ∼175k edges connecting them. The undirected projec-
tions return ∼5.3M edges, meaning a density of 2 × 5.3M/14k2 ∼5%,
or an average degree of ∼713. This is usually way too much for an
intelligible network. That is why, if we want to avoid hairballs and re-
lated problems, these techniques – while necessary – are not usually
sufficient. The process to get rid of hairballs has two steps: first one
performs the bipartite projection, and then she applies a threshold to
throw away low-weighted edges. The next chapter expands on how
to perform this second step properly.
26.7
Summary
1. Most network analysis algorithms work with unipartite networks,
but many phenomena have a natural bipartite representation. To
transform a bipartite network into a unipartite network you need
to perform the task of network projection.
2. In network projection you pick one of the two node types and you
connect the nodes of that type if they have common neighbors
of the other type. Normally you’d count the number of common
neighbors they have (simple weighted) and then evaluate their

<!-- p.380 -->
380
the atlas for the aspiring network scientist
statistical significance.
3. Real world bipartite networks have broadly distributed degrees
which might make your projection close to a fully connected
clique. Then you need a smart weighting scheme to aid you in
removing weak connections.
4. You could use standard vector distances (cosine, euclidean, cor-
relation) but we have specialized network-aware techniques. For
instance, considering nodes as allocating resources to their neigh-
bors, inversely proportional to the number of neighbors they have
(hyperbolic).
5. In resource allocation, you also have nodes sending resources, but
you take two steps instead of one: you’re not discounting only for
the degree of nodes of type one, but also for the degree of nodes of
type two.
6. Finally, you can also do resource allocation with infinite length
random walks by looking at the stationary distribution. The
resulting edge weights from all these techniques can create very
different network topologies.
26.8
Exercises
1. Perform a network projection of the bipartite network at http:
//www.networkatlas.eu/exercises/26/1/data.txt using simple
weights. The unipartite projection should only contain nodes of
type 1 (|V1| = 248). How dense is the projection?
2. Perform a network projection of the previously used bipartite
network using cosine and Pearson weights. What is the Pearson
correlation of these weights compared with the ones from the
previous question?
3. Perform a network projection of the previously used bipartite
network using hyperbolic weights. Draw a scatter plot comparing
hyperbolic and simple weights.
