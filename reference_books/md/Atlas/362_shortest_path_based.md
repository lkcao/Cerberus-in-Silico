# XII Holistic Network Analysis > Node Vector Distance > Shortest Path Based

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 686-692. Cite as [Atlas/362_shortest_path_based.md p.N].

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

<!-- p.687 -->
node vector distance
687
14 Gabor J Szekely and Maria L Rizzo.
Hierarchical clustering via joint
between-within distances: Extend-
ing ward’s minimum variance method.
Journal of classification, 22(2):151–183,
2005
[1, 2, 2] when starting from node 7. We then want to aggregate these
distances with a given strategy, to define several functions solving the
problem.
Since this section deals with shortest paths, a useful convention
is to refer to all possible paths between origins and destinations as
Pp,q. This is to avoid to calculate all shortest paths between all pairs
of nodes in the network, which is computationally expensive and not
necessary, since we don’t need the distances between nodes that have
a zero value in both p and q. A path length |Pu,v| ∈P is the minimum
number of edges required to cross to move from node u to node v.
There are two subcategories in this group: methods which try to
optimize the paths from p to q, and methods which do not. We start
from the latter.
Non-Optimized
Here we show a set of possible aggregations of shortest path dis-
tances between the nodes in p and q, by taking hierarchical clustering
as an inspiration. There are of course more strategies than the ones
listed here, but I can’t really list them all – and most haven’t really
been researched yet.
When performing hierarchical clustering, there are three common
ways to merge clusters according to their distance14: single, complete,
and average linkage. Single linkage (green in Figure 47.8) means that
the distance between two clusters is the distance between their two
closest points. On the other hand, complete linkage (purple in Figure
47.8) considers the distance of the two farthest points as the cluster
distance. In average linkage (orange in Figure 47.8), one calculates
the average distance between all pairs of points in the two clusters as
the distance between the clusters.
Figure 47.8: Different link-
age strategies to estimate the
distances between clouds of
points: single (green), complete
(purple), and average (orange).
Similarly, our aim is to reach the destination from the origin in the
minimum distance possible. In the single linkage strategy, the “cost”
of reaching a destination node is the distance of it from the closest
possible origin node. First, we need to make sure that ∑p = ∑q. If
that isn’t the case, we rescale up the vector with the smallest sum so
that this equation is satisfied. For instance, if q had a lower sum, we

<!-- p.688 -->
688
the atlas for the aspiring network scientist
transform it: q′ = (∑p/ ∑q)q.
Then we start a loop. At each iteration, we want to find the pair
of closest nodes (arg min
u,v
|Pu,v|) that can exchange the largest possible
value. How much value can two nodes exchange? A node can only
give what they have, so we will exchange the minimum of the two
values: min(pu, qv). The contribution of this move to the distance
is |Pu,v| min(pu, qv): we move min(pu, qv) across |Pu,v| edges. Once
the value is exchanged, we update pu and qv to reflect the successful
transaction: pu = pu −min(pu, qv) and qv = qv −min(pu, qv). Eventu-
ally, all values would have been transferred, because we ensured that
the two vectors sum to the same value, and the iterations will stop.
The complete linkage uses the very same operation: the only
difference is using at each step arg max
u,v
|Pu,v| instead of arg min
u,v
|Pu,v|.
This means that we preferentially exchange value between the node
pairs that are farthest, not closest.
The average linkage is conceptually simpler: it is the weighted
average path distance between all u ∈p and all v ∈q:
δp,q,G =
∑
∀v∈q
∑
∀u∈p
puqv|Pu,v|
∑p
.
Here it doesn’t matter what we put in the denominator, since we
already ensured that p and q sum to the same value.
2
5
8
1
4
7
6
9
3
Figure 47.9: A network where
the red nodes represent the
origins and the green nodes
represent the destinations.
Looking at Figure 47.9, we can now estimate the different dis-
tances between red and green nodes. In single linkage, we try to find
the shortest path to the closest destination from each origin. Origin
8 goes to destination 9 because they are directly connected, and so
does origin 7 with destination 4. Origin 5 has to take a path of length
3 to reach destination 1: 5 →7 →6 →1. Thus, for single linkage,
δp,q,G = 1 + 1 + 3 = 5. If we normalize the vectors beforehand, each
step counts for 1/3, and thus the distance would be 5/3 = 1.¯6.
The average linkage looks at all nine shortest paths, and calcu-
lates an average. The total length of all shortest paths is 18. It then
normalizes with the total moved weight: ∑p = 3. Thus the average
linkage estimates the distance as 18/3 = 6. If we normalized the

