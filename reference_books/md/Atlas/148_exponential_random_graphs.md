# V Synthetic Graph Models > Evaluating Statistical Significance > Exponential Random Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 277-283. Cite as [Atlas/148_exponential_random_graphs.md p.N].

<!-- p.277 -->
evaluating statistical significance
277
3 When discussing discoveries in
physics, you’ll hear often the term “five
sigma” (5σ) thrown around. This means
a z-score equal to 5. In turn, this can
be converted to a (one-sided) p-value
lower than 10−6, way lower than the
p < 0.01 you’ll see in other fields. For
p < 0.01, you’re looking at a z-score a
bit higher than 2.3. I’m simplifying a lot
here, since this is not – and never will
be – a statistics book.
4 Carolyn J Anderson, Stanley Wasser-
man, and Bradley Crouch. A p* primer:
Logit models for social networks. Social
networks, 21(1):37–66, 1999
5 Garry Robins, Pip Pattison, Yuval
Kalish, and Dean Lusher. An intro-
duction to exponential random graph
(p*) models for social networks. Social
networks, 29(2):173–191, 2007
By the way, the thing that I call “number of standard deviations
above (or below) average” is know as z-score. You can automatically
convert from the z-score into a p-value (Section 3.3), provided that
you know whether you’re interested in a one-sided or a two-sided
test. The one-sided test means that your success is exclusively on
one side of the distribution – e.g. you want to score more than aver-
age, you’re not interested whether your score is significantly below
average3 (or vice versa).
Of course, if the null model distribution is not pseudo-normal,
estimating the statistical significance is a bit trickier. We don’t need to
go into that, because we’re about to learn how to perform this task in
the “right” way, using ERGMs.
19.2
Exponential Random Graphs
As introduced in this chapter, ERGM is a technique to generate a
set of graphs that have the same properties of an observed network.
ERGM is also know in the literature as p* model4,5. The observed
network is seen as the result of a stochastic (random) process with
a set of parameters. ERGM creates other networks using the same
process and the same parameters. The problem we need to solve
to generate an exponential random graph ensemble of networks is
figuring out which parameter values to use. This is usually achieved
through maximizing the likelihood function I introduced in Section
4.3.
The sketch of the solution is the following. Suppose you’re observ-
ing a graph G. There is an immensely large set of other random G
graphs we could have observed: they are those we could generate
with a random process with a given set of parameters (same number
of nodes, edges, ...). However, some of these random graphs are more
likely than others to be observed – namely, the ones most similar to
G. Knowing this, we can identify the parameters values these likely
Gs have in common. Once we find these values, we can generate
an arbitrary number of graphs with them. We can use them as new
synthetic graphs for our purposes, or we can test them against the
observed G to verify whether they also share with it some other prop-
erty we did not fix. Figure 19.3 provides a vignette of this process.
If you talk statistics, the following process might give you an
inkling about how ERGMs work. In this scenario, we consider an
edge as a random variable. In the simplest case of unweighted
network, this will be a binary variable, equal to one if the edge is
present, and to zero if it isn’t. You hypothesize what sort of process
might be the one determining the edge presence in your network.
This is sort of similar to estimating a logistic regression. You have

<!-- p.278 -->
278
the atlas for the aspiring network scientist
(a)
(b)
(c)
(d)
Figure 19.3: An illustrative ex-
ample of the ERGM process. (a)
Observed network. (b) Unlikely
random network. (c) Random
network more likely to be in the
same family of (a) than (b). (d)
Most likely random network.
The parameters used to gener-
ate it are more likely to be the
ones of the family of random
graphs to which (a) belongs.
a binary outcome (edge present/absent) and a set of variables that
might be able to predict its value.
Let’s make an example. Figure 19.4(a) represents our observed
graph. I generated it with a configuration model with the degree
sequence (9, 4, 3, 3, 2, 2, 2, 1, 1, 1, 1, 1), but the ERGM doesn’t know
that. The edge presence, the outcome, is our adjacency matrix A. So
the edge between u and v is Au,v. I now make an hypothesis: the
degree of a node influences its likelihood of getting a connection. Or,
in mathematical terms, Au,v = β1ku + β2kv. The degrees of u and
v (ku and kv) can be used to predict the probability of existence of
an edge. This is equivalent of running a logit regression on an edge
table like the one in Figure 19.4(b): we’re trying to predict the binary
Au,v variable using the degrees of u and v.
Once the logit model is done, for each (u, v) pair we have a proba-
bility of its existence: Au,v (Figure 19.4(c)). We can now flip a loaded
coin for each node pair and add the edge in case of success. Au,v is
determined by the β1 and β2 parameters. Since they are the result
of a logit model estimation, they are the ones most likely to describe
the family of random graphs from which we extracted the observed
Figure 19.4: Step-by-step exam-
ple of a simple ERGM proces.
(a) Observed network. (b) Ob-
served edge table (only first
seven rows). Au,v is one if the
edge is present, zero otherwise;
ku and kv are the degrees of
the two nodes. (c) Result of the
logit regression (only first seven
rows). Au,v is the estimated
probability of the edge existing.
(d) An extracted ERGM from
the edge probabilities in (c).
8
9
1 1
6
1
5
7
3
1 0
1 2
2
4
(a)
Au,v
ku
kv
1
9
4
1
9
3
1
9
3
1
9
2
1
9
2
1
9
2
0
9
1
...
...
...
(b)
Au,v
ku
kv
.92
9
4
.87
9
3
.87
9
3
.8
9
2
.8
9
2
.8
9
2
.7
9
1
...
...
...
(c)
9
1 0
1 2
1 1
8
5
3
6
2
7
4
1
(d)

