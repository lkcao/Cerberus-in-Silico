# III Simple Properties > Degree > Degree Distributions

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 141-145. Cite as [Atlas/070_degree_distributions.md p.N].

<!-- p.141 -->
degree
141
18 Paul Erd˝os and Miklós Simonovits. Su-
persaturated graphs and hypergraphs.
Combinatorica, 3(2):181–192, 1983
19 Alain Bretto. Hypergraph theory: An
introduction. Mathematical Engineering.
Cham: Springer, 2013
other. In my example, the normalized Layer Relevance of the orange
dimension for u is still 2/3, but it turns to 1/6 for the blue and the
purple one, because they have to share the remaining 1/3 of u’s
neighbors.
Hyper
As one might expect, allowing edges to connect an arbitrary number
of nodes – rather than just two – does unspeakable things to your
intuition of the degree. We can still keep our usual definition: the
degree in a hypergraph is the number of hyperedges to which a node
belongs – or: the number of its hyper-connections18,19. However, if
you take any step further, all hell breaks loose. The number of neigh-
bors has no relationship whatsoever with the number of connections:
with a single hyperedge you can connect a node with the entirety of
the network. Also the average degree is something tricky to calculate.
Forget about ¯k = 2|E|/|V|: if a single hyperedge can connect the
entire network, then |E| = 1, but ¯k = |V|.
Things are a bit less crazy for uniform hypergraphs – where we
force hyperedges to always have the same number of nodes. Which
might explain why they’re a much more popular thing to study,
rather than arbitrary hypergraphs. I’ll deal with the generalization of
the degree for simplicial complexes in Section 34.1, because it opens
possibilities much more vast than the space I can allow them to have
here.
9.2
Degree Distributions
The degree of a node only gives you information about that node.
The average degree of a network gives you information about the
whole structure, but it’s only a single bit of data. There are many
ways for a network to have the same average degree. It turns out that
looking at the whole degree distribution can shed light on surprising
properties of the network itself. Since degree distributions can be so
important, generating and looking at them is a second nature for a
network scientist. As a consequence, there are a lot of standardized
procedures you want to follow, to avoid confusing your reader by
breaking them.
Let’s break down all the components of a good degree distribution
plot. First, the basics. What’s a degree distribution? At its most
simple, it is just a degree scatter plot: the number of nodes with a
particular degree. The degree should be on the x axis and the number
of nodes on the y axis, just as I do in Figure 9.8. Commonly, one
would normalize the y axis by dividing its values by the number of

<!-- p.142 -->
142
the atlas for the aspiring network scientist
Degree
# Nodes
1
2
2
2
3
Figure 9.8: The degree scatter
plot (left) of the graph on the
right.
20 Holger Ebel, Lutz-Ingo Mielsch, and
Stefan Bornholdt. Scale-free topology of
e-mail networks. Physical review E, 66(3):
035103, 2002
21 Victor M Eguiluz, Dante R Chialvo,
Guillermo A Cecchi, Marwan Baliki,
and A Vania Apkarian. Scale-free brain
functional networks. Physical review
letters, 94(1):018102, 2005
22 Reka Albert. Scale-free networks in
cell biology. Journal of cell science, 118(21):
4947–4957, 2005
nodes in the network. At this point, the y axis is the probability of
a node to have a degree equal to k, not simply the node count. That
makes it easier to compare two networks with a different node count.
Figure 9.9(a) shows you the degree distribution of protein-protein
interaction for the Saccharomyces Cerevisiae, the beer bug. An inter-
esting pattern is that there are lots of nodes with few interactions,
and few nodes with many. As a consequence, we end up with all our
datapoints concentrated in the same part of the plot, and it’s difficult
to appreciate both the low- and the high-degree structure. These
degree patterns are more evident and easy to see when represented
on a log-log scale, as Figure 9.9(b) shows, which stretches out the
low-degree area while compressing the high-degree one.
 0
 0.05
 0.1
 0.15
 0.2
 0.25
 0.3
 0.35
 0.4
 0.45
 0.5
 0 10 20 30 40 50 60 70 80 90 100
p(k)
k
(a)
 0.001
 0.01
 0.1
 1
 1
 10
 100
p(k)
k
(b)
Figure 9.9: The degree distri-
bution of the protein-protein
interaction network. The distri-
butions are the same, but in (a)
we have a linear scale for the x
and y axes, which is replaced in
(b) by a log-log scale.
So, we just discovered that this protein-protein interaction network
has something peculiar. The baseline assumption would be that
nodes connect at random. If that were the case, we would expect the
degree to distribute normally, in a nice bell-shape – see Chapter 16.
But Figure 9.9(b) is not what a normal distribution looks like. The
vast majority of nodes have a very low degree, and a few giant hubs
have a degree much larger than average. Is this common?
Yes it is. Most real world networks would show such a broad
distribution: email exchanges20, synapses in the brain21, internal cell
interactions22. Take a look at the degree distribution zoo in Figure
9.10. To put it simply: in most networks we have many orders of

<!-- p.143 -->
degree
143
10-4
10-3
10-2
10-1
100
 1
 10
 100
 1000
p(k)
k
(a)
10-4
10-3
10-2
10-1
100
100
101
102
103
104
p(k)
k
(b)
10-4
10-3
10-2
10-1
100
 1
 10
 100
 1000
