# IX Mesoscale > Quantitative Assortativity > Degree Correlations

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 441-446. Cite as [Atlas/236_degree_correlations.md p.N].

<!-- p.441 -->
31
Quantitative Assortativity
In the previous chapter we talked about homophily, the love of the
similar. It is our tendency of liking the people who are similar to us:
similar race, similar places we hang around, similar movies we watch.
These are all qualitative attributes. In this chapter, we make the jump
towards quantitative homophily.
Many node attributes are quantitative: age, number of friends, etc.
We can still estimate the level of homophily in a network based on
these attributes. In this case, we perform a small change in terminol-
ogy. We use the term “assortativity” instead. This change is largely
arbitrary, but can help you in differentiating between the concepts.
Just like “(qualitative) homophily = (quantitative) assortativity”, we
have “(qualitative) heterophily = (quantitative) disassortativity”.
Shifting our attention to quantitative attributes means we can use
slightly different tools to estimate homophily, since there is a clear
sorting in the attribute values and an intuition of similarity. If two
nodes of values 1 and 2 connect, it is true that they have a different
attribute value, but it still counts more towards assortativity than, say,
connecting a node of value 1 to a node of value 100.
The set of possible quantitative attributes can be vast. For this
chapter, I’m going to focus mainly on one example, which is the most
studied case: the degree. However, don’t be fooled: any technique for
the estimation of degree assortativity can be employed to estimate
any other quantitative attribute’s assortativity. However, by focusing
on the degree, I can introduce other fun assortativity-related network
effects, such as the friendship paradox.
31.1
Degree Correlations
The degree is the most studied example of assortativity because it is
directly related to the edge creating process. In a degree-assortative
network we see that hubs connect preferentially to hubs, while
peripheral nodes connect preferentially to other peripheral nodes.

<!-- p.442 -->
442
the atlas for the aspiring network scientist
1 Which is clearly the only reason why
I’ve been unsuccessful in getting a
date with Jennifer Lawrence. No other
possible explanation.
2 Peter Uetz, Loic Giot, Gerard Cagney,
Traci A Mansfield, Richard S Judson,
James R Knight, Daniel Lockshon, Vaib-
hav Narayan, Maithreyan Srinivasan,
Pascale Pochart, et al. A comprehensive
analysis of protein–protein interactions
in saccharomyces cerevisiae. Nature, 403
(6770):623, 2000
This is like a dating network, where celebrities hook up with each
other much more than you would expect if the dating network would
be fair1.
v
u
ku
kv
u-v
Figure 31.1: A scatter plot we
can use to visualize degree
assortativity. For each edge, we
have the degree of one node on
the x axis and of the other node
on the y axis.
In a disassortative network, hubs connects to periphery, as it
happens for instance in protein networks2. This is more similar to
the classical preferential attachment, where newcoming low-degree
nodes will connect more often to older and high-degree hubs.
A way to visualize degree assortativity is to consider each edge
as an observation. We create a scattegram, recording the degree of
one node on the x-axis and of the other node on the y-axis. So each
point in this scatter plot is an edge of the network. Remember that
the degree in real world networks follows a skewed distribution
spanning many orders of magnitude. So, usually, these plots will
have a log-log scale. Figure 31.1 shows the skeleton of such a scatter
plot. For an example network, such scatter would look like the one in
Figure 31.2.
Such a visualization suggests us a way to compute a possible
2
3
2
2
4
4
2
1
4
3
3
3
5
3
4
4
2
1
3
1
3
1
2
(a)
 2
 3
 4
 5
 2
 3
 4
 5
kv
ku
 1
 2
 3
 4
 5
 6
 7
 8
# Edges (x2)
(b)
Figure 31.2: (a) A network with
nodes labeled with their degree.
(b) A scatter plot we can use to
visualize (a)’s degree assorta-
tivity. Each point is a possible
degree combination of an edge.
The data point color tells you
how many edges have that
particolar degree combination.
Usually, this count should also
be log-transformed.

