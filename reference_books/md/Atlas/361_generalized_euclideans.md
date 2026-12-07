# XII Holistic Network Analysis > Node Vector Distance > Generalized Euclideans

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 683-686. Cite as [Atlas/361_generalized_euclideans.md p.N].

<!-- p.683 -->
node vector distance
683
9 Kevin Beyer, Jonathan Goldstein,
Raghu Ramakrishnan, and Uri Shaft.
When is “nearest neighbor” meaning-
ful? In Database Theory—ICDT’99: 7th
International Conference Jerusalem, Israel,
January 10–12, 1999 Proceedings 7, pages
217–235. Springer, 1999
10 Michele Coscia. Generalized euclidean
measure to estimate network distances.
In Proceedings of the International AAAI
Conference on Web and Social Media,
volume 14, pages 119–129, 2020
you are, as long as you’re going in the same direction.
If you’re curious about why we need the cosine distance, the
reason is to deal with high-dimensional data. When you have lots of
dimensions, data points tend to all roughly be at the same Euclidean
distance and it’s very difficult to tell differences between them9. This
is what we normally call the “curse of dimensionality.” By refusing
to calculate Euclidean distances between the points and considering
only the angle they make with each other – i.e. by using cosine
distances – we can tame the curse of dimensionality, at least partially.
The importance of the cosine distance is in reminding us that a
distance measure does not have to necessarily respect the triangle
inequality like the Euclidean distance does. The triangle inequality
says that the distance between a and b is always lower than or equal
to the distance between a and c and b and c. This is how things work
in the real physical world. But it is not the only way things can work.
47.2
Generalized Euclideans
In this section we’re going to generalize the Euclidean distance by
replacing the identity matrix I with some matrix dependent on the
topology of the network we’re working with. In practice, this means
that we are constraining the diffusion process to happen through the
edges of the network. We don’t want the diffusion to jump between
any two pairs of nodes. If the nodes are far apart in the network,
such jump should be considered differently than the one happening
between two nodes that are directly connected. For instance, in
Figure 47.5, I make the case in which the (0, 1, 0) and (0, 0, 1) vectors
should not be considered equidistant from (1, 0, 0), because the
leftmost and rightmost nodes in this network are not connected, and
they are thus farther apart.
(0, 1, 0)
(0, 0, 1)
(1, 0, 0)
Figure 47.5: The graph repre-
sentation of three vectors. I
highlight in red the node corre-
sponding to the entry equal to 1
in the vector.
With its reliance on I, the Euclidean distance considers these cases
as equidistant. So we need to replace I with something else. We’ll
look at three alternatives.
Laplacian
In the Laplacian version10, we look at the Laplacian of the adjacency

<!-- p.684 -->
684
the atlas for the aspiring network scientist
11 Lawrence C Evans. Partial differential
equations and monge-kantorovich
mass transfer. Current developments in
mathematics, 1997(1):65–126, 1997
matrix. Remember from Section 8.4, that the Laplacian L = D −A,
with D being the degree matrix and A the adjacency matrix. Since
the smallest eigenvalue of L is zero, L is positive semi-definite.
We use the graph Laplacian because the Laplace operator de-
scribes mathematically statuses of equilibrium11. In practice, if you
have a liquid on a container making waves – i.e. being out of equi-
librium – the Laplace operator will tell you how the diffusion of the
liquid will behave when transitioning to its equilibrium state, where
there are no more waves.
Just like in the Mahalanobis case, L like cov tells us how close
together nodes are. Thus, we need to invert it. If you recall Section
11.4, L is singular and singular matrices – by definition – cannot be
inverted. But we’re not too picky about what “inverting” means, so
we take the Moore-Penrose pseudoinverse.
So, to sum up, the Laplacian’s δ function is:
δ(p, q, G) = ((p −q)TL†(p −q))1/2,
with L† being the pseudoinverse of the graph Laplacian of G.
Markov Chain
Random walks are helpful to estimate node-node distances (Section
14.4). If we are in the situation of Figure 47.6, we could estimate the
distance between the red and blue node by simply asking how long it
will take for a random walker to go from one node to the other. Here,
we generalize this idea to groups of nodes.
In the Markov Chain distance we start from the assumption that,
given a starting point p, by looking at G we can construct an ex-
pected “next step”, which is E(q) = Ap. This expected behavior
follows a simple random walk (which is a Markov process, see Sec-
tion 2.7). In other words, we expect that q should be the result of a
Figure 47.6: To estimate the
distance between the red and
the blue node, we could release
random walkers (in green) from
them and calculate how much
time it will take for them to
arrive at the other node.

