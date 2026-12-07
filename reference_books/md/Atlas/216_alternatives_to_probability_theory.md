# VIII The Hairball > Uncertainty & Measurement Error > Alternatives to Probability Theory

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 408-410. Cite as [Atlas/216_alternatives_to_probability_theory.md p.N].

<!-- p.408 -->
408
the atlas for the aspiring network scientist
39 Salma Ben Dhaou, Mouloud
Kharoune, Arnaud Martin, and
Boutheina Ben Yaghlane. A belief
approach for detecting spammed
links in social networks. In Interna-
tional Conference on Agents and Artificial
Intelligence, 2019
40 Sabrine Mallek, Imen Boukhris, Zied
Elouedi, and Eric Lefèvre. Evidential
link prediction in social networks based
on structural and social information.
Journal of computational science, 30:
98–107, 2019
41 Tiago Simas and Luis M Rocha.
Distance closures on complex networks.
Network Science, 3(2):227–268, 2015
42 Behnaz Moradabadi and Moham-
mad Reza Meybodi. Link prediction in
fuzzy social networks using distributed
learning automata. Applied Intelligence,
47:837–849, 2017
43 Ren-Jie Hu, Qing Li, Guang-Yu
Zhang, and Wen-Cong Ma. Centrality
measures in directed fuzzy social
networks. Fuzzy Information and
Engineering, 7(1):115–128, 2015
44 Baoding Liu. Uncertainty theory.
Springer, 2010
45 Yuan Gao, Lixing Yang, and Shukai
Li. Uncertain models on railway
transportation planning problem.
Applied Mathematical Modelling, 40(7-8):
4921–4934, 2016b
46 Yuhong Sheng and Xuehui Mei.
Uncertain random shortest path
problem. Soft Computing, 24:2431–2440,
2020
work already has a surprisingly high number of possible subgraphs.
However, Figures 28.11(b-d) shows a subset of them, and it also
shows that the probabilities of these patterns existing goes down
quite dramatically with their size (also discussed in Section 28.3).
A larger pattern has a strictly lower probability of existing than a
smaller pattern – basically the product of all its edges’ probabilities,
if these probabilities are all independent. If you say that you only
want patterns with 25% probability of existing or more, the number
of potential subgraphs you need to check in Figure 28.11(a) becomes
more sane.
28.4
Alternatives to Probability Theory
As I discuss in Chapter 2, probability theory is not the only game in
town when confronted with uncertainty. One could use Dempster-
Shafer’s theory of evidence (DST) or fuzzy logic (Section 2.8 – go
back and refresh your understanding of these two approaches, or
the rest of this section won’t make much sense). DST has been used
to classify39 and predict40 edges. Besides shortest path distance41
– as we will see in a moment – fuzzy logic has also been applied to
the problem of link prediction42 and to estimate the centrality of
nodes43. There is also uncertainty theory44, which has been used for
transportation planning45 and shortest paths46, but I won’t treat it
here.
For the sake of simplicity, I’ll focus on how DST and fuzzy logic
will represent a problem differently than probability theory and
lead to different results. I’ll limit the discussion to the estimation
of the path distance between two nodes. Figure 28.12 shows three
representations of the same network with uncertain edge weights. So
what is the distance between nodes 1 and 3 – counting the weights of
the edges?
Let’s start with probability theory – Figure 28.12(a). There are
four possible worlds out there: both weights could be 1 (with p =
0.2 × 0.5 = 0.1), then they could be 1-2 (with p = 0.2 × 0.5 = 0.1), 2-1
(with p = 0.8 × 0.5 = 0.4), or both 2 (with p = 0.2 × 0.5 = 0.4). So
probability theory will tell you that the distance between node 1 and
node 3 has a probability distribution: it could be 2 with p = 0.1, it
could be 3 with p = 0.5, or it could be 4 with p = 0.4. Splendid.
Onto DST, then. Looking at Figure 28.12(b) we see that we now
have also to deal with the fact that we might not be able to prove
that the edge weight is either 1 or 2. We know those are the only
two possibilities, though, so we need to estimate the belief and
plausibility of the weight being 2 – for brevity’s sake I’ll do the math
only for the first edge. The Belief of the 1, 2 edge having weight 2 is

