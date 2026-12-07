# X Communities > Community Evaluation > Modularity

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 511-518. Cite as [Atlas/274_modularity.md p.N].

<!-- p.511 -->
community evaluation
511
1 Mark EJ Newman. Modularity and
community structure in networks.
Proceedings of the national academy of
sciences, 103(23):8577–8582, 2006b
36.1
Modularity
As a Quality Measure
When it comes to functions evaluating the goodness of a commu-
nity partition using exclusively topological information, there is one
undisputed queen: modularity1. You shouldn’t be fooled by its popu-
larity: modularity has severe known issues that limits its usefulness.
We’ll get to those in the second half of this section.
Modularity is a measure following closely the classical definition
of community discovery. It is all about the internal density of your
communities. However, you cannot simply maximize internal density,
as the partition with the highest possible density is a degenerate one,
where you simply have one community per edge – two connected
nodes have, by definition, a density of one.
(a)
(b)
Figure 36.1: (a) A network
with a community structure.
The node colors represent the
community partition. (b) A
configuration model of (a), pre-
serving the number of nodes,
edges, and degree distribution.
The blue outline identifies the
nodes that were grouped in the
blue community in (a).
Modularity solves this issue by comparing the observed network
with a random expectation. For instance, consider the network in
Figure 36.1(a). If we were to create a randomized version of it, it’d
look like the graph in Figure 36.1(b). In Figure 36.1(b), each node
has the very same degree that it has on the left. However, the edges
are shuffled around. It is clear that this random network has no
community structure. The difference between the two networks is
that the communities of nine nodes have many more links inside
them that any grouping of nine nodes in Figure 36.1(b).
At an abstract level, modularity is the comparison between the
observed number of edges inside a community and the expected
number of edges. The expectation is based on a null model of a ran-
dom graph with the same degree distribution as the observed graph
(i.e. a configuration model, Section 18.1). In Figure 36.1, we see that
this number is positive: there are more edges in the community struc-
ture network than in its randomized version. The blue community

<!-- p.512 -->
512
the atlas for the aspiring network scientist
in Figure 36.1(a) contains 36 edges – all communities in the figure
do. Picking those nodes from Figure 36.1(b) results in finding only 17
edges among them.
The domain of the modularity function is thus defined between
+1 and −0.5, as Figure 36.2 shows. A positive modularity happens
when our partition finds nodes whose number of edges exceeds null
expectation. When expectation exactly matches the number of edges
in our community partition, modularity is zero. You can achieve
negative modularity by trying to group nodes together that connect
to each other less than chance. This can be a reasonable scenario: for
instance, if you have disassortative communities (see Section 30.2).
Note that, in the leftmost graph in Figure 36.2, nodes of the same
color do not connect with each other.
No community structure
Strong community structure
Disassortative community structure
-0.5
+1
0
Figure 36.2: The domain of
modularity, with example par-
titions returning a given value,
from −0.5 (disassortative com-
munities) to +1 (assortative
communities, the most common
case), passing via 0 (random
graph with no communities).
The question is: how do we build this expectation, mathemat-
ically? This boils down to estimating the connection probability
between any two nodes u and v. If this were a true random graph
(Gn,p) it’d be easy: the connection probability is p = 2|E|/|V|. But
we have the constraint of keeping the degree distribution. Each node
v has a number of connection opportunities equal to its degree. The
number of possible wirings we can make in the network is twice
the number of edges. In a configuration model, the probability of
connecting u and v is (kukv)/2|E|.
Now we have all we need to build the modularity formulation:
M =
1
2|E| ∑
u,v∈V

Auv −kvku
2|E|

δ(cv, cu),
where A is our adjacency matrix, and δ is the Kronecker delta: a
function return one if u and v are in the same community (cu = cv),

