# X Communities > Graph Partitions > Stochastic Blockmodels

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 492-496. Cite as [Atlas/265_stochastic_blockmodels.md p.N].

<!-- p.492 -->
492
the atlas for the aspiring network scientist
14 Satu Elisa Schaeffer. Graph clustering.
Computer science review, 1(1):27–64, 2007
15 Michele Coscia, Fosca Giannotti,
and Dino Pedreschi. A classification
for community discovery methods in
complex networks. SADM, 4(5):512–546,
2011
16 Fragkiskos D Malliaros and Michalis
Vazirgiannis. Clustering and community
detection in directed networks: A
survey. Physics Reports, 533(4):95–142,
2013
17 Nguyen Xuan Vinh, Julien Epps, and
James Bailey. Information theoretic
measures for clusterings comparison:
Variants, properties, normalization and
correction for chance. J. Mach. Learn. Res,
11(Oct):2837–2854, 2010
18 Vinh-Loc Dao, Cécile Bothorel, and
Philippe Lenca. Estimating the similarity
of community detection methods
based on cluster size distribution.
In International Workshop on Complex
Networks and their Applications, pages
183–194. Springer, 2018b
19 Vinh-Loc Dao, Cécile Bothorel, and
Philippe Lenca. Community structure:
A comparative evaluation of community
detection methods. arXiv preprint
arXiv:1812.06598, 2018a
20 Amir Ghasemian, Homa Hossein-
mardi, and Aaron Clauset. Evaluating
overfit and underfit in models of net-
work community structure. TKDE,
2019
21 Paul W Holland, Kathryn Blackmond
Laskey, and Samuel Leinhardt. Stochas-
tic blockmodels: First steps. Social
networks, 5(2):109–137, 1983
the concept of network communities came to be as we intend it today.
Later chapters will complicate the picture. Buckle up, this is going to
be a wild ride.
35.1
Stochastic Blockmodels
Classical Community Definition
When people started mapping complex systems as networks, they
realized that the edges didn’t distribute randomly across nodes. We
already saw that deviating from random expectation is a source of
interest when we talked about degree distributions (Section 9.2).
On top of the rich-get-richer effect, researchers realized that edges
distributed unevenly among different groups of nodes. Especially,
but not only, in social networks, there were lumps of connections,
separated by very sparse areas.
The ideal scenario is something resembling Figure 35.1(a). The nat-
ural next step was trying to see if we could separate these lumps of
connections into coherent groups: communities. This created the first
and most commonly accepted definition of a network community:
Communities are groups of nodes densely connected to each other and
sparsely connected to nodes outside the community.
I would call this the classical definition of a network community.
This definition can be attacked and deconstructed from multiple
parts but, for now, let’s accept it. Note that, for now, we assume that
a node can only be part of a single community. We use the term
“partition” to refer to the assignment of nodes to their community.
(a)
(b)
Figure 35.1: (a) A representa-
tion of a classical ideal commu-
nity structure. I encode with
the node color the community
to which the node belongs. (b)
The adjacency matrix of (a).
In the early community discovery days21 – before we even had
coined the term “community” –, the main approach was using
stochastic blockmodels. We already introduced them in Section