<!-- p.279 -->
evaluating statistical significance
279
G. By using Figure 19.4(c) to generate a new graph (e.g. the one in
Figure 19.4(d)), we’re sure to extract a graph from the same family
that generated the original one – at least when it comes to its degree
distribution.
So far, I simplified the process for the sake of intuition. For in-
stance, I assumed that the likelihood of an edge only depends on a
node’s characteristic – in this case the degree. This is not necessarily
the case in the general ERGM. You can plug in all complex structures
you can express mathematically. For instance, you can ensure triadic
closure to preserve the clustering coefficient or other, more complex,
motifs. I also assumed the functional form of the model, namely a
linear one. The degrees of the two nodes interact linearly to give us
the result. That might not be the case.
We can describe the full model making no such assumptions as:
Pr(A = A′) = 1
B exp
 
∑
g
βggA′
!
.
There’s a bit to unpack here:
• Pr(A = A′) is the probability that the adjacency matrix A we
extract is equal to a given adjacency matrix A′, dependent on A′’s
characteristics.
• exp is the exponential function. We use it to define the probability
because exponentials come from maximum entropy distributions.
We want to use a function that can have the highest possible
entropy while still having a positive and definite mean – which
is necessary to define a probability (see Section 2.3). “Highest
possible entropy” simply means that whatever statistic we haven’t
incorporated in the model will be “as random as possible”.
• g is a graph configuration. It can be any pattern, for instance a
triangle, or a clique of four nodes, or even just an edge.
• βg is the parameter corresponding to this particular configuration.
In our previous example, it is the thing telling you how much the
degree of a node influences the connection probability. This is
the knob you have to use to maximize your quality function. The
“right” βg value is the one best describing your data.
• gA′ is a function applying pattern g to A′. It tells you whether the
pattern is in the network. Mathematically: gA′ =
∏
A′uv∈A′ A′
uv, which
means that gA′ = 1 if and only if all parts of g are in A′.
• B is simply a normalization parameter needed to ensure that the
rest of the equation is a proper probability distribution – i.e. that it
sums to one.

<!-- p.280 -->
280
the atlas for the aspiring network scientist
6 Paul W Holland and Samuel Lein-
hardt. An exponential family of
probability distributions for directed
graphs. Journal of the american Statistical
association, 76(373):33–50, 1981
7 Ove Frank and David Strauss. Markov
graphs. Journal of the american Statistical
association, 81(395):832–842, 1986
To use human language: the probability of observing an adja-
cency matrix A is the probability of extracting a random A′ from all
possible adjacency matrices, weighted by how well A′’s topological
properties fit the β parameters we observed in our original graph,
over the patterns g that interest us – any other pattern not in g is
assumed to appear entirely at random.
Such a model can have lots of β parameters. That is why usually
there is an additional step of parameter reduction, through what
we call “homogeneity constraints”. For instance you could have
a parameter for each node, telling us how likely that node is to
reciprocate connections. However, the homogeneity assumption says
that – most likely – all nodes in the same network have more or less
the same tendency of reciprocating connections. Thus, rather than
having |V| reciprocity parameters, you have a single, network-wide,
one.
This functional form is a general version of more specific ones that
were studied in the literature in the eighties: p1 models6 and Markov
graphs7.
To understand a bit more the magic behind the formula I just
presented, let’s consider a few special cases. Given their general form,
ERGMs include many of the network models we saw so far. For
instance, we can represent a Gn,p model, by noting that, in this case,
edges are all independent to each other. Without the homogeneity
assumption, we would have a parameter for each pair of nodes,
giving us the equation:
Pr(A = A′) = 1
B exp
 