<!-- p.513 -->
community evaluation
513
2 Mark EJ Newman. Equivalence
between modularity optimization and
maximum likelihood methods for
community detection. Physical Review E,
94(5):052315, 2016a
3 Brian Karrer, Elizaveta Levina, and
Mark EJ Newman. Robustness of
community structure in networks.
Physical review E, 77(4):046119, 2008
zero otherwise.
Modularity’s formula is scary looking, but it ought not to be. In
fact, it’s crystal clear. Let me rewrite it to give you further guidance:
M =
1
2|E| ∑
u,v∈V

Auv −kvku
2|E|

δ(cv, cu),
which translates into: for every pair of nodes in the same commu-
nity subtract from their observed relation the expected number of
relations given the degree of the two nodes and the total number of
edges in the network, then normalize so that the maximum is 1.
Modularity and Stochastic Blockmodels are related. Optimizing
the community partition following modularity is proven to be equiv-
alent to a special restricted version of SBM2. Specifically, you need
to use the degree-correlated SBM – since it fixes the degree distribu-
tion just like the configuration model does (which is the null model
on which modularity is defined). Then, you must fix pin and pout
– the probabilities of connecting to nodes inside and outside their
community – to be the same for all nodes.
In general, you can use both to evaluate the quality of your par-
tition, but there are subtle differences. SBM is by nature generative:
it gives you connection probabilities between your nodes. Modu-
larity doesn’t. On the other hand, modularity has this inherent test
against a null graph which you don’t really have in SBMs. In fact,
you can easily extend modularity in such way that you can talk about
a statistically significant community partition, one that is sufficiently
different from chance3.
(a) M = 0.723
(b) M = 0.411
(c) M = 0
Figure 36.3: A network with a
community structure. The node
colors represent the community
partition. (a) Optimal partition.
(b) Sub optimal partition. (c)
Partition grouping all nodes in
the same community.
Modularity also gives us an intuition about whether a partition is
better than another, without the need of calculating the likelihood,
which is a more generic tool that was not developed with networks
in mind – in fact, I introduced it in Section 4.3. We can compare
partitions and see that a higher modularity implies a better partition,
as Figure 36.3 shows. Moving nodes outside the optimal partition
lowers modularity (compare the scores in the captions of Figures
36.3(a) and 36.3(b)). If we do not do community discovery and return

<!-- p.514 -->
514
the atlas for the aspiring network scientist
4 Mark EJ Newman. Fast algorithm
for detecting community structure in
networks. Physical review E, 69(6):066133,
2004c
5 Aaron Clauset, Mark EJ Newman, and
Cristopher Moore. Finding community
structure in very large networks. Physical
review E, 70(6):066111, 2004
6 Alex Arenas, Jordi Duch, Alberto
Fernández, and Sergio Gómez. Size
reduction of complex networks preserv-
ing modularity. New Journal of Physics, 9
(6):176, 2007
7 Azadeh Nematzadeh, Emilio Ferrara,
Alessandro Flammini, and Yong-Yeol
Ahn. Optimal network modularity for
information diffusion. Physical review
letters, 113(8):088701, 2014
8 Clara Pizzuti. Ga-net: A genetic
algorithm for community detection
in social networks. In International
conference on parallel problem solving from
nature, pages 1081–1090. Springer, 2008
9 Clara Pizzuti. A multiobjective genetic
algorithm to find communities in
complex networks. IEEE Transactions on
Evolutionary Computation, 16(3):418–430,
2012
10 Jordi Duch and Alex Arenas. Com-
munity detection in complex networks
using extremal optimization. Physical
review E, 72(2):027104, 2005
a single partition (Figure 36.3(c)), modularity will be equal to zero.
As a Maximization Target
As I mentioned earlier, modularity can be used in two ways. So far,
we’ve seen the use case of evaluating your partitions. You start from
a graph, you try two algorithms (or the same algorithm twice) and
you get two partitions. The one with the highest modularity is the
preferred one – see Figure 36.4(a).
CD1
CD2
M(CD1) > M(CD2)
CD1 is better than CD2
(a)
Merge best pair
M increases?
Yes
No
(b)
Figure 36.4: (a) The workflow of
using modularity as a quality
criterion for your partitions. (b)
The workflow of using modu-
larity as an optimization target
to find the best community
partition.
The alternative is to directly optimize it: to modify your partition
in a smart way so that you’ll get the highest possible modularity
score – see Figure 36.4(b). For instance, your algorithm could start
with all nodes in a different community. You identify the node pair
which would contribute the most to modularity and you merge it in
the same community. You repeat the process until you cannot find
any community pair whose merging would improve modularity4,5.
Most approaches following this strategy return hierarchical commu-
nities, recursively including low level ones in high level ones, and I
cover them in detail in Chapter 37.
But there are other ways to optimize modularity. One strategy
is to progressively condense your network such that you preserve
its modularity6. Or using modularity to optimize the encoding of
information flow in the network, bringing it close to the Infomap
philosophy7. Another approach is using genetic algorithms8,9 or
extremal optimization10: an optimization technique similar to genetic
algorithms, which optimizes a single solution rather than having a
pool of potential ones.
Other approaches include, but are not limited to:

