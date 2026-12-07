# IV Centrality > Node Ranking > Eigenvector

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 212-217. Cite as [Atlas/111_eigenvector.md p.N].

<!-- p.212 -->
212
the atlas for the aspiring network scientist
9 John R Seeley. The net of recipro-
cal influence. a problem in treating
sociometric data. Canadian Journal of
Experimental Psychology, 3:234, 1949
10 Mark EJ Newman. Mathematics of
networks. The new Palgrave dictionary of
economics, pages 1–8, 2016b
11 Lawrence Page, Sergey Brin, Rajeev
Motwani, and Terry Winograd. The
pagerank citation ranking: Bringing
order to the web. Technical report,
Stanford InfoLab, 1999
centrality is zero. Reach centralities progressively increase if you
follow the wheel clockwise, as more and more of the network gets
reachable from the nodes’ perspective.
Calculating the reach centrality is trivial. You start from node v
and you explore the graph with a BFS strategy. Once you cannot ex-
plore any more, you stop. The number of nodes you touched divided
by the number of nodes in the network is your reach centrality. This
is linear in the number of edges in the graph.
Reach centrality is a key concept we use to detect the hierarchical
structure of networks, as we will see in Chapter 33.
14.4
Eigenvector
Betweenness centrality shares with closeness a drawback: compu-
tational complexity. Both measures require to calculate all shortest
paths in the network. For large structures, this becomes unfeasible.
The reason fully lies in the shortest paths calculation, which is very
computationally expensive. One could approximate the node’s impor-
tance for connectivity by looking not at shortest paths, but at random
walks.
This is different from the flow centrality I explained at the end of
Section 14.2 because, in this case, we’re not simulating a spreading
event. Instead, we’re looking at infinite length random walks and
we’re not bounded by origin-destination pairs of spreading events.
Here, we are interested in knowing the expected probability of end-
ing up in a node when we perform a random walk in the network.
That is, we start from a random node and we keep choosing to tra-
verse random edges. What’s the likelihood of ending up in node
v?
Calculating all shortest paths takes |V|3 operations. By using
clever linear algebra, running infinite length random walks could
take only |V|2. In fact, we already saw how to calculate the probabil-
ity of ending in a node after an infinite length random walk: it is the
stationary distribution, as I discussed in Section 11.1. By replacing
the expensive step at the basis of betweenness centrality with simple
random walks, you can obtain phenomenal speedups.
We call methods based on this technique “Eigenvector Centrali-
ties”, as the stationary distribution is the leading left eigenvector of
the stochastic adjacency matrix. If you take the straight up stationary
distribution, you obtain what we call the eigenvector centrality9,10.
PageRank
By far, the most famous approach in this category is PageRank11: the

<!-- p.213 -->
node ranking
213
12 Santo Fortunato, Marián Boguñá,
Alessandro Flammini, and Filippo
Menczer. Approximating pagerank from
in-degree. In International Workshop on
Algorithms and Models for the Web-Graph,
pages 59–71. Springer, 2006
13 Gourab Ghoshal and Albert-László
Barabási. Ranking stability and super-
stable nodes in complex networks.
Nature communications, 2:394, 2011
14 Taher H Haveliwala. Topic-sensitive
pagerank. In Proceedings of the 11th
international conference on World Wide
Web, pages 517–526. ACM, 2002
algorithm that Google invented in 1998 to rank webpages in their
nascent search engine. PageRank is nothing more than calculating a
stationary distribution over a directed adjacency matrix. PageRank
differs from eigenvector centrality in one tiny – but rather salient –
aspect.
If you remember Section 11.1 you’ll recall a small issue with the
stationary distribution. If your network is not connected, meaning
that it has more than one connected component (Section 10.4), you
will obtain multiple incomparable stationary distributions. This is
bad news for the use case of PageRank: you want to use it to sort out
webpages, and the users want to see a single ranking, not one per
connected component!
(a)
4
8
5
9
6
7
3
2
1
(b)
Figure 14.7: The practical im-
plementation of the PageRank’s
teleportation trick: adjacency
matrix (a) and resulting graph
(b).
Google’s solution for the PageRank algorithm was to give the
walker a teleportation device. At each step, the walker has a minus-
cule chance to request a teleportation, which then might land it on
a different component. This mathematical trick is embarrassingly
easy to implement. It is equivalent to the creation of ghost edges with
very little weight connecting the entire graph. On matrix notation,
this is the same as adding a tiny constant to the (not yet normalized)
adjacency matrix: A∗= A + ϵ. Figure 14.7 shows this teleportation
trick in practice.
However, PageRank is not immune from downsides. PageRank is
very close to the degree. How closely the degree approximates the
PageRank depends on the value of our teleportation parameter ϵ: in
the literature, we call 1 −ϵ the “damping factor”. The magic value of
ϵ is 0.15, that is what Brin and Page used originally. If we set ϵ = 0,
PageRank is equivalent to π, and therefore to the degree12,13.
Of course, nowadays Google uses a much more complex algorithm
to sort the results. Most of the tricks are either secret or too special-
ized to include here. However, there are a few tweaks of note. For
instance, a very popular variant of PageRank is the personalized
PageRank14. In practice, one can split the network to a multilayer
one depending on the topic of the hyperlink (e.g. its keywords) and