∑
u,v
βu,vA′
u,v
!
.
In this case, the graph pattern g is a single u, v edge. Since gA′
is equal to one if A′ contains pattern g, it reduces to A′
u,v, which is
one if A′ contains the u, v edge. Further, we have a different βu,v
(βg) per edge. Edges present in our observed network will have
corresponding high βu,v parameters, while absent edges will have
βu,v values close to zero. This in turn implies that an A′ is likely to be
extracted if it has edges attached to high βu,v values.
However, as we said, this is too many parameters. If we apply the
homogeneity assumption, we will just say that any pair of nodes has
the same probability p of connecting – which is the same assumption
of the Gn,p model. This means that we get rid of a lot of parameters,
which are substituted by the single parameter p:
Pr(A = A′) = 1
B exp
 
∑
u,v
pA′
u,v
!
.

<!-- p.281 -->
evaluating statistical significance
281
8 Emmanuel Lazega and Marijtje
Van Duijn. Position in formal structure,
personal characteristics and choices
of advisors in a law firm: A logistic
regression model for dyadic network
data. Social networks, 19(4):375–397, 1997
9 Marijtje AJ Van Duijn, Tom AB
Snijders, and Bonne JH Zijlstra. p2:
a random effects model with covariates
for directed graphs. Statistica Neerlandica,
58(2):234–254, 2004
10 Tom AB Snijders. Markov chain monte
carlo estimation of exponential random
graph models. Journal of Social Structure,
3(2):1–40, 2002
11 Tom AB Snijders, Philippa E Pattison,
Garry L Robins, and Mark S Handcock.
New specifications for exponential
random graph models. Sociological
methodology, 36(1):99–153, 2006
12 Walter R Gilks, Sylvia Richardson,
and David Spiegelhalter. Markov chain
Monte Carlo in practice. Chapman and
Hall/CRC, 1995
13 Shankar Bhamidi, Guy Bresler, and
Allan Sly. Mixing time of exponential
random graphs. In 2008 49th Annual
IEEE Symposium on Foundations of
Computer Science, pages 803–812. IEEE,
2008
14 Arun G Chandrasekhar and
Matthew O Jackson. Tractable and
consistent random graph models.
Technical report, National Bureau of
Economic Research, 2014
Since ∑
u,v A′
u,v is simply the number of edges |E′|, this simplifies to:
Pr(A = A′) = 1
B exp
 p|E′|

,
which is exactly a Gn,p model: a graph whose edges are all equally
likely to be observed. We can also simulate a stochastic blockmodel
by not reducing all connection probabilities to p but by having mul-
tiple ps for each block (and for inter-block connections). If you have
a directed graph you can represent reciprocity with the probability
p1 of a node to reciprocate the connection, adding a term to the Gn,p
model:
Pr(A = A′) = 1
B exp
 p|E′| + p1R(A′)

.
Here R(A′) is the number of reciprocated ties. You can make
edges dependent on node attributes as researchers do in p2 models8,9.
Finally, you can also plug higher-order structures in the model, for
instance:
Pr(A = A′) = 1
B exp
 p|E′| + τT(A′)