<!-- p.409 -->
uncertainty & measurement error
409
47 Gabor Szucs and Gyula Sallai. Route
planning with uncertain information
using dempster-shafer theory. In 2009
International Conference on Management
and Service Science, pages 1–4. IEEE,
2009
48 Cerry M Klein. Fuzzy shortest paths.
Fuzzy sets and systems, 39(1):27–41, 1991
0.6 – equal to its Mass since this set has no subsets. The Plausibility
is 1 −Belie f (1) = 0.85. Following the literature47, we can define the
edge bounds as follows: 1 + [1 × 0.6, 1 × 0.85] = [1.6, 1.85] – i.e. the
minimum weight we think the edge has is 1.6 and the maximum is
1.85.
{.5,.5}
{.2,.8}
3
2
1
(a)
{.15,.6, .25}
{.35,.35,.3}
1
2
3
(b)
{.5,.5}
{.2,.8}
3
2
1
(c)
Figure 28.12: The edge labels
represent the uncertain edge
weights, using different mod-
els. (a) Probability theory: the
probability of the edge being of
weight 1 and 2. (b) DST: Mass
values of edge weights {1}, {2},
and {1, 2}. (c) Fuzzy logic: de-
gree of belonging to the classes
of weight 1 and 2.
Why did we aggregate this way? As I mentioned, we take for
granted that the edge weight must be at least 1, so that’s why we
start with “1+”. Then, Belief(2) – which is 0.6 – tells us how much we
can prove there is an additional cost of 1. So the total cost cannot be
anything less than 1.6. Belief(1), instead, tells us how much we can
prove the edge weight is not 2 (0.15) which means we can prove that
the weight cannot be any higher than 1.85.
Applying the same reasoning to the 2, 3 edge leads us with an
interval of [1.35, 1.65]. The final cost of the full path must then be
within the interval [1.6, 1.85] + [1.35, 1.65] = [2.95, 3.5]. Our available
evidence tells us that the path costs at least 2.95 to traverse, but not
more than 3.5.
Just like with DST and probability theory, there are multiple ways
to use fuzzy logic48, so here I’ll just pick one as an example of the
different results different framework can give. Since the edge weights
are fuzzy, the length of the shortest path 1 →2 →3 is fuzzy as well.
It can belong to three classes: length 2 (if both edges have weight 1),
length 3 (if one edge has weight 2), and length 4 (when both edges
have length 2). To find out to which degrees the path belongs to these
length classes we need to work backwards. First we ask the distance
of 3 with itself, which can only be 0, by definition.
Then we need the distance between node 2 and node 3, which
is 1 with degree 0.5 and 2 with degree 0.5 – because those are the
classes of the 2, 3 edge and node 3 contributes zero. We write this as
{1/0.5, 2/0.5}.
We apply the same reasoning to get the length of 1 →2 →3.
The 1, 2 edge contributes {1/0.2, 2/0.8} to what we already had from
the edge 2, 3. We need to add up all the possible combinations and
taking the minimum belongings. The path can be of length 2 only
if both edges weights are 1, so its belonging in the minimum of the
two (see Section 2.8) which is 0.2. The path can be of length 3 if the
weights are either 2 −1 (which is min(0.8, 0.5) = 0.5) or 1 −2 (which
is min(0.2, 0.5) = 0.2). In fuzzy logic, we need to take the maximum
between the two, which is 0.5. Finally, to be of length 4 both edges
need to belong to the weight 2 class, and that’s min(0.8, 0.5) = 0.5. So

<!-- p.410 -->
410
the atlas for the aspiring network scientist
the final result is {2/0.2, 3/0.5, 4/0.5}.
As you can see the three theories give three very different results.
The differences are not only quantitative, but also qualitative: you get
results that are truly incompatible with each other – a distribution, an
interval, a set of classes.
28.5
Summary
1. Network data is not immune to measurement error. There could
be missing or extra edges/nodes, and incorrectly reported features
such as edge direction, weight, or any sort of edge/node attribute.
2. To correct measurement errors you need to have a model of your
errors. If you know the type of errors you are getting, then you can
use statistical methods to infer the most likely true value, based on
the measurements you observe. This, however, requires to measure
your network multiple times – which is unusual in network data.
3. One can sidestep the requirement of measuring the network mul-
tiple times by having an accurate model of the generating process
of the network. Then one can generate many synthetic versions
of the observed data, as if they were multiple measurements. The
downside being that one now has to have an accurate model of the
network, which can be tricky.
4. If one has data about the probability of existence of an edge, then
they can work directly with probabilistic networks – network
whose edges have probability values. To analyze them, one has to
create all the possible networks – which are 2|E| because each edge
can exist or not exist. Then they can calculate a measure of interest
in all possible worlds and average it with the probabilities of each
possible world.
5. Since there are so many possible worlds, there are specialized
techniques to reduce the computational complexity and estimate
the probability distribution of given network measures such as the
degree, betweenness centrality, connected components, and more.
6. One can work with alternative approaches to deal with uncer-
tainty and create different types of networks with uncertain data,
which will give different interpretations (and results) with the
same data.
28.6
Exercises
1. Consider the network at http://www.networkatlas.eu/exercises/
28/1/data.txt. This is an undirected probabilistic network with
