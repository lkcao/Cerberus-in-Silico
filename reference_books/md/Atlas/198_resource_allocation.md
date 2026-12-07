# VIII The Hairball > Bipartite Projections > Resource Allocation

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 374-376. Cite as [Atlas/198_resource_allocation.md p.N].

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

<!-- p.375 -->
bipartite projections
375
with hundreds of authors, it is also difficult to give attention to
a particular co-author if you have many papers with many other
people. So each common neighbor z that node u has with node
v contributes not k−1
z
as in hyperbolic weights, but (kukz)−1 – see
Figure 26.8. The weight is then:
wu,v =
∑
z∈Nu∩Nv
1
kukz
.
This generates the unipartite weight matrix W.
4
3
2
1
7
6
5
8
1 / 2
1 / 2
1 / 8
Nu∩Nv
1
kukz
Wu,v = Σzϵ
1 / 3
0.229
0.153
1
2
Figure 26.8: An example of
Resource Allocation bipartite
projection, where each com-
mon neighbor z contributes
(kukz)−1 to the sum of the
edge weight. When connecting
node 1 to node 2, from node
1’s perspective the edge weight
is (1/2 ∗1/3) + (1/2 ∗1/8),
because the two common
neighbors have degree of
3 and 8, respectively, and
node 1 has degree of two.
However, from node 2’s per-
spective, the edge weight is
(1/3 ∗1/3) + (1/3 ∗1/8),
because node 2 has three neigh-
bors.
This strategy also works for weighted bipartite networks. If B is
your weighted bipartite adjacency matrix, the entries of W are:
wu,v =
∑
z∈Nu∩Nv
Buv
kukz
.
In practice, you replace the 1 in the numerator with the edge
weights connecting z to v and u. Moreover, we can also have node
weights, noticing that some nodes might have more resources than
others. Suppose that you have a function f giving each node in the
network a resource weight. After you perform the resource allocation
projection, each node will have a new amount of resources f ′ = W f.
Note that, in this case, W is not symmetric: in the scenario with a
single common neighbor z, u’s score for v would be (kukz)−1, while
v’s score would be (kvkz)−1. If ku̸ = kv, then the scores are different.
In many cases, this provides a better representation of the network
than one ignoring asymmetries. You might be the most similar
author to me because I always collaborated with you, but if you also
contributed to many other papers with other people, then I might not
be the author most similar to you.
W has a well-defined diagonal: wu,u =
∑
z∈Nu
1
kukz
=
1
|Nu|
∑
z∈Nu
1
kz
.
In fact, this diagonal is the maximum possible similarity value of the
row: only a node v with the very same neighbors and nothing else
can have a weight wu,v = wu,u.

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