<!-- p.443 -->
quantitative assortativity
443
3 Romualdo Pastor-Satorras, Alexei
Vázquez, and Alessandro Vespignani.
Dynamical and correlation properties of
the internet. Physical review letters, 87(25):
258701, 2001
index of degree assortativity. This is the first of two options you have
if you want to quantify the network’s assortativity. You iterate over
all the edges in the network and put into two vectors the degrees of
the nodes at the two endpoints. Note that each edge contributes two
entries to this vector – unless your network is directed. So, if your
network only contains a single edge connecting nodes 1 and 2, your
two vectors are x = [k1, k2] and y = [k2, k1], with kv being the degree
of node v. Then, assortativity is simply the Pearson correlation
coefficient of these two vectors.
There is only one way to achieve perfect degree assortativiy. In
such a scenario, each node is connected only to nodes with the exact
same degree. This is true only in a clique. Thus, a perfectly degree
assortative network is one in which each connected component is a
clique.
avg(kN(u))
3
4
3
5
ku
u
Figure 31.3: A second strategy
to visualize degree assortativity.
The scatter plot has a point
for each node in the network,
reporting its degree (x axis)
against the average degree of its
neighbors (y axis).
Figure 31.3 shows the second strategy to estimate degree assorta-
tivity in a network. Rather that plotting each edge, we plot each node.
We compare a node’s degree with the average degree of its neighbors.
In a degree assortative network, we expect to see a positive correla-
tion: the more connections the node has, the more connections, on
average, its neighbors have3.
Again, you shouldn’t forget to log-transform the degree values,
given the broad degree distributions of most real world networks.
This also means that you should perform a power fit. The exponent
of such a fit tells you whether the network is degree assortative (if
it’s positive), disassortative (if it’s negative), or non assortative (if it’s
statistically indistinguishable from zero).
Figure 31.4 shows few examples of assortativity in real world net-

<!-- p.444 -->
444
the atlas for the aspiring network scientist
 100
 1
 10
 100
avg(kNu)
ku
(a)
 10
 100
 1000
 1
 10
 100
 1000
 10000
avg(kNu)
ku
(b)
 1
 10
 100
 1000
 1
 10
 100
 1000
avg(kNu)
ku
(c)
 10
 100
 1000
 1
 10
 100
 1000
avg(kNu)
ku
(d)
Figure 31.4: A collection of
assortativity plots for four
real world networks: (a) co-
authorship in scientific pub-
lishing, (b) P2P network, (c)
Internet routers, (d) Slashdot
social network.
4 Marián Boguñá, Romualdo Pastor-
Satorras, and Alessandro Vespignani.
Absence of epidemic threshold in scale-
free networks with degree correlations.
Phys. Rev. Lett., 90:028701, Jan 2003. doi:
10.1103/PhysRevLett.90.028701
5 Alexei Vázquez and Yamir Moreno.
Resilience to damage of graphs with
degree correlations. Phys. Rev. E, 67:
015101, Jan 2003. doi: 10.1103/Phys-
RevE.67.015101
6 F Sorrentino, M Di Bernardo,
G Huerta Cuellar, and S Boccaletti.
Synchronization in weighted scale-free
networks with degree–degree correla-
tion. Physica D: nonlinear phenomena, 224
(1-2):123–129, 2006
7 Márton Pósfai, Yang-Yu Liu, Jean-
Jacques Slotine, and Albert-László
Barabási. Effect of correlations on
network controllability. Scientific reports,
3:1067, 2013
8 Zhen Wang, Lin Wang, Attila Szolnoki,
and Matjaž Perc. Evolutionary games
on multilayer networks: a colloquium.
The European physical journal B, 88(5):124,
2015b
9 Jianxi Gao, Sergey V Buldyrev, Shlomo
Havlin, and H Eugene Stanley. Robust-
ness of a network of networks. Phys.
Rev. Lett., 107:195701, Nov 2011. doi:
10.1103/PhysRevLett.107.195701
works. Coauthorship is assortative: if I have a lot of coauthors, on
average, they have a lot of coauthors too. Gowalla is disassortative:
users with few friends likely attach to hubs. Slashdot is still disas-
sortative, but it is the closest we could find to show what a neutral
network looks like: one where my degree doesn’t tell me anything
about my neighbors’ degree.
Note that, for real world networks, we usually aggregate in the
same data point all nodes with the same degree. Thus what we’re
plotting is actually the average degree of all neighbors of all nodes of
degree k. Otherwise, we would have an unreadable cloud of points
at low degree values, since most nodes in real world networks have a
degree equal to one or two.
Degree assortativity is a super important property for your net-
work. Degree correlations radically change many network dynam-
ics4,5,6,7. This is especially true when you have multilayer networks
and we’re looking at assortativity inter-layer besides intra-layer8.
Meaning: if I am a hub in one layer, am I also a hub in the other
layers? We touched the topic in Section 22.4. If the answer to this
question is yes, failure-resistant layers become failure-prone9,10.
There is a curious tension between degree assortativity and other
common statistical properties of real world networks. For instance,
we just saw that scientific collaboration is an assortative network.
However, we also know it has a broad degree distribution.
The two properties clash against each other: assortativity means
that hubs connect to hubs, but in a network with a heavy-tailed
degree distribution there are few huge hubs and many one-degree