<!-- p.689 -->
node vector distance
689
15 Andrew McGregor and Daniel Stubbs.
Sketching earth-mover distance on
graph metrics. In Approximation, Random-
ization, and Combinatorial Optimization.
Algorithms and Techniques, pages 274–
286. Springer, 2013
16 Gaspard Monge. Mémoire sur la
théorie des déblais et des remblais.
Histoire de l’Académie Royale des Sciences
de Paris, 1781
17 Frank L Hitchcock. The distribution
of a product from several sources to
numerous localities. Studies in Applied
Mathematics, 20(1-4):224–230, 1941
18 Ira Assent, Andrea Wenning, and
Thomas Seidl. Approximation tech-
niques for indexing the earth mover’s
distance in multimedia databases. In
Data Engineering, 2006. ICDE’06. Proceed-
ings of the 22nd International Conference
on, pages 11–11. IEEE, 2006
19 Matthias Erbar, Martin Rumpf,
Bernhard Schmitzer, and Stefan Simon.
Computation of optimal transport on
discrete metric measure spaces. arXiv
preprint arXiv:1707.06859, 2017
20 Montacer Essid and Justin Solomon.
Quadratically-regularized optimal
transport on graphs. arXiv preprint
arXiv:1704.08200, 2017
21 George Karakostas. Faster ap-
proximation schemes for fractional
multicommodity flow problems. ACM
Transactions on Algorithms (TALG), 4(1):
13, 2008
22 Jan Maas. Gradient flows of the
entropy for finite markov chains. Journal
of Functional Analysis, 261(8):2250–2292,
2011
23 Ofir Pele and Michael Werman.
A linear time histogram metric for
improved sift matching. In European
conference on computer vision, pages
495–508. Springer, 2008
24 Ofir Pele and Michael Werman. Fast
and robust earth mover’s distances.
In Computer vision, 2009 IEEE 12th
international conference on, pages 460–467.
IEEE, 2009
25 Justin Solomon, Raif Rustamov,
Leonidas Guibas, and Adrian Butscher.
Continuous-flow graph transportation
distances. arXiv preprint arXiv:1603.06927,
2016
vectors, we would again count each path as contributing one third, i.e.
(18/3)/3 = 2.
In complete linkage, we perform a similar operation as in single
linkage, but looking at the farthest destination for each origin. The
farthest destination is 5 →1, at three steps; then 8 →4 and 7 →9 at
two steps each. Thus, complete linkage will return 3 + 2 + 2 = 7 as
distance. If we normalized the vectors, we would again count each
path as contributing one third, i.e. 7/3 = 2.¯3.
Optimized
Here we try to be a bit smarter than the aggregation strategies we
saw so far. In this branch of approaches, we try to optimize this
aggregation such that the number of edge crossing is minimized.
If there are no further constraints in this optimization problem,
we are in the realm of the Optimal Transportation Problem (OTP)
on graphs15. In its original formulation16, OTP focuses on the dis-
tance between two probability distributions without an underlying
network. However, it has been observed how this problem can be
applied to transportation through an infrastructure, known as the
multi-commodity network flow17. Specifically, one has to simply
specify how distant two dimensions in the vector are. The distance
needs to be a metric, and the number of edges in the shortest path
between two nodes satisfies the requirement.
In its most general form, the assumption is that we have a distri-
bution of weights on the network’s nodes, and we want to estimate
the minimal number of edge crossings we have to perform to trans-
form the origin distribution into the destination one. This is a high
complexity problem, which has lead to an extensive search for effi-
cient approximations18,19,20,21,22,23,24,25. For what concerns us, all
these methods are equivalent: they all solve OTP and the difference
between them is how they perform the expensive optimization step.
Thus, they all return a very similar distance given p, q and G – plus
or minus some approximation due to their optimization strategy –,
and fall in the same category.
More formally, in OTP we want to find a set of movements M such
that:
M = arg min
mpu,qv ∑
pu ∑
qv
mpu,qvdu,v,
where pu and qv are the weighted entries of p and q, respectively;
mpu,qv is the amount of weights from pu that we transport into qv;
and dpu,qv is the distance between them. Then:

