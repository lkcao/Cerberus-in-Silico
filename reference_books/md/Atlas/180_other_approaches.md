# VII Link prediction > For Simple Graphs > Other Approaches

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 335-342. Cite as [Atlas/180_other_approaches.md p.N].

<!-- p.335 -->
for simple graphs
335
Rule
Conﬁdence
85%
45%
Figure 23.9: An example of link
prediction in GERM consider-
ing also node types. The node
color here represent the node’s
label.
14 Amir Ghasemian, Homa Hossein-
mardi, Aram Galstyan, Edoardo M
Airoldi, and Aaron Clauset. Stacking
models for nearly optimal link predic-
tion in complex networks. Proceedings of
the National Academy of Sciences, 117(38):
23393–23400, 2020
encode the fact that the attribute values 1 and 2 should be considered
“more similar” to each other than 1 and 1, 000. Extensions taking care
of these limitations might be possible, but I’m not aware of one.
This is not a function unique to GERM, though. Many link pre-
diction methods can be extended to take into consideration node
attributes as well. In fact, this is also a key ingredient in some net-
work generating processes. Node attributes are used, for instance,
when modeling exponential random graphs, as we saw in Section
19.2. In this case, differently than GERM, quantitative attributes
represent no issue.
23.7
Other Approaches
Link prediction is a vast subfield of network analysis. It is not quite
as vast as community discovery (Part X) is, but we’re not that far off.
I cannot give justice to all methods out there. I chose the ones for the
previous sections because they are the simplest and most didactic
examples that everyone knows. In this section, I group together the
most prominent examples of “all the rest”.
I don’t have the mental firepower to give you refined intuitions of
the following methods as I did so far. Thus this is going to be just a
big lump of concepts and formulas, necessarily superficial. If I did
it any other way, this would not be a network analysis book, but a
link prediction book. If you want to specialize in the field and really
understand all of these methods – and more! – please go and read
the review papers I cited at the beginning of the chapter, and a few
newer ones14. Understood? Good.
And now: God helps us all, we’re going in.
Graph Embeddings. This is a very big family of methods which
has blasted into scene recently – not only in link prediction, but in
network analysis as a whole. We’re going to see in details what a
“graph embedding” is in Chapter 42. For now, suffice to say that it

