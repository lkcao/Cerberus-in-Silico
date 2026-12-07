# X Communities > Community Evaluation > Other Topological Measures

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 518-523. Cite as [Atlas/275_other_topological_measures.md p.N].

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

<!-- p.519 -->
community evaluation
519
30 Renaud Lambiotte, J-C Delvenne, and
Mauricio Barahona. Laplacian dynamics
and multiscale modular structure in
networks. arXiv preprint arXiv:0812.1770,
2008
31 J-C Delvenne, Sophia N Yaliraki,
and Mauricio Barahona. Stability of
graph communities across time scales.
Proceedings of the national academy of
sciences, 107(29):12755–12760, 2010
32 Jean-Charles Delvenne, Michael T
Schaub, Sophia N Yaliraki, and Mauri-
cio Barahona. The stability of a graph
partition: A dynamics-based framework
for community detection. In Dynamics
On and Of Complex Networks, Volume 2,
pages 221–242. Springer, 2013
33 Jure Leskovec, Kevin J Lang, and
Michael Mahoney. Empirical comparison
of algorithms for network community
detection. In WWW, pages 631–640.
ACM, 2010b
34 Jianbo Shi and Jitendra Malik. Nor-
malized cuts and image segmentation.
Departmental Papers (CIS), page 107,
2000
35 Ravi Kannan, Santosh Vempala, and
Adrian Vetta. On clusterings: Good, bad
and spectral. Journal of the ACM (JACM),
51(3):497–515, 2004
36 Jure Leskovec, Kevin J Lang, Anirban
Dasgupta, and Michael W Mahoney.
Statistical properties of community
structure in large social and informa-
tion networks. In Proceedings of the 17th
international conference on World Wide
Web, pages 695–704. ACM, 2008
37 Jure Leskovec, Kevin J Lang, Anirban
Dasgupta, and Michael W Mahoney.
Community structure in large networks:
Natural cluster sizes and the absence
of large well-defined clusters. Internet
Mathematics, 6(1):29–123, 2009
expected code lengths. Thus a better partition in a larger network
could have a worse (higher) code length than a bad partition in a
small network.
A direct evolution of modularity which aims at being a more
general version of it is stability30,31,32. In modularity, you see the
graph as static. Nodes u and v contribute to modularity only insofar
as they are directly connected or not. In stability, you see your graph
as a flow. You take into account the amount of time it would take to
reach u from v and vice versa. In practice, modularity is equivalent to
stability when you only look at immediate diffusion.
There’s a battery of other quality measures, conveniently grouped
in a review paper33. I’m going to cover a few here. In all cases, I use
a generic f (C) to refer to the function taking the community C as an
input and returning its evaluation of the quality of that community.
Conductance
The idea behind conductance is that communities should not be
conductive: whatever falls into – or originates from – them should
have a hard time getting out. In practice, this translates in comparing
the volume of edges pointing outside the cluster34,35,36,37. Here
we assume that C ⊆V is a set of nodes grouped in a community.
Mathematically speaking, let’s define two sets of edges. The first set
of edges, EC is the number of edges fully inside the community C.
That means EC = {(u, v) : u ∈C, v ∈C}. The second set of edges
is the boundary of C: the edges attached to one node in C and one
node outside C: EB,C = {(u, v) : u ∈C, v̸ ∈C}. We can now define
conductance as:
f (C) =
|EB,C|
2|EC| + |EB,C|.
Note that we want to minimize this function, namely we want
to find the partition of G such that the average conductance across
all communities is minimal. Figure 36.7 shows two examples of
communities with different levels of conductance.
Figure 36.7(a) (in red) is a low conductance community. It is a
clique of seven nodes, thus we know that |EC| = 7 × 6/2 = 21. It
has four edges in its boundary (|EB,C| = 4), which gives us 4/((2 ×
21) + 4) ∼0.087. Figure 36.7(b) (also in red), on the other hand, has a
higher conductance. Being a clique of five nodes, |EC| = 5 × 4/2 = 10.
From the figure we see that |EB,C| = 7, giving us a conductance of
7/((2 × 10) + 7) ∼0.26.
Note how conductance doesn’t care too much about internal
density, as one would expect from the classical definition. It cares,
instead, about external sparsity: making sure that the community

<!-- p.520 -->
520
the atlas for the aspiring network scientist
(a)
(b)
Figure 36.7: Two examples of
communities at different con-
ductance levels. I represent the
community as the node color.
In the text, I focus on the red
community.
38 Filippo Radicchi, Claudio Castellano,
Federico Cecconi, Vittorio Loreto,
and Domenico Parisi. Defining and
identifying communities in networks.
Proceedings of the National Academy of
Sciences, 101(9):2658–2663, 2004
is as isolated as possible from the rest of the network. Here, both
communities are cliques, the denset possible structure. But, since the
one in Figure 36.7(b) also has a lot of connections to the rest of the
network, the resulting conductance is almost three times higher than
the value we get from the community in Figure 36.7(a).
Finally, be aware that you cannot build a community discovery
algorithm that simply minimizes conductance – the same way you’d
try to maximize modularity. That is because there’s a trivial com-
munity with zero conductance: the one including all nodes in your
network.
Internal density
The other side of the conductance coin is the internal density mea-
sure. This is exactly what you’d think it is: how many edges are
inside the community over the total possible number of edges the
community could host38. Borrowing EC from the previous section:
f (C) =
|EC|
|C|(|C| −1)/2.
So you can see that, in this case, both communities in Figure 36.7
have an internal density of 1, since they’re cliques. Thus, internal
density is unable to distinguish between them, which we would like
since community Figure 36.7(b) is clearly “weaker”, given its high
number of external connections.
You can appreciate the paradoxical result of internal density by
looking at Figure 36.8. Here, one might be tempted to merge the red
and blue communities, since their nodes are so densely connected to
each other and to not much else. Yet, the red nodes are a 5-clique and
the blue nodes are a 4-clique, while the red and blue nodes are not a
9-clique. Thus, the best way to maximize internal density is to split
these clearly very related nodes.