<!-- p.493 -->
graph partitions
493
22 Gary King. Unifying political method-
ology: The likelihood theory of statistical
inference. University of Michigan Press,
1998
23 Edwin T Jaynes. Probability theory: The
logic of science. Cambridge university
press, 2003
18.2 as a method to generate a synthetic graph. How do we apply
them to the problem of finding communities? The first step in our
quest is changing the perspective over the graph from Figure 35.1.
Figure 35.1(b) shows you its corresponding adjacency matrix. The
diagonal blocks are the ones referred by the name “blockmodel”.
Maximum Likelihood
(a)
(b)
Figure 35.2: (a) An observed
adjacency matrix. (b) A possible
SBM representation, darker
cells indicate edges with higher
probability. Finding the most
likely (b) explaining (a) is the
task of SBM-based community
detection.
What we want to do now is to find the SBM model that most
accurately reconstructs the adjacency matrix in Figure 35.1(b). To do
so, we will need to plant a community structure in the SBM model.
If the resulting network is similar to the original one, it is very likely
that the partition we planted corresponds to the “real” partition in
the original graph. As the vignette in Figure 35.2 shows, we do so
by employing the principle of maximum likelihood22,23 – for details
about the likelihood function, see Section 4.3. I’m going to give you a
very incomplete and simplified view of what that means, prompting
you to read more if you’re interested in the topic.
Maximum likelihood estimation means to estimate the parame-
ters of a model that are more likely to generate your observed data.
Suppose that you have your parameters in a vector θ. The likelihood
function L tells you how good of a job you made using θ to approx-
imate your observed adjacency matrix A. In practice, you’re after
those special parameters ˆθ such that L ˆθ,A is maximum. Mathemati-
cally:
ˆθ = arg max
θ∈Θ
Lθ,A,
where Θ is the space of all possible parameters, and A is your
given adjacency matrix.
So let’s make an extremely simplified example of what that means
when using SBM to find communities. This sketched example has
a planted partition, only two parameters, and it exclusively focuses
on the simplest definition of community – the one I gave you earlier:

<!-- p.494 -->
494
the atlas for the aspiring network scientist
simple non-overlapping assortative communities. I’m imposing these
limitations for pedagogical purposes: in reality, SBMs are much more
powerful than this.
(a)
(b)
Figure 35.3: (a) A network with
a disassortative community
structure. (b) A possible disas-
sortative SBM representation,
darker cells indicate edges with
higher probability.
I already mentioned in Section 18.2 why: SBM can find disassorta-
tive communities, communities in which the nodes tend to connect
to their community mates less than chance. The classical definition
I gave you earlier is only for assortative communities. You can com-
pare the disassortative community structure from Figure 35.3(a)
with the classical assortative one in Figure 35.1(a). SBMs don’t break
a sweat in this scenario: you can simply flip the parameters and –
presto! – you switch from the classical model in Figure 35.2(b) to the
disassortative model in Figure 35.3(b). I haven’t even started explain-
ing you the first community discovery method and we already found
the first hole in the classical definition!
However, let’s take it slow. To understand the SBM basics it is bet-
ter to start with a cartoonishly simplified example and then introduce
the features you can add to SBMs every time it’ll be relevant in the
book.
As mentioned, in the simplest SBM, we only have three param-
eters. The first two are the probabilities of two nodes connecting if
they are – or are not – in the same community: θ1 and θ2, respectively.
The third (hyper)parameter θ3 is the planted partition: it contains all
node pairs that are in the same community.
Let’s have the simplest possible L function. Let’s define a helper
variable defined for a pair of nodes:
lθ,A,u,v =













θ1 −1,
if Auv = 1 and (u, v) ∈θ3
θ2 −1,
if Auv = 1 and (u, v)̸ ∈θ3
−θ1,
if Auv = 0 and (u, v) ∈θ3
−θ2,
if Auv = 0 and (u, v)̸ ∈θ3.
In practice, if two nodes are connected, we subtract one from their