<!-- p.690 -->
690
the atlas for the aspiring network scientist
26 Oded Goldreich. Finding the
shortest move-sequence in the graph-
generalized 15-puzzle is np-hard.,
2011
27 Jingjin Yu and Daniela Rus. Pebble
motion on graphs with rotations:
Efficient feasibility tests and planning
algorithms. In Algorithmic Foundations
of Robotics XI, pages 729–746. Springer,
2015
28 Klaus-Tycho Foerster, Linus Groner,
Torsten Hoefler, Michael Koenig, Sascha
Schmid, and Roger Wattenhofer. Multi-
agent pathfinding with n agents on
graphs with n vertices: Combinatorial
classification and tight algorithmic
bounds. In International Conference
on Algorithms and Complexity, pages
247–259. Springer, 2017
δp,q,G =
∑
pu
∑
qv
mpu,qvdu,v
∑
pu
∑
qv
mpu,qv
,
where the mpu,qv movements come from the M we found at the
previous step. The differences between the methods cited before
almost exclusively lie in the strategy to find the optimal M. The
thing left to determine in the δ formula is the distance function
du,v between pairs of nodes. As mentioned previously, we choose
this to be the length of the shortest path in G between u and v, or:
du,v = |Pu,v|. This is zero if u = v.
There could be additional constraints to this optimized many-to-
many distance. For instance, we could have the constraint that, while
we are moving something from node u to node v via the edge that
connects them, nothing else can pass through that edge. In practice,
we are simulating an actual physical transportation system, in which
edges and nodes have capacities. If we want to move two values at
the same time through the same edge, we need to re-route one of
them, because the edge – or the node – is occupied. How to find the
optimal way to solve this problem is the realm of Multi-Agent Path
Finding (MAPF)26,27.
1
4
6
7
3
2
5
8
X
Figure 47.10: Attempting to
find a MAPF solution from
red nodes to green nodes. Blue
arrows show two attempted
moves that cannot be executed
at the same time.
Figure 47.10 shows an example of this problem: we want to go
from node 8 to node 2 and from node 5 to node 1. Unfortunately, the
shortest paths for these two objectives both involve passing through
node 7 at the same time. This cannot happen, since node 7 can host
only a single walker at a time. Thus, either the walker in 8 or the
walker in 5 needs to wait for a bit until node 7 is clear again.
In general MAPF, you have multiple robots occupying one node at
a time and they each have a specific node as their intended destina-
tion28. This is slightly different from our problem, where each weight
in p can potentially reach any other destination in q. So one has to
determine, before running MAPF, which u ∈p should go to which
v ∈q. One solution is to simply use the same strategy we used for
single linkage in the non-optimized shortest path category: we look
for the shortest path length |Pu,v| carrying the largest possible weight
min(pu, qv).

