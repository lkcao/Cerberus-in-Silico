# V Synthetic Graph Models > Generating Realistic Data > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 273-274. Cite as [Atlas/145_exercises.md p.N].

<!-- p.273 -->
generating realistic data
273
6. Finally, you can learn a neural network representation from your
original (set of) network(s), which will be able to generate more
synthetic networks with comparable properties to your original
one(s).
18.6
Exercises
1. Generate a configuration model with the same degree distribution
as the network in http://www.networkatlas.eu/exercises/18/1/
data.txt. Perform the Kolmogorov-Smirnov test between the two
degree distributions.
2. Remove the self-loops and parallel edges from the synthetic
network you generated in the previous question. Note the % of
edges you lost. Re-perform the Kolmogorov-Smirnov test with the
original network’s degree distribution.
3. Generate an LFR benchmark with 100, 000 nodes, a degree expo-
nent α = 3.13, a community exponent of 1.1, a mixing parameter
µ = 0.1, average degree of 10, and minimum community size of
10, 000. (Note: there’s a networkx function to do this). Can you
recover the α value by fitting the degree distribution?
4. Use kron function from numpy to implement a Kronecker graph
generator. Plot the CCDF degree distribution of a Kronecker graph
with the following seed matrix multiplied 4 times (setting the main
diagonal to zero once you’re done):
A =





1
1
1
0
1
1
1
0
1
1
1
1
0
0
1
1






<!-- p.274 -->
19
Evaluating Statistical Significance
One of the big issues when it comes to analyzing complex networks
is that, usually, you only have one network to base your observations
on. Therefore, whenever you observe a given property – power
law degree distribution, reciprocity, clustering – you don’t have the
statistical power to claim that what you’re observing is interesting.
You need to have multiple versions of your network, a null model, to
test your observation. If keeping everything fixed about a network
minus the property of interest gives you something indistinguishable
from your observation, then you know that the particular feature
arose at random. There is no fundamental non-random force behind
it.
To do so, you need to generate a (set of) synthetic graph(s), which
is why I put this chapter in this part of the book. In other words,
you consider your observed network as part of a family of networks,
which all have the same fixed properties. Then you ask if the one you
did not fix is also a typical characteristic of this family of networks. If
it is, then it’s not an interesting discovery. If it isn’t, the deviation of
the network from its family is interesting.
As far as I know, there are two ways to generate this network
family: the easy way – network shuffling, Section 19.1 –, and the right
way – the Exponential Random Graph approach, Section 19.2.
19.1
Network Shuffling
Network shuffling is a way to generate synthetic networks that is
based on directly manipulating your observed network. At a fun-
damental level, it is a process of rewiring edges for a given number
of times, until we think that we are sufficiently far from the start-
ing point. I call this the “easy” way because, as we’ll see in a mo-
ment, the process is usually straightforward. On the other hand, this
method is significantly less rigorous than the Exponential Random
Graph model (ERGM), and thus should be used only when you don’t