<!-- p.336 -->
336
the atlas for the aspiring network scientist
15 Muhan Zhang and Yixin Chen. Link
prediction based on graph neural
networks. In Advances in Neural
Information Processing Systems, pages
5165–5175, 2018
16 Lizi Liao, Xiangnan He, Hanwang
Zhang, and Tat-Seng Chua. Attributed
social network embedding. IEEE
Transactions on Knowledge and Data
Engineering, 30(12):2257–2270, 2018
17 Guoliang Ji, Shizhu He, Liheng Xu,
Kang Liu, and Jun Zhao. Knowledge
graph embedding via dynamic map-
ping matrix. In IJCNLP, pages 687–696,
2015
18 Théo Trouillon, Johannes Welbl,
Sebastian Riedel, Éric Gaussier, and
Guillaume Bouchard. Complex em-
beddings for simple link prediction.
International Conference on Machine
Learning (ICML), 2016
19 T Dettmers, P Minervini, P Stenetorp,
and S Riedel. Convolutional 2d
knowledge graph embeddings. In 32nd
AAAI Conference on Artificial Intelligence,
AAAI 2018, volume 32, pages 1811–1818.
AAI Publications, 2018
20 Leo Katz. A new status index derived
from sociometric analysis. Psychometrika,
18(1):39–43, 1953
is a way to represent a node as a vector of values. Depending on
how you construct this vector of values, you could argue that similar
nodes tend to connect to each other. On this basis, you can use any
vector similarity measure to predict links in your network.
This is a dumbed-down version of the general approach shared
by most of graph embedding link predictors. As you might expect,
this general template has been applied in multiple ways to tackle
different challenges. For instance, embeddings can feed their node
representation to a deep neural network15; they can easily go be-
yond purely structural methods, because node attributes are just
another entry in the vector that can be fed to a machine learning
framework16; finally, they have been used to predict relations in se-
mantic graphs17,18,19, which encode relationships between different
entities such as “king marries queen”.
The list goes on and on and it would deserve a specialized book
on the subject, but you get the picture so let’s move on.
Katz20. We already saw Katz’s name when we talked about cen-
trality (in Section 14.4). His idea of centrality was one where you get
a centrality contribution from your neighbors, their neighbors, the
neighbors of their neighbors, and so on. With each additional degree
of separation, Katz established a penalty: the farther away a node is,
the less it contributes to your centrality.
We can apply a similar strategy to derive our score(u, v). Two
nodes are strongly related if there are many short paths between
them. So one would calculate all paths between u and v and sum
their count. Of course, short paths contribute more because they
represent a closer relationship. Thus the formula would be something
like: score(u, v) =
∞
∑
l=1
αl|Pl
u,v|.
The assumption is that, the more short paths are between u and v,
the more the two nodes are related. This is regulated by the 0 < α <
1 parameter: a lower α penalizes long paths more – because they have
a high l. Here, α plays the exact same role it did in Katz centrality. If
we choose a very small α, the Katz score is practically equivalent to
counting common neighbors, as α2 ∼0.
Figure 23.10 shows an example of this correction, with longer
paths fading to almost no contribution.
Hitting Time. We all tried to forget the shenanigans of Section 11.3,
when I defined the hitting time: the expected number of steps it takes
for a random walker to reach v from u. Alas, we’re reminded of it
now, as there is a way to use Hu,v as a basis for score(u, v). After all,
if u and v have very low hitting times, doesn’t it mean that they are
very related, and thus likely to connect?

<!-- p.337 -->
for simple graphs
337
v
u
Figure 23.10: An example of the
Katz correction for using paths
as a score for link prediction.
The shade of blue of a path is
proportional to its contribution
to score(u, v), with darker paths
contributing more.
21 Glen Jeh and Jennifer Widom. Scaling
personalized web search. In Proceedings
of the 12th international conference on
World Wide Web, pages 271–279. Acm,
2003
The easiest way to use hitting time as a score is to simply negate
it (score(u, v) = −Hu,v) or negate the commute time (score(u, v) =
−(Hu,v + Hv,u)). For instance, in Figure 23.11, nodes 2 and 4 are more
likely to connect (score(2, 4) = −(H2,4 + H4,2) = −16) than nodes 1
and 5 (score(1, 5) = −(H1,5 + H5,1) = −32) because they are closer.
However, this has the problem of greatly favoring connections to
hubs, since their hitting times as destinations are quite low. Thus
some authors normalize them by multiplying Hu,v with the stationary
distribution of the target (score(u, v) = −Hu,vπv). Hubs have higher
stationary distribution values, thus they are penalized more.
5
4
1
3
2
(a)
(b)
Figure 23.11: (a) A chain of five
nodes. (b) The corresponding
hitting time matrix H.
Another problem of using Hu,v is that the hitting time might
increase even if u and v are nearby in the graph, simply because the
graph has many vertices and edges that can lead the random walkers
astray. To counteract this problem, a solution could be allowing the
random walker to restart from u. This is practically equivalent to
calculate the PageRank, with the difference that you fix the origin of
the random walker. For this reason, since you random walker has a
root (u), it is usually called “rooted PageRank”.
SimRank21. As the name suggests, SimRank is based on an idea of
node similarity. The more similar two nodes are, the more likely they
are to connect. Similarity here is defined recursively: two nodes are
similar if they are connected to similar neighbors. This is a definition
in line with the philosophy of the regular equivalence we saw in