<!-- p.685 -->
node vector distance
685
12 Michele Coscia, Andres Gomez-
Lievano, James McNerney, and Frank
Neffke. The node vector distance
problem in complex networks. ACM
Computing Surveys, 2020
one step diffusion of p via random walks. For this to be the case, A
needs to be the stochastic adjacency matrix. Here, we also set the
diagonal of the adjacency matrix to be equal to one before we trans-
form it in its stochastic version. This is equivalent to add a self loop
to all nodes in the network: we want to allow the diffusion process to
stand still in the nodes it already occupies.
For each node u in the network, we can calculate the expected
occupancy intensity in the next time step by unrolling the previous
formula: E(qu) =
∑
v∈V
Au,vpv. This is helpful, because it allows us
to calculate the standard deviation of this expectation, σu,v, which
we can do by making a few assumptions on the distribution of this
expectation (which are spelled out in the original paper12). For now,
suffice to say that such deviation is σu,v = (pvAu,v(1 −Au,v)).
Since we now have an expectation and a deviation, we can calcu-
late the z-score of the observation, which is a measure of how many
standard deviations your observation is distant from the expectation.
We calculate a z-score for each node in the network and place it in its
corresponding spot in a diagonal matrix:
[Z]u,u = ∑
v∈V
σ2
u,v.
Now, the problem of this formulation is that it’d make this dis-
tance not symmetric, because to build σu,v we only used p as the
origin of the diffusion. So, if σu,v is the deviation of the diffusion
from v to u, we can also calculate a deviation of the diffusion from u
to v: σv,u. This is done as above, switching p’s and q’s places. Then
the u, u entry in Z’s diagonal is the sum of σ2
u,v and σ2
v,u.
Finally we can write our distance as:
δp,q,G = ((p −q)TZ−1(p −q))1/2.
In this distance measure you can tune the propagation duration.
Maybe you don’t want to make one-step random walks by using
simply the stochastic matrix A. Maybe you want to have two steps
random walks. In this case, you would use A2. To ensure that the
two farther apart nodes can still reach each other, you could consider
to use Aℓ, with ℓbeing the diameter of the network (Section 13.3). If
you were to take A∞, then you’d be using the stationary distribution
(Section 11.1). In that case, the topology of G doesn’t matter any
more: the only thing that makes two nodes closer or farther is their
degree.

<!-- p.686 -->
686
the atlas for the aspiring network scientist
13 Edsger W Dijkstra. A note on two
problems in connexion with graphs.
Numerische mathematik, 1(1):269–271,
1959
Annihilation
Let’s take that last thought a bit further. If you let your p and q vec-
tors to diffuse via random walks for an infinite amount of time, they
will distribute themselves to all nodes of G proportionally to their
degree, because they will both tend to approximate the stationary
distribution. In the wavy water basin I mentioned before, p and q are
simply two different waves conditions, while the stationary distribu-
tion is... well ... the stationary distribution: a waveless basin where
the water is at the same level everywhere. Mathematically, this means
that
∞
∑
k=0
Akq and
∞
∑
k=0
Akp are the same thing, or
∞
∑
k=0
Ak(p −q) = 0.
Now, the interesting bit is for which value of k this is true or, put
in another words, how fast will p and q cancel out. If they cancel
each other out quickly, it means that they were already pretty similar
to begin with. In fact, that equation would be true at k = 0 if p = q.
So we’re interested in the speed of that equation. This is given us by
the following formula:
δp,q,G = ((p −q)T
∞
∑
k=0
Ak(p −q))1/2.
You shouldn’t be scared of the infinite sum
∞
∑
k=0
Ak: it converges
and there is a proper solution to it, which is in the survey paper I’ve
been citing in this chapter.
47.3
Shortest Path Based
The solutions based on shortest paths start from the assumption that
the problem of establishing distances between sets of nodes can be
generalized from solving the problem of finding the distance between
pairs of nodes. This is a well understood and solved problem: using a
shortest path algorithm – for instance Dijkstra’s13 – one can count the
number of edges separating node u to v.
If we take Figure 47.7 as an example, we’d start by collecting a
bunch of distances: [2, 3, 3] when starting from node 5 or node 8, and
1
4
6
7
3
2
9
5
8
Figure 47.7: A network where
the red nodes represent the
origins and the green nodes
represent the destinations.
