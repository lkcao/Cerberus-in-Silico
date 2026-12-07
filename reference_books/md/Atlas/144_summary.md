# V Synthetic Graph Models > Generating Realistic Data > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 272-273. Cite as [Atlas/144_summary.md p.N].

<!-- p.272 -->
272
the atlas for the aspiring network scientist
no element in the sequence, because it has no preceding nodes.
The second node contributes only one element to the sequence: 0
if it doesn’t connect to the first node, 1 otherwise. The third node
contributes two values, one for its edge with the first node and one
for the second node, and so on.
1
1,0
0,1,1
0,0,1,1
5
4
2
3
1
1
1
2
3
2
1
3
2
1
4
Figure 18.16: The GraphRNN
workflow. From left to right, we
progressively add new nodes,
in the form of an extension of
the sequence representing the
connections.
In practice, GraphRNN expands the sequence, by adding the nth
node (graph-level update) as a new subsequence of length n −1 (edge-
level update). Figure 18.16 shows a simple iteration. These updates
are implemented via autoregressive models (see Section 45.3).
18.5
Summary
1. The configuration model is a way to have a synthetic network with
an arbitrary degree distribution. However, if you don’t allow for
parallel edges or self loops, the degree distribution is likely only
going to be approximated.
2. Stochastic block models can recreate a community structure by
taking as input a node partition and the probabilities of connecting
to nodes inside the same community and between communities.
3. The GN and LFR benchmark were created to test community
discovery algorithms. The GN benchmark creates equal size
communities and normal degree distributions, while LFR is able to
return power-law degree distributions and communities of varying
size.
4. Kronecker graphs are generated from a simple seed matrix to
which you recursively apply the Kronecker product, creating high
clustering networks with shifted power law degree distributions
and communities.
5. Alternatively, you can make a random geometric graph, by placing
nodes uniformly on an n-dimensional space and connecting nodes
to all their closest neighbors, at a maximum distance that you can
set as parameter.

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