<!-- p.338 -->
338
the atlas for the aspiring network scientist
22 Elizabeth A Leicht, Petter Holme, and
Mark EJ Newman. Vertex similarity in
networks. Physical Review E, 73(2):026120,
2006
23 Weiping Liu and Linyuan Lü. Link
prediction based on local random walk.
EPL (Europhysics Letters), 89(5):58007,
2010
Section 15.2. Thus, if we say that score(u, u) = 1, we can define all
other scores as:
score(u, v) = γ
∑
a∈Nu
∑
b∈Nv
score(a, b)
kukv
.
γ is a parameter you can tune. This is surprisingly similar to the
hitting time approach. The expected value of a SimRank score is γl,
where l is the length of an average random walk from u to v.
Vertex similarity22. The name of this approach should tip you off
regarding its relationship with SimRank. However, it’s actually much
closer to the Jaccard variant of common neighbor. In fact, the only
difference with Jaccard is the denominator. While Jaccard normalizes
the number of common neighbors by the total possible number of
common neighbors – which is the union of the two neighbor sets –
this approach builds an expectation using a random configuration
graph as a null model. This is a definition in line with the philosophy
of the structural equivalence we saw in Section 15.2.
In practice, score(u, v) = |Nu ∩Nv|/(kukv). This is because two
nodes u and v with ku and kv neighbors are expected to have kukv
common neighbors (multiplied by a constant derived from the aver-
age degree which would not make any difference as it is the same for
all node pairs in the network).
The same authors in the same paper also make a global variant of
this measure. Their inspiration is the Katz link prediction, where they
again provide a correction for a random expectation in a random
graph with the same degree distribution as G. I won’t provide the
full derivation, which you can find in the paper, but their score is:
score(u, v) = 2|E|λ1D−1

I −ϕA
λ1
−1
D−1.
The elements in this formula are the usual suspects: |E| is the
number of edges, λ1 is the leading eigenvalue of the adjacency matrix
A (not the stochastic, as that would be equal to one), D is the degree
matrix, and I is the identity matrix. The only odd thing is 0 < ϕ <
1, which is a parameter you can set at will. This is similar to the
parameter of Katz: smaller ϕ give more weight to shorter paths.
Local and superposed random walks23. These two methods are a close
sibling to the hitting time approach. To determine the similarity
between u and v, we place a random walker on u and we calculate
the probability it will hit node v. Note that, if we were to do infinite
length random walks, this would be the stationary distribution π.
This would be bad, as you know that this only depends on the degree

<!-- p.339 -->
for simple graphs
339
24 Roger Guimerà and Marta Sales-
Pardo. Missing and spurious interac-
tions and the reconstruction of complex
networks. Proceedings of the National
Academy of Sciences, 106(52):22073–22078,
2009
25 Todd K Moon. The expectation-
maximization algorithm. IEEE Signal
processing magazine, 13(6):47–60, 1996
of v, not on your starting point u. For this reason, the authors limit
the length of the random walk, and also add a vector q determining
different starting configurations – namely, giving different sources
different weights.
To sum up, the local random walk method determines score(u, v) =
quπu,v + qvπv,u. The superposed variant works in the same way, with
the difference that the random walker is constantly brought back to
its starting point u. This tends to give higher scores to nodes closer in
the network.
Stochastic block models24. We saw the stochastic block models (SBM)
as a way to generate graphs with community partitions (Section 18.2)
– and we will see them again as a method to detect communities
(Section 35.1). In fact, any link prediction approach, in a sense, is a
graph generating model. Given the close relationship of SBMs with
community discovery, this class of solutions is particularly related to
the Hierarchical Random Graph approach.
(a)
(b)
Figure 23.12: (a) The adjacency
matrix of a simple graph. (b)
One of the possible connection
probability matrices that could
generate the graph in (a). Each
cell reports the probability of
observing the edge.
Suppose you’re observing a graph, in the form of its adjacency
matrix (Figure 23.12(a)). Given an adjacency matrix, we can infer a
matrix of connection probabilities (Figure 23.12(b)), telling us the
likelihood of observing each edge. We don’t need to know how this
works – we’ll study this process in details when it comes to use SBMs
for community detection – but for now suffice to say we use the
Expectation Maximization algorithm25.
This matrix will give you a probability of observing a connection
that isn’t there (yet). You can use that probability as your score(u, v)
for your link prediction. The cool thing about this approach is that,
differently from the ones we saw so far, it can also tell you when an
observed link is likely to be spurious, because it is associated with a
low probability.
This is a family of solutions, because you can bake in different
assumptions on how your stochastic blockmodel works. For instance,
you can have mixed-membership ones where nodes are allowed to
be part of multiple blocks. Or you can have versions working with
multilayer networks.