<!-- p.691 -->
node vector distance
691
29 Julio E Godoy, Ioannis Karamouzas,
Stephen J Guy, and Maria Gini. Adap-
tive learning for multi-agent navigation.
In Int Conf on Autonomous Agents and
Multiagent Systems, pages 1577–1585. In-
ternational Foundation for Autonomous
Agents and Multiagent Systems, 2015
30 Jamie Snape, Jur Van Den Berg,
Stephen J Guy, and Dinesh Manocha.
The hybrid reciprocal velocity obstacle.
IEEE Transactions on Robotics, 27(4):
696–706, 2011
31 Glenn Wagner and Howie Choset. Sub-
dimensional expansion for multirobot
path planning. Artificial Intelligence, 219:
1–24, 2015
32 Andrew Dobson, Kiril Solovey, Rahul
Shome, Dan Halperin, and Kostas E
Bekris. Scalable asymptotically-optimal
multi-robot motion planning. In 2017
International Symposium on Multi-Robot
and Multi-Agent Systems (MRS), pages
120–127. IEEE, 2017
33 Hang Ma, TK Satish Kumar, and Sven
Koenig. Multi-agent path finding with
delay probabilities. In Thirty-First AAAI
Conference on Artificial Intelligence, 2017
34 Thayne T Walker, David M Chan, and
Nathan R Sturtevant. Using hierarchical
constraints to avoid conflicts in multi-
agent pathfinding. In Int Conf on
Automated Planning and Scheduling, 2017
35 Konstantin Yakovlev and Anton
Andreychuk. Any-angle pathfinding
for multiple agents based on sipp
algorithm. In Twenty-Seventh International
Conference on Automated Planning and
Scheduling, 2017
36 Thayne T Walker, Nathan R Sturte-
vant, and Ariel Felner. Extended
increasing cost tree search for non-unit
cost domains. In IJCAI, pages 534–540,
2018
37 Jiaoyang Li, Pavel Surynek, Ariel
Felner, Hang Ma, TK Satish Kumar, and
Sven Koenig. Multi-agent path finding
for large agents. In Proceedings of the
AAAI Conference on Artificial Intelligence,
volume 33, pages 7627–7634, 2019
38 Anton Andreychuk, Konstantin
Yakovlev, Dor Atzmon, and Roni
Sternr. Multi-agent pathfinding with
continuous time. In IJCAI, volume 19,
2019
Moreover, since in MAPF robots cannot be in the same node at
the same time, you still have a problem. Say that we assigned a
robot to go from u to v in our preprocessing. If pu̸ = qv, then either
u or v has some unallocated weight. Thus we would need to add
at least a second robot that can either start in u or terminate in v.
But this violates MAPF. The way we solve the issue is by running
a sequence of MAPF sessions. In each session, we attempt to move
all the weights that were left over during the previous session. We
keep running smaller and smaller sessions until all weights have
been allocated – which we can guarantee by normalizing either p or
q so that they sum to the same value, as we did in the non-optimized
solutions.
There are many algorithms to solve MAPF29,30,31,32,33,34,35,36,37,38,39,
each of them providing a different solution to NVD with our prepro-
cessing strategy.
1
4
6
7
3
2
5
8
Figure 47.11: Attempting to
find a pursue solution from
red nodes to green nodes. Blue
arrows show attempted moves.
Another variant to OTP is pursuit-evasion games. In these games,
we populate a space with a set of robots. Some robots are pursuers
and they aim at capturing the other robots, the evaders. In discrete
pursuit-evasion (DPE) we force the robots to move through the nodes
and edges of a graph, rather than in a Euclidean space40. Many
algorithms have been proposed to model different strategies and
constraints both on the pursuer and on the evader side.
One can see how it is possible to adapt DPE to solve our distance
problem. First, we set the pursuers as p and the evaders as q. Then
we run any DPE solving algorithm. Alternatively, both p and q
are sets of pursuers and try to capture each other, with no evasion.
Figure 47.11 is an example: here nodes 5 and 1 are trying to capture
each other. Every time pursuers capture each other, the one carrying
the min(pu, qv) weight disappears and the other one carries its own
weight minus min(pu, qv). The amount of time/moves it takes for all
weights to disappear is the distance between p and q. Since p and
q sum to the same value – either by normalization or by the usual
expansion strategy –, the system will terminate.
There are a number of solutions to DPE, satisfying a vast number
of different constraints41,42,43,44,45,46.