p(k)
k
(c)
10-4
10-3
10-2
10-1
100
100
101
102
103
104
p(k)
k
(d)
Figure 9.10: The degree dis-
tributions of many real-world
networks: (a) coauthorship in
scientific publication [Leskovec
et al., 2007b]; (b) coappearance
of characters in the same comic
book [Alberich et al., 2002]; (c)
interactions of trust between
PGP users [Boguñá et al., 2004];
(d) connections through the
Slashdot platform [Leskovec
et al., 2009].
23 Staša Milojevi´c. Power law distribu-
tions in information science: Making the
case for logarithmic binning. Journal
of the American Society for Information
Science and Technology, 61(12):2417–2425,
2010
magnitude between the minimum and the maximum degree (x axis),
and between the most and least popular degree value (y axis). This is
not what scientists initially expected. And when things are not as we
expected, we all get excited and start wonder why.
Before exploring these questions we need to finish our deep dive
into how to generate and visualize a proper degree distribution. The
disadvantages of the degree scatter plots is that they’re a bit messy.
The physicists in the audience would want a true functional form.
But one cannot do that if we have such a broad scatter, especially for
high degree values: the wide range of degree values carried only by a
node in the network generate what we call a fat tail (Section 3.1).
There are two ways to do it. The first is to perform a power-
binning of your x axis23. Rather than drawing a point for each
distinct degree value you have in your network, you can lump to-
gether values into larger bins. Using equally-sized bins – with the
same increment for the entire space – doesn’t work very well: for low
degree values you’re putting together very populated bins, while
for high degree values usually the distribution is so dispersed that
you aren’t actually grouping together anything. See Figure 9.11(b)
for an example. In Figure 9.11(b) we completely lost the head of the
distribution – the low degree values are all lumped together – and,
while less prominent, the fat tail is still there.
That’s why you do power binning. You start with a small bin size,
usually equal to 1. Then each bin becomes progressively larger, by a
constant multiplicative factor. At first, the bins are still small. But, as
you progress, the bins start to be large enough to group a significant

<!-- p.144 -->
144
the atlas for the aspiring network scientist
10-4
10-3
10-2
10-1
100
 1
 10
 100
 1000
p(k)
k
(a) Regular scatter.
100
101
102
103
100
101
102
103
p(k)
k
(b) Equal size binning.
100
101
102
103
100
101
102
103
p(k)
k
(c) Powerbinning.
Figure 9.11: The degree dis-
tribution of the PGP trust
network.
24 An example of power binning,
starting with size 1 and increas-
ing the bin size by 10% at each
step: [1, 2, 3, 5, 6, 8, 9, 11, 14, ...,
1410, 1552, 1709, 1881, 2070, 2278, ...]
portion of your space24. A good power bin choice can make the plot
clearer, as the one in Figure 9.11(c). In Figure 9.11(c) we saved the
head of the distribution and further reduced the fat tail.
One can do better than Figure 9.11(c), that’s why in network
papers you rarely see power-binned distributions. An issue of power-
binning is that it forces you to make a choice: to determine the bin
size function. Having a choice is a double-edged sword: it opens you
to the possibility of tricking yourself into seeing a pattern that is not
there.
The most common way to visualize degrees is by drawing cumula-
tive distributions (CDF), or – to be more aligned with the convention
you’ll see everywhere – the complement of a cumulative distribution
(CCDF). We can transform a degree histogram into a CCDF by chang-
ing the meaning of the y-axis. Rather than being the probability of
finding a node of degree equal to k, in a CCDF this is the probability
of finding a node of degree k or higher. This is not a scattergram any
more, but a function, which helps us when we need to fit it. Figure
9.12 shows an example, where we go from a degree histogram to its
equivalent CCDF.
p(k>=x)
x
Degree
# Nodes
Figure 9.12: The degree scatter
plot (left) and its corresponding
complement of the cumulative
distribution (CCDF).
We can see the relationship of our protein-protein network more
clearly in Figure 9.13. It appears that, in log-log space, the relation-
ship between degree and the number of nodes with a given degree
is fixed. This relationship can be approximated with a straight line
– at least asymptotically: in Figure 9.13(b) you can see that the head

<!-- p.145 -->
degree
145
 0.001
 0.01
 0.1
 1
 1
 10
 100
p(k)
k
(a)
 0.001
 0.01
 0.1
 1
 1
 10
 100
p(k>=x)
x
(b)
Figure 9.13: The degree distri-
bution of the protein-protein
interaction network. The distri-
butions are the same and are
both in log-log scale, but in (a)
we have the degree histogram,
and in (b) we show the CCDF
version (with the best fit in
blue).
25 Mark EJ Newman. Power laws,
pareto distributions and zipf’s law.
Contemporary physics, 46(5):323–351,
2005b
doesn’t really fit. Is this a coincidence, or does it have meaning? To
answer this question we need to enter in the wonderful world of
power-law degree distributions and scale free networks.
9.3
Power Laws and Scale Free Networks
In statistics, a power law is a functional relationship between two
quantities, where a relative change in one quantity results in a pro-
portional relative change in the other quantity. The relation is inde-
pendent of the initial size of those quantities: one quantity varies as a
power of another. I show what I mean in Figure 9.14: each time you
move on the x-axis by a specific increment, you also always move on
the y-axis by a fixed function of that x increment, no matter where
you are in the distribution (head, tail, or middle).
0.001
0.01
0.1
1
1
10
100
p(k>=x)
x
Figure 9.14: An example of
power law, showing how the
red line always goes down by
the same proportion as its right
movement, no matter if we look
a head, middle or tail.
You can find power laws in nature in many places: the frequencies
of words in written texts, the distribution of earthquake intensities,
etc... To grasp the concept you need a visual example, and my fa-
vorite is moon craters25. You can see in Figure 9.15 there are a lot of
tiny craters caused by small debris and a huge one. This is fractal
self-similarity: if the moon were an infinite plane, you could zoom
in and out the picture and the size distributions would be the same.
This is the scale invariance I’m talking about: no matter the zoom, the