<!-- p.340 -->
340
the atlas for the aspiring network scientist
26 Nir Friedman, Lise Getoor, Daphne
Koller, and Avi Pfeffer. Learning
probabilistic relational models. In IJCAI,
volume 99, pages 1300–1309, 1999
27 David Heckerman, Chris Meek, and
Daphne Koller. Probabilistic entity-
relationship models, prms, and plate
models. Introduction to statistical relational
learning, pages 201–238, 2007
28 Kai Yu, Wei Chu, Shipeng Yu, Volker
Tresp, and Zhao Xu. Stochastic relational
models for discriminative link predic-
tion. In Advances in neural information
processing systems, pages 1553–1560,
2007
29 Fei Tan, Yongxiang Xia, and Boyao
Zhu. Link prediction in complex
networks: a mutual information per-
spective. PloS one, 9(9):e107056, 2014
30 Carlo Vittorio Cannistraci, Gregorio
Alanis-Lobato, and Timothy Ravasi.
From link-prediction in brain connec-
tomes and protein interactomes to the
local-community-paradigm in complex
networks. Scientific reports, 3:1613, 2013
Probabilistic models26,27,28. In this subsection I group not a single
method, but an entire family of approaches to link prediction. They
have their differences, but they share a common core. In probabilistic
models, you see the graph as a collection of edges and attributes at-
tached to both nodes and edges. The hypothesis is that the presence
of an edge is related to the values of the attributes.
In practice, the hypothesis is that there exist a function taking
as input the attribute values of each node and edge. This function
models the observed graph. Then, depending on the values of the
attributes for nodes u and v, the function will output the probability
that the u, v edge should appear – and with which attributes.
Mutual information29. In Section 3.5 I introduced the concept of
mutual information: the amount of information one random variable
gives you over another. This can be exploited for link prediction. If
you remember how it works, you’ll remember that MI allows you to
calculate the relationship between two non-numerical vectors, which
is not really possible using other correlation measures – not without
doing some non-trivial bending of the input. In link prediction, this
advantage is crucial: you can define your function as score(u, v) =
MIuv, where the “events” that allow you to calculate MIuv are the
common neighbors between nodes u and v.
CAR Index30. In this index you favor pairs of nodes that are part of
a local community, i.e. they are embedded in many mutual connec-
tions. This is a variant of the idea of common neighbor: each shared
connection counts not equally, but proportionally more if it also
shares neighbors with u and v. This basic idea can be implemented
in multiple ways, depending on which of the traditional link predic-
tion methods we want to extend. For instance, if we extend vanilla
common neighbors, you’d say that:
score(u, v) =
∑
z∈Nu∩Nv
1 + |Nu ∩Nv ∩Nz|
2
.
Note how here we simply added a second intersection to the basic
common neighbors, the one with the common neighbor z. Figure
23.13 shows an example. Node a in this case contributes much more
than node b, because it shares four common neighbors with u and v.
Node b, on the other hand, lies outside this local community.
One could use this CAR approach to create a new family of mea-
sures. For instance, we can have a CAR version of the resource
allocation approach:
score(u, v) =
∑
z∈Nu∩Nv
|Nu ∩Nv ∩Nz|
|Nz|
.

