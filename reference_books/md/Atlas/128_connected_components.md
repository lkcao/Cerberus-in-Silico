# V Synthetic Graph Models > Random Graphs > Connected Components

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 242-243. Cite as [Atlas/128_connected_components.md p.N].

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

<!-- p.243 -->
random graphs
243
11 The full mathematical derivation rests
on the assumption that (1 −x/n)n ∼
e−x if n is large. At that point the
derivation follows: |V|(1 −p)|V| =
|V|

1 −|V|p
|V|
|V|
= |V|e−|V|p. If
|V|e−|V|p = 1, as we said we want in the
text, then:
|V|e−|V|p = 1
e−|V|p = |V|−1
e|V|p = |V|
|V|p = ln |V|
p = ln |V|/|V|.
12 Ithiel de Sola Pool and Manfred
Kochen. Contacts and influence. Social
networks, 1(1):5–51, 1978
13 Time for another mathematical
derivation!
¯kl = |V|
l ln ¯k = ln |V|
l = ln |V|/ ln ¯k.
Since in a Gn,p network ¯k = |V|p, you
get the final derivation in the text.
component with |V| nodes is the same of landing tails for |V| times
in a row: (1 −p)|V|. The number of nodes without a connection to a
component with |V| nodes is equal to make |V| attempts – since we
have |V| nodes in our network –, all with that probability of success.
The result is |V|(1 −p)|V|.
Our original question was knowing when there are no nodes
outside the GCC. This is equivalent to say that we want to have fewer
than one node outside GCC. We just said that the number of nodes
outside the GCC is |V|(1 −p)|V|. Thus we want to know for which p
we have |V|(1 −p)|V| < 1. Which is p = ln |V|/|V|.11
Note that ln |V|/|V| tends to be a rather small number as |V|
grows, given that it pits a logarithmic growth in the numerator
against a linear one in the denominator. Thus we discover that ran-
dom graphs tend to have giant components as they grow larger,
which is exactly what we see happening in real world networks. One
point to team Erd˝os-Rényi!
16.4
Average Path Length
Figure 16.6: A simplification of
what happens to the average
path length in Gn,p random
graphs. If the average degree
ends up being four, a random
node – at the center – will have
four neighbors. Each of them,
will contribute on average three
more neighbors when consider-
ing paths of length two.
In a Gn,p network, the number of nodes directly connected to
a node is the average degree. This is the usual expectation as the
connection probability is fixed to p, as we saw in Figure 16.4(a).
In Gn,p we can easily calculate the number of nodes at two hops
from v. This is expected to be the average degree squared because,
on average, each neighbor gives you access to its average degree
number of neighbors – see Figure 16.6 for an example. This goes on
for any number of hops l. The number of nodes at l hops away is ¯kl –
remember that ¯k indicates the average degree of the network.
If we know when ¯kl = |V|, then we know the average path length
of Gn,p: ln |V|/ ln(|V|p)12,13. Note that this is relatively short, unless
