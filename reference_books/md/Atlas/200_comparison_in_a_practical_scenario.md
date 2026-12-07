# VIII The Hairball > Bipartite Projections > Comparison in a Practical Scenario

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 377-379. Cite as [Atlas/200_comparison_in_a_practical_scenario.md p.N].

<!-- p.377 -->
bipartite projections
377
4
3
2
1
7
6
5
8
Wu,v = πAu,v
0.049
0.022
1
2
Figure 26.9: An example of Ran-
dom Walks bipartite projection,
where the connection strength
between u and v is dependent
on the stationary distribution
π, telling us the probability
of ending in v after a random
walk.
In matrix terms, you take the result ProbS’ multiplication, which
is a square |V1| × |V1| matrix, and you multiply it with its stationary
distribution.
As in the resource allocation case, this means that the measure
is not symmetric, and the differences between nodes now are more
extreme than before: the 1 →2 edge weight is now more than twice
as 2 →1, while in resource allocation it was just about 50% higher.
See Figure 26.9 for an example. Another parallelism between these
two approaches is the presence of a well-defined diagonal, which you
can use in case you’re not afraid of self-loops (I am).
26.6
Comparison in a Practical Scenario
I showed you how these different methods approach the projection
process and the different results they obtain in a toy example. Do
these differences in simple scenarios translate to big practical dif-
ferences in real-world cases? To answer this question, let’s just take
a superficial look at the projections I get using a bipartite network
extracted from Twitter. In the network, the nodes of type V1 are web-
sites, and nodes of type V2 are Twitter users. I connect a Twitter user
to a website if the user included the URL of the website in one of her
tweets.
I project the network so that I have a unipartite version with only
V1 nodes: websites are connected if the same users tweet about them.
This is a sort of website similarity index. Now let’s see how different
the space of edge weights looks like if we use different approaches.
This is what Figure 26.10 is all about.
The figure shows that the space of the edge weights looks pretty
different according to different projection methods. For instance, the
simple projection (Figure 26.10(a)) shows a power law distribution of
edge weights, with more than four million edges with weight equal
to one and one edge with weight equal to 2, 252, while the average

<!-- p.378 -->
378
the atlas for the aspiring network scientist
100
101
102
103
104
105
106
107
100
101
102
103
# Edges
Edge Weight
(a) Simple
100
101
102
103
104
105
106
10-3
10-2
10-1
100
# Edges
Edge Weight
(b) Jaccard
100
101
102
103
104
105
106
10-2
10-1
100
# Edges
Edge Weight
(c) Cosine
100
101
102
103
104
105
106
100
# Edges
Edge Weight
(d) Pearson
100
101
102
103
104
105
106
10-6 10-5 10-4 10-3 10-2 10-1 100
# Edges
Edge Weight
(e) Hyperbolic
100
101
102
103
104
105
106
10-6 10-5 10-4 10-3 10-2 10-1
# Edges
Edge Weight
(f) ProbS
100
101
102
103
104
105
106
10-8
10-6
10-4
10-2
100
# Edges
Edge Weight
(g) Hybrid (λ = 0.5)
100
101
102
103
104
105
106
10-11
10-9
10-7
10-5
10-3
# Edges
Edge Weight
(h) Random Walks
Figure 26.10: The distributions
of edges weights in the pro-
jected Twitter network for eight
different projection methods.
The plot report the number
of edges (y axis) with a given
weight (x axis).
weight is 2.14. This is very much not the case for other projection
strategies such as Jaccard (Figure 26.10(b)), where there is no trace
of a power law. And, in many cases such as cosine and Pearson
(Figures 26.10(c-d)), the highest edge weight is actually the most
common value, rather than being an outlier such as in the hyperbolic
projection (Figure 26.10(e)).
Is the difference exclusively in the shape of the distribution, or
do these approaches disagree on the weights of specific edges? To
answer this question we have to look at a scattergram comparing the
edge weights for two different projection strategies. This is what I do
in Figure 26.11.
I picked three cases to show the full width of possibilities. In
Figure 26.11(a), I compare the cosine projection against the Jaccard
one. This is the pair of projections that, in this dataset, agree the most.
Their correlation is > 0.94. Looking at the figure, it is easy to see that
there isn’t much difference. You can pick either method and you’re
going to have comparable weights. The opposite case compares two
method that are anti-correlated the most. This would be HeatS and
the random walks approach, in Figure 26.11(b). They correlation in a
log-log space is a staggering −0.7. From the figure you can probably
spot a few patterns, but the lesson learned is that the two methods
build fundamentally different projections.
Ok, but these are extreme cases. How does the average case looks
like? To get an idea, I chose a particular pair of measures: HeatS and
ProbS (Figure 26.11(c)). You might expect the two to be more similar
than the average method: after all, one is the transpose of the other.
You’d be very wrong. In this dataset, HeatS and ProbS are actually
anti correlated, at −0.34 in the log-log space. HeatS and ProbS would
be positively correlated if the nodes of type V1 with similar degrees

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