<!-- p.445 -->
quantitative assortativity
445
10 Jia Shao, Sergey V Buldyrev, Shlomo
Havlin, and H Eugene Stanley. Cascade
of failures in coupled network systems
with multiple support-dependence
relations. Phys. Rev. E, 83:036116, Mar
2011. doi: 10.1103/PhysRevE.83.036116
11 Marián Boguná, Romualdo Pastor-
Satorras, and Alessandro Vespignani.
Cut-offs and finite size effects in scale-
free networks. The European Physical
Journal B, 38(2):205–209, 2004
12 Marián Boguñá and Romualdo Pastor-
Satorras. Class of correlated random
networks with hidden variables. Phys.
Rev. E, 68:036112, Sep 2003. doi:
10.1103/PhysRevE.68.036112
13 Ramon Xulvi-Brunet and Igor M
Sokolov. Reshuffling scale-free networks:
From random to assortative. Physical
Review E, 70(6):066102, 2004
14 R. Xulvi-Brunet and I. M. Sokolov.
Changing Correlations in Networks:
Assortativity and Dissortativity. Acta
Physica Polonica B, 36:1431, 5 2005
15 Jacob G Foster, David V Foster, Peter
Grassberger, and Maya Paczuski. Edge
direction and the structure of networks.
Proceedings of the National Academy of
Sciences, 107(24):10815–10820, 2010
nodes. The likelihood of connecting a hub to many small nodes
seems too high. In fact, if we were to generate a random version of
the co-authorship network respecting its degree distribution – for
instance via a configuration model (Section 18.1) –, we would obtain
a degree disassortative network11. This makes quite interesting
networks that both have a skewed degree distribution and are degree
assortative! They have some non-trivial machinery driving their
nodes’ connections that cannot be captured by simple models.
The network generators I discussed in Part V weren’t really de-
signed with assortativity in mind. As we just saw, the configuration
model is naturally disassortative, as is preferential attachment and
anything which imposes a power law degree distribution. By defini-
tion, random graphs such as Gn,p are non-assortative.
However, if you start with any synthetic network, there are al-
gorithms to rewire the edges such that the degree distribution will
be preserved, but you will obtain an assortative (or disassortative)
network12,13,14.
This happens through edge swap, as Figure 31.5 shows. First, you
select two connected node pairs. Then you sort them according to
their degree, in the figure the order is nodes 4, 2, 3, 1 (k4 = 6, k2 = 3,
k3 = 2, k1 = 1). The next move depends on whether you want to
induce assortativity or disassortativity. In the first case, you connect
the two nodes with the highest degree to each other, and the two
with lowest degree to each other (Figure 31.5(b)). In the second case,
you do the opposite: connect the highest degree node with the lowest,
and the two middle ones (Figure 31.5(c)).
3
4
2
1
(a)
4
3
2
1
(b)
4
3
2
1
(c)
Figure 31.5: The
(dis)assortativity inducing
model. (a) Select two pairs
of connected nodes (in green
the edges we select). (b) As-
sortativity inducing move. (c)
Disassortativity inducing move.
Note that this swap doesn’t always change the topology nor
alter the characteristics of the network. For instance, if all nodes
have the same degree, the move would not affect assortativity. But,
after enough trials in a large enough network, you’ll see that these
operations will have the desired effect.
Degree assortativity, as I discussed it so far, is defined for undi-
rected networks. There are straightforward extensions for directed
networks15. The standard strategy is to look at four correlation coeffi-

<!-- p.446 -->
446
the atlas for the aspiring network scientist
cients: in-degree with in-degree, in-degree with out-degree (and vice
versa), and out-degree with out-degree.
Obviously, everything I wrote so far on degree assortativity also
applies to any other quantitative attribute you might have on your
nodes. For instance, if you have a social network, it applies to a
person’s age, height, weight, and so on. You can build the scatter-
grams and calculate the best fit to figure out if your social circle sort
themselves according to their height or income.
31.2
Friendship Paradox
You might want to make a double take on Figure 31.4, because it
contains a not-so-obvious but intriguing – and enraging – message.
In Figure 31.6 I focus on one of those assortativity plots, the one
about scientific collaborations. I add an additional line to the plot:
the identity line. This line runs through the part of the plane where
the x axis and the y axis have the same value.
Identity Line
I have fewer 
friends than my 
average neighbor
I have more 
friends than my 
average neighbor
Way more nodes here
than here
100
1
10
100
avg(kNu)
ku
Figure 31.6: The friendship
paradox. The plot shows a
node’s degree (x axis) against
the average degree of its neigh-
bors (y axis). The blue line
is the best fit, while the gray
line is the identity line. Nodes
above the identity line have
fewer friends than their friends’
average.
In other words, the identity line divides the space in two. Above
the identity line we have all the nodes for which, on average, the
neighbor degree is higher than the node’s degree. Below the identity
line it’s the opposite: the node’s degree is higher than the neighbors
degree.
At first glance, the situation seems balanced. There are as many
points above the identity line as there are below. However, remember
that we’re aggregating all nodes with the same degree value in a sin-
gle point. We know that the degree has a broad distribution, because
we visualized it for the co-authorship network before. Therefore,
there are way more nodes above the identity line than below.
That’s the friendship paradox: your friends are, on average, more