<!-- p.521 -->
community evaluation
521
Figure 36.8: The best internal
density partition of this core
community. I encode the node’s
community with its color.
Neither conductance nor internal density fully capture the classical
definition of community discovery I provided in the previous chapter.
The definition wants communities to be both internally dense and
externally sparse. Each of the two measures only satisfies one of the
two requirements. Thus, if you’re using either of them to evaluate
your communities, you’re practically having a different definition of
what a community is.
Just like conductance, don’t try to blindly maximize internal
density, as you’re only going to find cliques in your networks.
Cut
Originally, we define the cut ratio as the fraction of all possible edges
leaving the community. The worst case scenario is when every node
in C has a link to a node not in C. There are |C| nodes in C and
(|V| −|C|) nodes outside C, so there can be |C|(|V| −|C|) such links.
Thus:
f (C) =
|EC,B|
|C|(|V| −|C|).
This is usually what gets minimized when solving the mincut
problem (Section 11.5). Again, this is a measure easy to game. That is
why we often modify it to be a “normalized” mincut:
f (C) =
|EB,C|
2|EC| + |EB,C| +
|EB,C|
2(|E| −|EC|) + |EB,C|.
The most attentive readers already noticed that the first term in
this equation is conductance. The second term is also a conductance
of sorts. If the first term is the conductance from the community to
the rest of the network, the second term is the conductance from
the rest of the network to the community. The two are not the same,
because the number of edges in C is |EC|, while the number of edges
outside C is |E| −|EC|.

<!-- p.522 -->
522
the atlas for the aspiring network scientist
39 Gary William Flake, Steve Lawrence,
C Lee Giles, et al. Efficient identification
of web communities. In KDD, volume
2000, pages 150–160, 2000
Out Degree Fraction
The out degree fraction (ODF), as the name suggests, looks at the
share of edges pointing outside the cluster. It follows a strategy
similar to conductance. The difference lies in a normalizing factor.
While conductance normalizes with the total number of edges in
the community, in the out degree fraction you normalize node by
node. In the original paper39, the authors present a few variants of
the same philosophy.
In the Maximum-ODF, you simply pick the node which has the
highest number of edges pointing outside the community (relative to
its degree) as your yardstick:
f (C) = max
u∈C
|(u, v) : v̸ ∈C|
ku
.
The idea here is that, in a good community partition, there
shouldn’t be any node with a significant number of edges point-
ing outside the community. We can tolerate if a node has a large
number of edges pointing out, only if the node is a gigantic hub with
a humongous degree ku.
Requiring that there is absolutely no node with a large out degree
fraction might be a bit too much. So we also have a relaxed Average-
ODF:
f (C) =
1
|C| ∑
u∈C
|(u, v) : v̸ ∈C|
ku
.
In this case, we’re ok if, on average, nodes tend not to connect
relatively much to neighbors outside the cluster. If there is one
node doing so, the presence of many other nodes without external
connections will overwhelm it.
Finally, Flake et al. in their paper propose a further variant of the
same idea:
f (C) =
1
|C||{u : u ∈C, |(u, v) : v ∈C| < ku/2}|.
For each node u in C, we count the number of edges pointing
outside the cluster. If it’s more than half of its edges, we mark the
node as “bad”, because it connects more outside the community than
inside. A node shouldn’t do that! The measure tells you the share of
bad nodes in C, which is something you want to minimize.
Figure 36.9 shows an example community, which we can use to
understand the difference between the various ODF variants. In the
Maximum-ODF, we’re looking for the node with the relative highest
out degree. That is node 1 as its degree is just three, and two of
those edges point outside the community. Thus, the Maximum-ODF

<!-- p.523 -->
community evaluation
523
2
3
1
Figure 36.9: An example of
community (in red).
40 Or so the classical definition of
community says. I already started
tearing it apart, and I’ll continue doing
so, but in this specific test you base
your assumption on this classical
definition. If you have a different
definition of community, don’t use this
test.
is f (C) = 2/3. Both nodes 2 and 3 have a higher out-community
degree, but they also have a higher degree and thus they don’t count
at all for the community quality. You can see how Maximum-ODF is
a blunt tool which disregards lots of information.
For Average-ODF we have (clockwise starting from node 1):
f (C) = (2/3 + 3/5 + 0 + 4/10 + 1/5 + 1/5 + 1/6)/7 ∼0.319.
This is awfully close, but not quite, conductance – which is 12/(2 ×
(13) + 12) ∼0.316. Finally, we only have two nodes with more links
going outside the community than inside: these are nodes 1 and 3.
Thus, Flake-ODF is f (C) = 2/7.
36.3
Link Prediction
If you have a temporal network, you gain a new way to test the
quality of your communities. After all, communities are dense areas
in the network, thus they tell you something about where you expect
to find new links. In a strong assortative community partition, there
are more links between nodes in the same community than between
nodes in different communities. Otherwise, your communities would
be weak – or there won’t be communities at all40.
Thus you can use your communities to have a prior about where
the new links will appear in your dynamic network. This sounds
familiar because it is: it is literally the definition of the link prediction
problem (Part VII). In this approach of community evaluation, you
use the community partition as your input. You use it to estimate the
likelihood of connection between any pair of nodes in the network,
and then you can design the experiment (Chapter 25) and use any
link prediction quality measure as your criterion to decide which
community partition is better. The higher your AUC, the better
looking your ROC curve, the better your partition is.