<!-- p.515 -->
community evaluation
515
11 Bowen Yan and Steve Gregory.
Detecting communities in networks
by merging cliques. In 2009 IEEE
International Conference on Intelligent
Computing and Intelligent Systems,
volume 1, pages 832–836. IEEE, 2009
12 Philipp Schuetz and Amedeo Caflisch.
Efficient modularity optimization by
multistep greedy algorithm and vertex
mover refinement. Physical Review E, 77
(4):046112, 2008
13 Roger Guimera and Luis A Nunes
Amaral. Functional cartography of
complex metabolic networks. nature, 433
(7028):895, 2005
14 Jörg Reichardt and Stefan Bornholdt.
Statistical mechanics of community
detection. Physical Review E, 74(1):016110,
2006
15 Vincent A Traag and Jeroen Brugge-
man. Community detection in networks
with positive and negative links. Physical
Review E, 80(3):036115, 2009
16 Alex Arenas, Alberto Fernandez, and
Sergio Gomez. Analysis of the structure
of complex networks at different
resolution levels. New journal of physics,
10(5):053039, 2008b
17 Paul Expert, Tim S Evans, Vincent D
Blondel, and Renaud Lambiotte. Uncov-
ering space-independent communities
in spatial networks. Proceedings of the
National Academy of Sciences, 108(19):
7663–7668, 2011
18 Elizabeth A Leicht and Mark EJ
Newman. Community structure in
directed networks. Physical review letters,
100(11):118703, 2008
• Progressively merging cliques, under the assumption that a clique
is a structure that has the highest possible modularity11;
• Performing the merging of communities I describe earlier allowing
multiple communities to merge at the same time and then refining
the results by allowing single nodes to move at the end12;
• Using simualted annealing13, integrated by using spinglass dy-
namics14. This technique can also take into account whether your
network is signed15 – i.e. it has positive and negative connections
(see Section 7.2), a special and simpler case of multilayer commu-
nity discovery, which I’ll cover in details in Chapter 40;
• Using Tabu search, another optimization technique related to simu-
lated annealing and working mostly using local information16;
• Even including geospatial terms in the definition, when your
nodes live into an actual geometric space17.
As you can gather from the number of references, we network
folks really like to optimize our modularities.
Expanding Modularity
Unfortunately, modularity is not the end-all be-all of community
detection as it initially appeared to be. There are several issues with
it. We start by looking at the less problematic – but still annoying –
ones. If you go back to the formula, you’ll recognize that it is a little
bit too simple.
The standard definition of modularity works exclusively with
undirected, unweighted, disjoint partitions. We’ll take care about
extending modularity to cover the overlapping case in Chapter 38.
For now, let’s see what we can do when our graphs have directed
edges and/or weighted ones.
The most straightforward way to extend modularity when your
graphs have directed edges is simply modifying your expected
number of edges between two nodes18. If in the undirected case we
simply used the degree for both nodes u and v, now we have to use
their in- and out-degree alternatively. So the expectation turns from
(kukv)/2|E| into (kin
u kout
v )/|E| for the v →u edges. Modularity thus
becomes:
M =
1
2|E| ∑
u,v∈V