<!-- p.692 -->
692
the atlas for the aspiring network scientist
39 Minghua Liu, Hang Ma, Jiaoyang
Li, and Sven Koenig. Task and path
planning for multi-agent pickup and
delivery. In Int Conf on Autonomous
Agents and MultiAgent Systems, pages
1152–1160. IFAAMAS, 2019
40 Torrence D Parsons. Pursuit-evasion
in a graph. In Theory and applications of
graphs, pages 426–441. Springer, 1978
41 Saeed Akhoondian Amiri, Lukasz
Kaiser, Stephan Kreutzer, Roman Rabi-
novich, and Sebastian Siebertz. Graph
searching games and width measures
for directed graphs. In LIPIcs-Leibniz
International Proceedings in Informatics,
volume 30. Schloss Dagstuhl-Leibniz-
Zentrum fuer Informatik, 2015
42 Brian Alspach. Searching and
sweeping graphs: a brief survey. Le
matematiche, 59(1, 2):5–37, 2006
43 Fedor V Fomin and Dimitrios M
Thilikos. An annotated bibliography on
guaranteed graph searching. Theoretical
computer science, 399(3):236–245, 2008
44 Flaminia L Luccio. Intruder capture
in sierpinski graphs. In FUN, pages
249–261. Springer, 2007
45 Victor Gabriel Lopez Mejia, Frank L
Lewis, Yan Wan, Edgar N Sanchez,
and Lingling Fan. Solutions for
multiagent pursuit-evasion games on
communication graphs: Finite-time
capture and asymptotic behaviors. IEEE
Transactions on Automatic Control, 2019
46 Nicholas M Stiffler and Jason M
O’Kane. Pursuit-evasion with fixed
beams. In 2016 IEEE International
Conference on Robotics and Automation
(ICRA), pages 4251–4258. IEEE, 2016
47 David K Hammond, Pierre Van-
dergheynst, and Rémi Gribonval.
Wavelets on graphs via spectral graph
theory. Applied and Computational
Harmonic Analysis, 30(2):129–150, 2011
48 David I Shuman, Benjamin Ricaud,
and Pierre Vandergheynst. Vertex-
frequency analysis on graphs. Applied
and Computational Harmonic Analysis, 40
(2):260–291, 2016
49 Patric Hagmann, Leila Cammoun,
Xavier Gigandet, Reto Meuli, Christo-
pher J Honey, Van J Wedeen, and Olaf
Sporns. Mapping the structural core of
human cerebral cortex. PLoS biology, 6(7):
e159, 2008
50 Aliaksei Sandryhaila and Jose MF
Moura. Discrete signal processing on
graphs: Frequency analysis. IEEE Trans.
Signal Processing, 62(12):3042–3054, 2014
47.4
Graph Fourier Transform
There are other ways to solve the node vector distance problem in
networks that do not start either from shortest paths nor from a
generalization of Euclidean distances. They are generally linked to
the spectrum of the graph, since the spectrum can be used to describe
diffusion processes on the network, and the node vector distance is a
type of diffusion process.
In the signal processing literature, a common scenario is one
where the analyst has a battery of sensors, whose readings are corre-
lated with each other. In order to extract the actual signal ˆs from the
noisy and correlated signal data s, these relationships between sensor
outputs have to be taken into account. The relationships can be mod-
eled with a network G connecting related sensors. Then, the outputs
are smoothed using the Graph Fourier Transform ˆs = ΦTs47,48.
I explained what the Graph Fourier Transform is in Section 44.4.
For the purposes of this section, suppose that our signal – the vector
assigning each node to a value – is p. Then the corrected signal is
equal to: bp = ΦTp – remember that Φ is the matrix of L’s eigen-
vectors. With this transformation, bp tells us how much each of the
eigenvectors contributes to p. In other words, we are changing our
representation from the “spatial nodes” (p) to the “frequency modes”
(bp). We can now weight the modes so that we take into account the
topology of the graph. This is usually achieved by filtering the signal
in the spectral domain, multiplying it with the diagonal matrix of the
Laplacian’s eigenvectors Λ.
Once we apply this transformation to both p and q, we have
encoded G’s topology in the vectors. The Euclidean distance between
them is the node vector distance that we are looking for:
δp,q,G = Euclidean(pΛΦT, qΛΦT).
Note that this is not one, but a family of measures. One could
replace the Euclidean distance with any other off-the-shelf measure
(cosine, correlation, etc) to estimate the distance between the filtered
p and q, because they already contain G’s topology in their values.
These approaches can be used to establish the distance between
two different signals on a graph. However, this is but one of the ap-
plications of graph signal processing. Other scenarios include signal
cleaning49, frequency analysis50, sampling51, interpolation52, and
trend filtering53, to cite a few. This also means that the transforma-
tion proposed here might not be the optimal one, and it is for sure
not the only one.
