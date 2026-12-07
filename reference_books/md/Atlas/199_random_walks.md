# VIII The Hairball > Bipartite Projections > Random Walks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 376-377. Cite as [Atlas/199_random_walks.md p.N].

<!-- p.376 -->
376
the atlas for the aspiring network scientist
14 Tao Zhou, Zoltán Kuscsik, Jian-Guo
Liu, Matúš Medo, Joseph Rushton
Wakeling, and Yi-Cheng Zhang. Solv-
ing the apparent diversity-accuracy
dilemma of recommender systems.
Proceedings of the National Academy of
Sciences, 107(10):4511–4515, 2010
15 Linyuan Lü and Weiping Liu. Informa-
tion filtering via preferential diffusion.
Physical Review E, 83(6):066119, 2011
16 Muhammed A Yildirim and Michele
Coscia. Using random walks to generate
associations between objects. PloS one, 9
(8):e104813, 2014
In some other cases you might consider having a directed pro-
jection an inconvenience, because you really want an undirected
network as a result. You can make the result of resource allocation
symmetric by always choosing the minimum or maximum between
wu,v and wv,u, or simply their average: (wu,v + wv,u)/2. Also self-loops
can be annoying sometimes. If you have no use for them, you can
manually set W’s diagonal to zero.
The resource allocation as presented so far is only one of the many
possible variants following the same idea. The one I explained so
far is known as ProbS and uses ku, the degree of the origin of the
two-step random walk, as the normalizing factor. A variant known
as HeatS14 uses instead kv, the destination of the random walk. Thus,
the weight of the u, v connection is now wu,v =
∑
z∈Nu∩Nv
1
kvkz
.
Surprising absolutely no one, some authors decided to combine
ProbS and HeatS in a single Hybrid framework15. The combination
is exactly what you would expect: wu,v =
∑
z∈Nu∩Nv
1
kλuk(1−λ)
v
kz
. This
introduces a parameter in the equation: λ. This should be a number
between zero and one, determining how much importance the degree
of the origin has compared to the degree of the destination. For λ = 0
you have HeatS, for λ = 1 you have ProbS, and for λ = 1/2 you have
the middle point between HeatS and ProbS.
In matrix terms, ProbS is the same as the hyperbolic projection
(Section 26.3), but now you normalize differently. In hyperbolic, you
multiply the adjacency matrix A with its degree-normalized trans-
pose. In ProbS you multiply the stochastic with a stochastic version
of the transpose. Meaning, in hyperbolic first you normalize then
you transpose, in ProbS first you transpose and then you normalize.
Finally, HeatS is the transpose of ProbS.
26.5
Random Walks
In Random Walks, we take the resource allocation to the extreme.
Rather than looking at 2-step walks, we look at infinite length ran-
dom walks. Which means that the strength between u and v is the
probability of visiting v starting from u. If we have infinite random
walks, this means that we can use the stationary distribution to
estimate the edge weight: wu,v = πvAu,v, where A is a transition
probability matrix (recording the probability of the path u →z →v,
for any z)16. Note that A here is different than a simple binary ad-
jacency matrix, as it encodes the probabilities of all random walks
of length two. This means that its interpretation is slightly different
than what I originally presented for π in Section 14.4.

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