Auv −kout
v kin
u
|E|

δ(cv, cu).
Since we’re here, why stopping at directed unweighted graphs?
Let’s add weights! Say that the (u, v) edge has weight wuv, and that
wout
u
is the sum of all edge weights originating from u (with win
u
defined similarly for the opposite direction). Then:

<!-- p.516 -->
516
the atlas for the aspiring network scientist
19 Roger Guimerà, Marta Sales-Pardo,
and Luís A Nunes Amaral. Module
identification in bipartite and directed
networks. Physical Review E, 76(3):036102,
2007
20 Youngdo Kim, Seung-Woo Son, and
Hawoong Jeong. Finding communities
in directed networks. Physical Review E,
81(1):016103, 2010
21 Roger Guimera, Marta Sales-Pardo,
and Luís A Nunes Amaral. Modularity
from fluctuations in random graphs and
complex networks. Physical Review E, 70
(2):025101, 2004
22 Santo Fortunato and Marc Barthelemy.
Resolution limit in community detec-
tion. Proceedings of the National Academy
of Sciences, 104(1):36–41, 2007
23 Amir Ghasemian, Homa Hossein-
mardi, and Aaron Clauset. Evaluating
overfit and underfit in models of net-
work community structure. TKDE,
2019
M =
1
2|E| ∑
u,v∈V

wuv −wout
v win
u
∑
u,v∈V
wuv

δ(cv, cu).
Note that this simple move makes optimizing modularity a tad
more complicated – you should check out the original paper to see
why.
This is all well and good, since there aren’t competing definitions
of directed/weighted modularity. What’s that? I’m being told there
are. Oh boy. For instance, an alternative is to look at a directed
network as if it were a bipartite network19, where each node v can be
seen as two nodes vin and vout.
It has also being pointed out that, while this generalized modular-
ity gives out different results than the standard modularity, it actually
doesn’t really distinguish the u →v and v →u cases very well20.
In this case, the proposed solution is to use the PageRank of nodes
u and v as an expectation of their connection strength. And, once
you do that, you open the floodgates of hell, as any directed measure
can be now used to determine your expectation, generating hun-
dreds of different modularity versions, each with its own community
definition.
Known Issues
But the issues raised so far are only child’s play. Let’s take a look
at the real problematic stuff when it comes to modularity. There are
three main grievances with modularity. The first is that random
fluctuations in the graph structure and/or in your partition can
make your modularity increase21. However, I already mentioned that
modularity can be extended to take care of statistical significance.
A harder beast to tame is the infamous resolution limit of modu-
larity. To put it bluntly, modularity has a preferred community size,
relative to the size of the graph. This means that a partition that a
human would consider the natural partition of the network could
be rejected by modularity maximization as it is not at the preferred
resolution22. Empirically, it has been shown that modularity maxi-
mization approaches tend to find
p
|E| communities in the network
– a number of communities that seems to be common for many other
partitioning algorithms23.
For instance, consider the network and partition in Figure 36.5
(top). Modularity is positive, thus this is a good partition. However,
the partition to the bottom of Figure 36.5 is better, even if a human
would probably disagree. This is because, when we have small
communities relative to the number of the edges of the network,