<!-- p.341 -->
for simple graphs
341
v
u
a
b
Figure 23.13: Comparing the
CAR index contribution to
score(u, v) for nodes a and b.
Node size is proportional to the
contribution.
31 Daniel M Dunlavy, Tamara G Kolda,
and Evrim Acar. Temporal link predic-
tion using matrix and tensor factoriza-
tions. ACM Transactions on Knowledge
Discovery from Data (TKDD), 5(2):10,
2011
32 Cynthia Dwork, Ravi Kumar, Moni
Naor, and Dandapani Sivakumar. Rank
aggregation methods for the web. In
Proceedings of the 10th international
conference on World Wide Web, pages
613–622. ACM, 2001
33 https://en.wikipedia.org/wiki/
Borda_count
Here, we normalize by z’s bandwidth.
Katz Tensor Factorization31. This approach doesn’t really add a
new idea to link prediction, but it is worthwhile mentioning for a
few reasons. It is an application of the Katz criterion we saw earlier.
However, it implements it via tensor factorization. If you recall
Section 8.1, we could view particular tensors as “3D” matrices. In
practice, they are a collection of adjacency matrices. In that section
I introduced the idea to represent multilayer networks, where each
adjacency is a layer of the network. Here, instead, each layer is a
temporal snapshot of the network.
The advantage of this approach is that, like GERM (Section 23.6),
one could predict links not necessarily at time t + 1, but also at t + 2,
t + 3, etc... This is possible because the adjacency matrix at any time
t is simply a slice of the tensor. Thus, there’s nothing fundamentally
different between predicting a link in the slice t + 1 or in the slice
t + 3 – your precision might be a bit lower because of the strongly
sequential nature of link appearance, but it’s still possible to provide
a good guess.
Rank aggregation techniques32. When it comes to link prediction,
you can go full meta. And I never drop an opportunity to go full
meta. You can take all – yes, I mean all – the methods listed so far.
Each method will rank unobserved edges differently. Meaning that
they have an ordered list of preferences as to which new link should
be the next one observed. You can use a rank aggregation method to
create a final list that uses all the information from all the methods.
Rank aggregation is the general process of having two ordered list
and producing a single ordered list that is the one agreeing the most
with both your inputs.
There is a classical way to solve the issue, which is the Borda’s
method33. This is what happens in those electoral systems where
citizens will vote not for one candidate, but will rank their top n
candidates. Each candidate receives a number of points proportional
to its rank, and the candidate with most points win.

<!-- p.342 -->
342
the atlas for the aspiring network scientist
34 Douglas G Bonett and Thomas A
Wright. Sample size requirements
for estimating pearson, kendall and
spearman correlations. Psychometrika, 65
(1):23–28, 2000
A more sophisticated aggregation methods uses the Kendall τ.
The Kendall τ counts the number of pairwise disagreements: pairs
of edges that have the opposite rankings in the two lists. If in one
list u1, v1 is ranked higher than u2, v2 while the opposite holds in the
other list, then you have a disagreement – this is sort of similar to the
Spearman rank correlation34.
23.8
Summary
1. In link prediction we want to take an observed network and infer
the most likely connections to appear in the future, or the ones
that might already be there but for some reason we aren’t seeing
yet.
2. The most common approach is to compute a score for each pair
of unconnected nodes by using some theory about the topology of
the network. For instance, we can say that usually triangles close
and thus count the number of common neighbors between two
nodes.
3. Other approaches model mesoscale structures of the network
such as communities, or find overexpressed graph patterns in the
network and rank node pairs on whether they are likely to make
more of these patterns appear in the network.
4. Many approaches from other branches of network science can
be used to predict links, for instance ranking algorithms (Katz),
random walk hitting time, stochastic blockmodels, mutual informa-
tion, etc.
5. Nothing stops you from using all the link prediction methods at
once and then aggregate their results. Really, it’s a free country.
23.9
Exercises
1. What are the ten most likely edges to appear in the network at
http://www.networkatlas.eu/exercises/23/1/data.txt accord-
ing to the preferential attachment index?
2. Compare the top ten edges predicted for the previous question
with the ones predicted by the jaccard, Adamic-Adar, and resource
allocation indexes.
3. Use the mutual information function from scikit-learn to im-
plement a mutual information link predictor. Compare it with the
results from the previous questions.
