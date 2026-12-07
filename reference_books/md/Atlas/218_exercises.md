# VIII The Hairball > Uncertainty & Measurement Error > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 410-412. Cite as [Atlas/218_exercises.md p.N].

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

<!-- p.411 -->
uncertainty & measurement error
411
four columns: the two connected nodes, the probability of the edge
existing and the probability of the edge non existing. Generate all
of its possible worlds, together with their probability of existing.
(Note, you can ignore the fourth column for this exercise)
2. Calculate the probabilistic degree distribution of the network used
in exercise 1. (Note, you can ignore the fourth column for this
exercise)
3. Estimate the reliabilities of node 4 from the previous network with
each of the other nodes in the network. (Note, you can ignore the
fourth column for this exercise)
4. Calculate the length of the shortest path between node 2 and node
4 in the previous network using fuzzy logic, assuming that the
third column reports the probability of the edge to have weight 1
and the fourth column reports the probability of the edge to have
weight 2.

<!-- p.412 -->
29
Network Sampling
Sometimes, having a good edge induction or network backboning
technique still doesn’t help you. Sometimes you’re observing a
network directly and it’s just a hairball. In these cases, it’s useful to
make a step back and consider that the act of observation in itself is
not neutral. We decide what to focus on, whether we do it because
of our interests, or simply because of data availability. If we could
zoom out, we would see the structure, as Figure 29.1 shows. When
you’re unable or unwilling to look at the entire network you have to
perform network sampling.
(a)
(b)
Figure 29.1: A representation
of the sampling conundrum.
(a) The sample you’re able to
observe looks like a hairball,
with everything connected with
everything else. (b) Zooming
out to the whole structure
shows a different story, with a
clear community structure we
could not observe due to the
improper sample.
“Network sampling” means to extract from your network a
smaller version of it. This smaller version, the sample, should be
a representative subset of the data. By “representative” we mean that
the property you’re interested in studying should be more or less the
same in the sample as in the network at large. For instance, if you’re
interested in estimating the clustering coefficient, extracting the only
triangle from a large network which otherwise has none wouldn’t be
a good sampling. The sample’s clustering is one, while the network
at large has a clustering approaching to zero. Put it in other words, a
proper network sampling will ensure that the tiny sliver you observe
is carrying the properties of the whole structure you’re interested in.
Sampling can be extremely important also in new emerging scenarios,
as it is fundamental for some types of graph neural networks to be
able to deal with gigantic graphs (Section 45.5).