<!-- p.517 -->
community evaluation
517
M = 0.532
M = 0.535
Figure 36.5: The resolution limit
of modularity. For the same
network, I propose two differ-
ent partitions in communities,
using the node color.
24 Alex Arenas, Alberto Fernandez, and
Sergio Gomez. Analysis of the structure
of complex networks at different
resolution levels. New journal of physics,
10(5):053039, 2008b
25 Jianbin Huang, Heli Sun, Yaguang
Liu, Qinbao Song, and Tim Weninger.
Towards online multiresolution commu-
nity detection in large-scale networks.
PloS one, 6(8):e23829, 2011a
for modularity it is better to merge them, even if they are clearly
and intuitively distinct. This is the resolution limit of modularity:
it accepts partitions only of a comparable size with the size of the
network.
Mathematically speaking, it’s not too hard to extend modularity
so that it can work at multiple resolutions. The common strategy is
to add a resolution parameter24,25. This can be interpreted as adding
a bunch of self-loops to each node, such that the number of edges in
a small community can still be considerable, due to the presence of
such self loops. However, now you’re not only optimizing modularity,
you also have to search for the optimal value of this parameter. Uff.
This can get really tricky. Consider Figure 36.6 as another example.
Here we have a ring of cliques, a classical caveman model. How
would you partition this network? It seems natural to just have one
community per clique. Silly human, modularity says, the best partition
is instead merging two neighboring cliques. You look at modularity,
puzzled by this sentence. But she is not done: however, we could also
put random clique pairs in the same community, even if they’re not adjacent.
That’s a good partition as well.
Go home, modularity, you now say, you’re drunk.
Intuitive → M = 0.902
Best → M = 0.904
Rnd Pairs → M = 0.888
Figure 36.6: A ring of cliques,
showing another side of the
resolution limit problem of
modularity.

<!-- p.518 -->
518
the atlas for the aspiring network scientist
26 Michael T Schaub, Jean-Charles
Delvenne, Sophia N Yaliraki, and
Mauricio Barahona. Markov dynamics
as a zooming lens for multiscale
community detection: non clique-like
communities and the field-of-view limit.
PloS one, 7(2):e32210, 2012a
27 Benjamin H Good, Yves-Alexandre
De Montjoye, and Aaron Clauset. Perfor-
mance of modularity maximization in
practical contexts. Physical Review E, 81
(4):046106, 2010
28 Andrea Lancichinetti and Santo
Fortunato. Limits of modularity
maximization in community detection.
Physical review E, 84(6):066122, 2011
29 Pan Zhang and Cristopher Moore.
Scalable detection of statistically
significant communities and hierarchies,
using message passing for modularity.
Proceedings of the National Academy of
Sciences, 111(51):18144–18149, 2014
Joking aside, this is related to another well known problem of
modularity: the field of view limit26. Modularity cannot “see” long
range communities. If your communities are very large and span
across multiple degrees of separation, modularity will overpartition
them. This means that, if a proper community has nodes whose
shortest connecting path is more than a few edges long, you might
end up splitting them in different groups. This field of view limit is
shared with other community discovery approaches using Markov
processes (random walks). Even vanilla Infomap tends to overparti-
tion such communities. In fact, in the paper I cited in this paragraph,
the authors show how you could interpret the modularity formula as
a one-step Markov process.
All of this is to say that optimizing modularity is NP-hard and the
heuristics have a hard time finding the best partitions because the
space of possible solutions is crowded by high values that look very
different. This is the third grievance with modularity: the degeneracy
of good solutions27,28. It’s easy to get stuck in local maxima even
when the partition you’re returning makes no sense. A classical
solution is to summon consensus clustering29 – we saw it in Section
35.6. Hopefully, strategies based on perturbation will converge to
different local maxima, and the mistakes will cancel each other out,
leading you to a global maximum.
36.2
Other Topological Measures
Given these issues, it’s no wonder that researchers have looked
elsewhere for alternative quality measures. The ones I’m mentioning
are by no means perfect, and they have been scrutinized less than
modularity, so the absence of known issues should be taken with a
grain of salt.
The likelihood measure introduced for SBMs is an obvious can-
didate as modularity alternative, and I wrote about it in details in
Section 35.1. The obvious downside here is that it needs your com-
munity partition to be a “generative” one: it has to give you a model
of connection probabilities among nodes. Without that, you cannot
estimate how likely your model is to generate the observed network.
There is also a quality measure lurking behind Infomap (Section
35.2). The “code length” Infomap is trying to minimize is the number
of bits you need to encode the random walks using your partition.
There is, in principle, no issue in generating a community partition
using something else than Infomap, and then testing it with code
length. Thus that is also a valid quality measure. You have to be
careful, because the standard code length is not normalized. Two net-
works with different sizes in number of nodes will have a different