<!-- p.495 -->
graph partitions
495
24 Arthur P Dempster, Nan M Laird,
and Donald B Rubin. Maximum
likelihood from incomplete data
via the em algorithm. Journal of
the Royal Statistical Society: Series B
(Methodological), 39(1):1–22, 1977
25 Brian Karrer and Mark EJ Newman.
Stochastic blockmodels and community
structure in networks. Physical review E,
83(1):016107, 2011
26 Tiago P Peixoto. Efficient monte carlo
and greedy heuristic for the inference of
stochastic block models. Physical Review
E, 89(1):012804, 2014a
probability of connections in the SBM – since θ1 > θ2, this means
we reward the case in which we put the two nodes in the same
community. If they are not, we penalize ourselves proportionally to
how sure we were they were connected: in this case we get the lowest
penalty if we assumed them not being in the same community.
Then, we go over every node pair to check whether we assigned
a high probability of edge existence to two nodes that were indeed
connected, and we aggregate the scores:
Lθ,A = ∑
u,v∈A
lθ,A,u,v.
Let’s fix θ1 = 1 and θ2 = 0.01 for simplicity, since we’re only
interested in the partition (θ3). If we apply L to the perfect partition,
the one following the colors in Figure 35.1(a), we get Lθ,A = −8.78
(I’m ignoring the diagonal because I don’t allow self loops). Why?
We get zero contribution from the blocks in the diagonal, since
they’re fully connected and also in the same community (case 1
in the formula). We get 4 × (θ2 −1) contribution from the edges
connecting nodes in different communities (case 2 in the formula)
– note that I don’t double count because I assume the network is
undirected. We get zero contribution from case 3, as there are no
disconnected nodes that we put in the same community. Finally, we
get 482 × −θ2 contribution from the 482 disconnected node pairs in
different communities (case 4).
Any other partition would return a lower likelihood. For instance,
having only two communities, each fully including two blocks, has
(following the four cases): Lθ,A = 0 + (2 × (θ2 −1)) + (160 × −θ1) +
(322 × −θ2) = −165.2.
One of the problems of this approach is that the space of all pos-
sible partitions (θ3) is huge. How do we know which one is best?
Besides, how do we even know what’s the correct number of commu-
nities? A reliable way to estimate maximum likelihoods in presence
of unknowns such as these, is the Expectation Maximization algo-
rithm24.
Note that here I showed you an intuitive, but cartoonish, likeli-
hood function. This will fail in most, if not all, real world networks.
There are smarter alternatives out there, taking into account the
degree distributions25, and more that we will see in later chapters.
There are also better heuristics to find the best partition26.
Don’t be deceived by the fact that the SBM approach I just de-
scribed is clunky. I introduced it as a historic approach because it
was the one used by sociologists before the network science renais-
sance of the late nineties. However, as I mentioned, SBMs are more
sophisticated than this.

<!-- p.496 -->
496
the atlas for the aspiring network scientist
27 Ulrike Von Luxburg. A tutorial
on spectral clustering. Statistics and
computing, 17(4):395–416, 2007
28 Mark EJ Newman. Finding commu-
nity structure in networks using the
eigenvectors of matrices. Physical review
E, 74(3):036104, 2006a
Many community detection methods use different approaches, and
some can be shown as equivalent to SBMs. One such key algorithm is
modularity maximization. However, since this is closely related with
evaluating the quality of a partition, I’m going to defer presenting
modularity maximization methods to Section 36.1.
Another approach uses the spectrum of the graph27,28. Well-
separated communities will show large gaps in the eigenvalues. The
eigenvectors are simply a coordinate system that you can use to
place nodes in a multidimensional space and then use a standard
clustering algorithm to find communities, such as k-means. I already
covered the main concepts for this approach in Section 11.5, so I
won’t go into details here. Hereafter, we explore alternatives to the
problem of discovering communities.
35.2
Random Walks
A common approach for detecting communities looks at network
processes. Random walks (Chapter 11) are a popular choice. These
walks tell us a lot about the community structure of the network.
Consider the example in Figure 35.1(a). In the network, there are
eight “border nodes” with a connection to a different community, out
of 36 nodes. And only one edge out of nine they have points outside
the community. So we know that the probability for a random walker
to get out of the community it is visiting is very low.
Figure 35.4: A random walk
in a network with communi-
ties. The node color indicates
to which community a node
belongs. The arrows show each
step of the random walker. The
orange arrows are transitions
between nodes in the same
community. The brown arrow
is a transition between nodes in
different communities.
Appearing together in a random walk is a strong indication that
two nodes are in the same community. Figure 35.4 shows why. When
we perform our random walk, only one step out of the 13 we took
crossed communities. Let’s do some napkin math. The probability of
being a “border node” is 8/36 = 0.¯2. The probability of picking the
one edge going outside of the community if you are in a border node
is 1/9 = 0.¯1, because the node has degree nine and only one edge
