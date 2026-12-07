# V Synthetic Graph Models > Random Graphs > Degree Distribution

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 241-242. Cite as [Atlas/127_degree_distribution.md p.N].

<!-- p.241 -->
random graphs
241
16.2
Degree Distribution
What’s the expected degree of a node in a Gn,p network with 9 nodes?
Well, we start by looking at the first potential connection and toss a
coin. We do that for every possible node in the network. Since this
is independent, if the probability of connection is 50% and we make
8 tosses – one per potential neighbor –, on average we expect 8 × 0.5
head flips: 4, plus minus a small random fluctuation.
x
% nodes
with k = x
k
p(|V| - 1)
(a)
x
% nodes
with k = x
G(n, p)
Real World
(b)
Figure 16.4: (a) The typical
degree distribution of Gn,p net-
works. (b) Comparing a Gn,p
degree distribution with one
that you would typically get
from a real world network.
A process like that generates a binomial distribution, where most
nodes have a specific degree: p times the number of nodes minus one
– because we avoid creating self loops. This is the average degree of
the network. Figure 16.4(a) shows an example of a random degree
distribution. Very few nodes have a much lower or much higher
degree, because of how rarely you will get many heads or tails in a
row from a fair coin.
Although the result is a binomial, many papers studying the
degree distributions of random graphs use a Poisson distribution
instead. They are practically identical, so this choice doesn’t really
matter – specifically a binomial becomes equivalent to a Poisson
when the number of trials is very large and the expected number of
successes remains fixed (see Section 3.2). We use a Poisson because
the parameters regulating it make it easier to calculate the things that
interest us – they all depend on a single parameter: ¯k, the average
degree.
The random graph’s degree distribution is at odds with most real
world networks which, as we saw in Section 9.3, have many nodes
with low degree. Moreover, the outliers with many connections – the
hubs – in real networks have a much higher degree than the highest
degrees you’ll find in a random network. See Figure 16.4(b) for an
example. So this is the first pain point of random networks: their
degree distributions don’t match the skewed ones we observe in the
real world. Where is the real world broad degree distribution coming
from? That’s a question for Section 17.3.

<!-- p.242 -->
242
the atlas for the aspiring network scientist
7 Paul Erd˝os and Alfréd Rényi. On the
strength of connectedness of a random
graph. Acta Mathematica Hungarica, 12
(1-2):261–267, 1961
8 Paul Erdos and Alfréd Rényi. On the
existence of a factor of degree one of a
connected random graph. Acta Math.
Acad. Sci. Hungar, 17(3-4):359–368, 1966
9 Dimitris Achlioptas, Raissa M D’souza,
and Joel Spencer. Explosive percolation
in random networks. Science, 323(5920):
1453–1455, 2009
10 Raissa M D’Souza and Michael
Mitzenmacher. Local cluster aggregation
models of explosive percolation. Physical
review letters, 104(19):195702, 2010
16.3
Connected Components
Besides broad degree distributions, we’re interested in giant compo-
nents, because all real world networks seem to have them. Remember
that giant components are components that include the vast majority
of – or even all – the nodes of the network, see Section 10.4 for a
refresher.
High p
Low p
(a)
p
% nodes in LCC
x
(b)
Figure 16.5: (a) The effect of
p on Gn,p’s connectivity. (b)
The evolution of the number
of nodes in the largest con-
nected component of Gn,p as p
changes.
In a Gn,p graph, the presence of a giant component is dependent
on p. As it is easy to see from Figure 16.5(a), if p is high there are
a lot of edges, if it is low there are few and the graph could be dis-
connected. One could make a plot, showing for which values of
p we have how many nodes in the largest connected component.
One could expect a linear relationship, but that is not what we see:
there is a special value of p for which we observe a phase transi-
tion – which I show in Figure 16.5(b) –: if p is lower than that value
there is no giant component, if p is higher then most nodes are in the
GCC7,8,9,10.
Can we determine this magical value of p? Logically, a node
cannot be part of any component if it doesn’t have an edge. If the
average degree is less than one, many nodes won’t have edges. Thus
they cannot be part of the largest connected component. When the
average degree is higher than one, the giant component appears.
Thus the magical value of p is 1/|V|.
So this is the value beyond which we start to see the largest con-
nected component gobbling up the majority of the network’s nodes.
But there is another question. Is there a value of p such that all nodes
are part of the giant component? This is equivalent of asking: when
do we have fewer than one node without connections to the giant
component? We start with the probability of connecting a node u
with a node v. This is p. It follows that the probability of u and v
not to connect is 1 −p. Generalizing this, having no connection to a