,
where – under the homogeneity assumption – T(A′) is the number
of triangles in A′. This way, you can also control the transitivity of
the graph.
These models can be very difficult to solve analytically for all
but the simplest networks. Modern techniques rely on Monte Carlo
maximum likelihood estimation10,11. We don’t need to go too much
into details, but these work similarly to any Markov chain Monte
Carlo method12. However, if your network is dense, your estimation
might need to take an exponentially large number of samples to
estimate your βs13. There are ways to get around this problem by
expanding the ERG model14, but by now we’re already way over my
head and I don’t think I can characterize this fairly.
How does all of this look like in practice? The result of your model
might look like something from Figure 19.5. Here we decide to have
four parameters: a single edge (this is always going to be present
in any ERGM), a chain of three nodes, a star of four nodes, and
a triangle. Each motif has a likelihood parameter: the higher the
parameter the more likely the pattern. Negative values mean that the
pattern is less likely than chance to appear.
The negative value for simple edges means that the network is
sparse: two nodes are unlikely to be connected. The positive value
for the triangle means that triangles tend to close: when you have a
triad, it is more likely than chance to have the third edge. The other
two configurations are not significantly different from zero (you can’t

<!-- p.282 -->
282
the atlas for the aspiring network scientist
β
-4.27
1.09
-0.67
1.32
Figure 19.5: On the left we
have the estimated parameters
from the observation for four
patterns, with positive values
indicating a “more than chance”
occurrence of the pattern, and
negative values a “less than
chance”. On the right we have
a likely network extracted from
the set of ERGM with the given
parameters.
15 John F Padgett and Christopher K
Ansell. Robust action and the rise of the
medici, 1400-1434. American journal of
sociology, 98(6):1259–1319, 1993
16 Skyler J Cranmer and Bruce A
Desmarais. Inferential network analysis
with exponential random graph models.
Political analysis, 19(1):66–86, 2011
17 Steve Hanneke, Wenjie Fu, Eric P
Xing, et al. Discrete temporal models
of social networks. Electronic Journal of
Statistics, 4:585–605, 2010
18 Pavel N Krivitsky and Mark S Hand-
cock. A separable model for dynamic
networks. Journal of the Royal Statistical
Society. Series B, Statistical Methodology,
76(1):29, 2014
19 Bruce A Desmarais and Skyler J
Cranmer. Statistical inference for
valued-edge networks: The generalized
exponential random graph model. PloS
one, 7(1):e30136, 2012
20 Pavel N Krivitsky. Exponential-family
random graph models for valued
networks. Electronic journal of statistics, 6:
1100, 2012
21 Alberto Caimo and Isabella Gollini. A
multilayer exponential random graph
modelling approach for weighted
networks. Computational Statistics & Data
Analysis, 142:106825, 2020
22 Pierre-Alexandre Balland, José An-
tonio Belso-Martínez, and Andrea
Morrison. The dynamics of technical
and business knowledge networks in
industrial clusters: Embeddedness,
status, or proximity? Economic Geography,
92(1):35–60, 2016
23 Tom Broekel and Matté Hartog.
Explaining the structure of inter-
organizational networks using exponen-
tial random graph models. Industry and
Innovation, 20(3):277–295, 2013
tell because I omitted the standard errors, but trust me on that). Thus
we should not emphasize their interpretation too much.
On the right side of the figure you can see a potential network
that is very likely to be extracted by this ERGM. In fact, I cheated a
bit, because that is the network on which I fitted the model. It is the
famous graph mapping the business relationship between Florentine
families in the Renaissance15.
In this chapter I presented only the simplest of the ERGM forms.
Recent research has shifted to more sophisticated models. A few of
those are:
• Longitudinal ERGMs16, which are specialized to deal with net-
works that are evolving over time, for instance co-sponsorship of
bills in the US Congress – two representatives might co-sponsor a
bill in one year, but not in another;
• Similarly, TERGMs17 introduce the temporal aspect in ERGMS.
This contains the “separable” TERGMs18 which works on discrete
models, rather than modeling the evolution as happening on a
continuous time flow;
• ERGMs that can take into account edge weights, initially only
continuous weights19, but subsequently also discrete ones20;
• ERGMs for multilayer networks21.
ERGMs have been successfully applied in many fields. For in-
stance, they help in cases in which longitudinal network data col-
lection is unfeasible – e.g. informal face to face contacts in certain
business clusters22, or inside firms23. In economics they are partic-
ularly useful because of their ability to estimate structural network
parameters, extending conventional analyses that use, for instance,
gravity models24. To make an example, in migration a gravity model
would say that the number of migrants from country u to v is directly

<!-- p.283 -->
evaluating statistical significance
283
24 Tom Broekel, Pierre-Alexandre
Balland, Martijn Burger, and Frank van
Oort. Modeling knowledge networks
in economic geography: a discussion
of four methods. The annals of regional
science, 53(2):423–452, 2014
25 Michael Windzio. The network of
global migration 1990–2013: Using
ergms to test theories of migration
between countries. Social Networks, 53:
20–29, 2018
proportional to the size – in number of inhabitants – of the two coun-
tries, and inversely proportional to their distance. ERGMs allow you
to model more complex interdependencies25.
19.3
Summary
1. Network shuffling is a way to create a null version of your net-
work, by performing edge swapping. In edge swapping, you pick
two pairs of connected nodes and you rewire the edges to connect
nodes from the other pair.
2. Once you generate thousands of null versions of your network,
you can test a property of interest and obtain an indication of
how statistically significant your observation is, by counting the
number of standard deviations between the observation and the
null average.
3. In Exponential Random Graphs you use a series of characteristics
of the network of interest as a predictor of the presence of an edge
between two nodes.
4. Once you know the relationship between these parameters and
the presence of an edge, you can randomly extract graphs that are
likely results of such predictors.
5. There is a trade off between the number of parameters you can
use and the complexity of the extraction process. Many different
heuristics have been proposed to sample the space of all possible
ERGMs.
19.4
Exercises
1. Perform 1, 000 edge swaps, creating a null version of the network
in http://www.networkatlas.eu/exercises/19/1/data.txt. Make
sure you don’t create parallel edges. Calculate the Kolmogorov-
Smirnov distance between the two degree distributions. Can you
tell the difference?
2. Do you get larger KS distances if you perform 2, 000 swaps? Do
you get smaller KS distances if you perform 500?
3. Generate 50 Gn,m null versions of the network in http://www.
networkatlas.eu/exercises/19/3/data.txt, respecting the num-
ber of nodes and edges. Derive the number of standard deviations
between the observed values and the null average of clustering
and average path length. (Consider only the largest connected
component) Which of these two is statistically significant?