<!-- p.214 -->
214
the atlas for the aspiring network scientist
15 Arda Halu, Raúl J Mondragón, Pietro
Panzarasa, and Ginestra Bianconi.
Multiplex pagerank. PloS one, 8(10):
e78293, 2013
16 Leo Katz. A new status index derived
from sociometric analysis. Psychometrika,
18(1):39–43, 1953
17 Michele Coscia, Giulio Rossetti, Diego
Pennacchioli, Damiano Ceccarelli, and
Fosca Giannotti. You know because
i know: a multidimensional network
approach to human resources problem.
In Proceedings of the 2013 IEEE/ACM
International Conference on Advances in
Social Networks Analysis and Mining,
pages 434–441. ACM, 2013b
calculate a set of PageRanks, one per topic. There are other possible
ways to define a multilayer PageRank15.
Katz
Another popular variant of eigenvector centrality is Katz centrality16.
At a philosophical level, the difference between the two is that Katz
says that nodes that are farther away from v should count less when
estimating v’s importance. So it matters whether v is reached at the
first step of the random walk, rather than at the second, or at the
hundredth. For eigenvector centrality when you meet v in a random
walk makes no difference, for Katz it does.
If we were to write the eigenvector centrality not as an eigenvector,
but as a sum, we would end up with something that looks a bit like
this:
ECv =
∞
∑
k=1 ∑
u∈V
(Ak)uv,
which means that v’s importance is the sum of the probabilities
of getting from any u to v in k steps, with k going to infinity. Katz
simply adds a term, α, which is lower than one. He plugs it in the
formula as follows:
KCv =
∞
∑
k=1 ∑
u∈V
αk(Ak)uv.
Since 0 < α < 1, as k grows the contribution of (Ak)uv becomes
more and more insignificant. Which is what Katz wants: longer
walks contribute less to v’s centrality.
UBIK
A paper of mine presents UBIK, which is the lovechild between Katz
centrality and the personalized PageRank I presented before17. The
weird acronym is short for “you (U) know Because I Know” and we
developed it with networks of professional in mind (like Linkedin).
Each professional has skills, which allow her to perform her job.
However, sometimes she is required to do something using a skill she
doesn’t have. In many cases, she might be able to perform the task
anyway because she can ask for help in her social network. Think
about any time you asked a friend to fix something in your script, or
scrape some data, or patch a leaking water pipe.
Of course, if the task you need to perform requires only knowl-
edge you have, you can do it quickly. Every level of social interaction
you add will slow you down. If you’re a computer scientist you can

<!-- p.215 -->
node ranking
215
Skills YOU have
Skills YOU get
Skills THEY have
Skills THEY have
93
4
12
77
8
38
13
3
7
3
84
22
Figure 14.8: How UBIK works.
Each node (you) has different
proficiency for different skills,
here we have three: writing
(red), statistical analysis (blue),
and finance (yellow). But what
each node really can do is the
sum of what it knows plus a
combination of what its neigh-
bors know. You get from your
social network some skills, in
this case the sum of their skills
raised to the power of −1/l,
where l is the degrees of sep-
aration plus one. So, in this
case, the neighbors provide 13
writing skill points, because
(93 + 77)1/2 ∼13.
think about this as memory layers. What you know is in your brain,
your cache: it is ready to run on your CPU. What your friends know
is the main memory, the RAM. The main memory is slower than the
cache, because the data need to travel from the memory to the cache
before it can be used. Your friends’ friends are like a hard disk, and
the friends of the friends of your friends are the Internet: a limitless
amount of distributed information that is hard to search and collect.
Figure 14.8 shows a vignette of this process.
So in UBIK we take the stance that a person’s knowledge is the
sum of her own knowledge plus some combination of her social net-
works and, ultimately, of mankind. This lofty philosophical picture
boils down to just adding a few bells and whistles to Katz centrality.
First, we don’t use a simple graph, but a multilayer network. Dif-
ferent types of friends might have different levels of willingness or
reactivity when asked to help. A colleague is just down the corridor,
a close friend might want to do anything for you, that person you
dated once during college maybe will pick up the phone if you call.
So we have different adjacency matrices A with a different topol-
ogy and a different coefficient favoring or hampering the centrality
contribution.
Second, rather than giving a single centrality score to each node,
we have multiple. Each node gets a different score for each skill.
You might be a dragon when it comes to do multivariate regression
analysis, but unable to make yourself understood in an email. As a
consequence, the initial condition is also different. The skills aren’t
distributed equally in the network. The nodes don’t all start from
the same level in all skills. Each node has its own personal story, and
might start with higher scores in some skills and lower in others.

