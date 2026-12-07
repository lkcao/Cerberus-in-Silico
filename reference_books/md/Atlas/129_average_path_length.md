# V Synthetic Graph Models > Random Graphs > Average Path Length

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 243-244. Cite as [Atlas/129_average_path_length.md p.N].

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

<!-- p.244 -->
244
the atlas for the aspiring network scientist
p is really low. Which is another thing that Gn,p graphs have in
common with real world networks. It seems that these random
graphs are not too shabby when it comes to reproducing real world
properties!
16.5
Clustering
What’s the clustering of a Gn,p network? Remember Section 12.2:
the local clustering CCv of a node v is number of triangles over the
number of triads centered in v. The number of triads, as we saw then,
is the number of possible edges among neighbors: ¯k(¯k −1)/2. We can
use ¯k instead of kv, because any v in a Gn,p graph is expected to have
an average degree. That’s the denominator of CCv.
The numerator of CCv is the number of triangles centered of
v. This is the probability an edge exists (p), times the number of
possible edges among neighbors. Again, on the basis of Section 12.2,
we know that the number of possible edges among neighbors is
¯k(¯k −1)/2.
CCv =
# Trianglesv
# of Tripletsv
# Triplets = n * (n - 1)
2
# neighbors = k
# edges among
neighbors
p * # possible
edges among
neighbors
p
k * (k - 1)
2
p *
k * (k - 1)
2
Every node has the same
(So it’s also the average cc)
Much lower than the
one of real world networks!
Figure 16.7: The derivation of
the clustering coefficient of a
random Gn,p network.
If we say, for simplicity, that ¯k(¯k −1)/2 = x, then our CCv formula
looks like: CCv = px/x = p. This means that the clustering coeffi-
cient doesn’t depend on any node characteristic, and it’s expected
to be the same – equal to p – for all nodes. Figure 16.7 provides a
graphical version of this derivation.
Compared to real world networks, p is usually a very low value
for the clustering coefficient. In real world networks, it’s more likely
to close a triangle than to establish a link with a node without com-
mon neighbors. Thus the clustering coefficient tends to be higher
than simply the probability of connection. This is a second pain point
of Erd˝os-Rényi graphs when it comes to explain real world prop-
erties, after the lack of a realistic degree distribution, as we saw in
Section 16.2. Such a low clustering usually implies also the absence of
