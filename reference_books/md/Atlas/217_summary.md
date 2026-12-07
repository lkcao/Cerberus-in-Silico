# VIII The Hairball > Uncertainty & Measurement Error > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 410-410. Cite as [Atlas/217_summary.md p.N].

<!-- p.410 -->
410
the atlas for the aspiring network scientist
the final result is {2/0.2, 3/0.5, 4/0.5}.
As you can see the three theories give three very different results.
The differences are not only quantitative, but also qualitative: you get
results that are truly incompatible with each other – a distribution, an
interval, a set of classes.
28.5
Summary
1. Network data is not immune to measurement error. There could
be missing or extra edges/nodes, and incorrectly reported features
such as edge direction, weight, or any sort of edge/node attribute.
2. To correct measurement errors you need to have a model of your
errors. If you know the type of errors you are getting, then you can
use statistical methods to infer the most likely true value, based on
the measurements you observe. This, however, requires to measure
your network multiple times – which is unusual in network data.
3. One can sidestep the requirement of measuring the network mul-
tiple times by having an accurate model of the generating process
of the network. Then one can generate many synthetic versions
of the observed data, as if they were multiple measurements. The
downside being that one now has to have an accurate model of the
network, which can be tricky.
4. If one has data about the probability of existence of an edge, then
they can work directly with probabilistic networks – network
whose edges have probability values. To analyze them, one has to
create all the possible networks – which are 2|E| because each edge
can exist or not exist. Then they can calculate a measure of interest
in all possible worlds and average it with the probabilities of each
possible world.
5. Since there are so many possible worlds, there are specialized
techniques to reduce the computational complexity and estimate
the probability distribution of given network measures such as the
degree, betweenness centrality, connected components, and more.
6. One can work with alternative approaches to deal with uncer-
tainty and create different types of networks with uncertain data,
which will give different interpretations (and results) with the
same data.
28.6
Exercises
1. Consider the network at http://www.networkatlas.eu/exercises/
28/1/data.txt. This is an undirected probabilistic network with