<!-- p.216 -->
216
the atlas for the aspiring network scientist
(a) Katz
(b) UBIK
Figure 14.9: The difference
in input between Katz and
UBIK centralities. The node’s
color determines its initial
condition: how much of a
skill/centrality it possesses (dif-
ferent colors represent different
skills/centralities). The edge’s
color determines its layer. Note
how all nodes and all edges in
Katz have the same color.
18 Jun Zhang, Mark S Ackerman, and
Lada Adamic. Expertise networks
in online communities: structure and
algorithms. In Proceedings of the 16th
international conference on World Wide
Web, pages 221–230, 2007a
19 Lada A Adamic, Jun Zhang, Ey-
tan Bakshy, and Mark S Ackerman.
Knowledge sharing and yahoo answers:
everyone knows something. In Proceed-
ings of the 17th international conference on
World Wide Web, pages 665–674, 2008
20 Christian Bird, David Pattison,
Raissa D’Souza, Vladimir Filkov, and
Premkumar Devanbu. Latent social
structure in open source projects. In
Proceedings of the 16th ACM SIGSOFT
International Symposium on Foundations
of software engineering, pages 24–35, 2008
21 Phillip Bonacich and Paulette Lloyd.
Eigenvector-like measures of centrality
for asymmetric relations. Social networks,
23(3):191–201, 2001
So the difference between UBIK and Katz is basically in the input
data. Where Katz works with a single layer network, a single central-
ity measure, and a uniform initial condition, UBIK uses a multilayer
network, with multiple centrality scores, initialized differently for
different nodes. Figure 14.9 depicts this difference. Then the process
is practically the same: direct neighbors have a big effect on your
centrality scores and, as you go to more and more degrees of sep-
aration, the contributions fade away to zero. Sure, UBIK has to do
this multiple times for each skill and needs the extra parameters to
distinguish between different layers but, at the end of the day, UBIK
is a glorified Katz centrality.
Where UBIK shines is in the analysis of so-called “expertise net-
works”: web-based communities of experts helping each other with
problems related to their professions18,19. One could also use it to
investigate the question whether team formation is a process that
happens better if it is organized from the top – like in organizations
– or spontaneously from the bottom, like it happens for instance in
large open source software projects20.
Alpha
Another variant of eigenvector centrality is Bonacich’s Alpha central-
ity. If Katz wanted to penalize long walks, Bonacich wants to add an
external source of importance to the node’s centrality21. Practically,
we are saying that, to know how important a node is in a network,
we don’t have to look exclusively at the topology of the network. The
node might get its importance from somewhere else. A Web without
Google would be poorer even if google.com would not be the most
central node in the hyperlink network.
If, as we saw before, we can express the vanilla eigenvector central-
ity as an infinite sum:

<!-- p.217 -->
node ranking
217
22 Jon M Kleinberg, Ravi Kumar, Prab-
hakar Raghavan, Sridhar Rajagopalan,
and Andrew S Tomkins. The web as
a graph: measurements, models, and
methods. In International Computing
and Combinatorics Conference, pages 1–17.
Springer, 1999
23 Jon M Kleinberg. Authoritative sources
in a hyperlinked environment. Journal of
the ACM (JACM), 46(5):604–632, 1999
ECv =
∞
∑
k=1 ∑
u∈V
(Ak)uv,
then we can express Alpha centrality as the same sum, plus am
external source of non-network importance:
ECv = (1 −α)ev +
∞
∑
k=1 ∑
u∈V
α(Ak)uv.
Differently from Katz, α doesn’t change as the length k increases:
it just regulates how much weight we give to the traditional part
of the eigenvector centrality. If α = 0, then 100% of the node’s
importance comes from the vector e. Each entry ev of e is the external
importance of node v. In the Web network, Google’s ev would be
through the roof. On the other hand, if α = 1, this reduces to the
classical eigenvector centrality.
14.5
HITS
HITS22,23 is an algorithm designed by Jon Kleinberg and collabora-
tors to estimate a node’s centrality in a directed network. It is part
of the class of eigenvector centrality algorithms from Section 14.4,
but it deserves its own section due to its interesting characteristics.
Differently from other centrality measures, HITS assigns two values
to each node. In fact, one can say that HITS assigns nodes to one of
two roles – we will see more node roles in Chapter 15. The two roles
are “hubs” and “authorities”.
(a) Hub.
(b) Authority.
Figure 14.10: Hubs and authori-
ties in directed networks.
In a sense, both hubs and authorities are central nodes in the
network. However, when you’re dealing with directed networks,
there are two ways in which a core member of a community can
play its role. A core member might be a person who maybe does not
know many things, but knows the people who know them. You will
go to this member with a question and she will point to someone who
knows the answer. We call such linking resource a “hub”. Figure
14.10(a) provides an illustration.
