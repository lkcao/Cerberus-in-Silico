# VIII The Hairball > Network Sampling > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 428-429. Cite as [Atlas/226_exercises.md p.N].

<!-- p.428 -->
428
the atlas for the aspiring network scientist
5. Variants of random walk exploration are: Metropolis-Hastings,
where we have a probability of refusing visiting high degree nodes;
and Re-Weighted, where we correct the statistical properties of the
sample after we collected it.
6. When sampling from real API systems one has to be careful that
the throughput in edges per second is not necessarily a good
indicator of how quickly you can gather a representative sample.
Due to pagination, high-throughput sources might return smaller
samples.
7. A related problem is network completion: given an incomplete
sample of a network, find the best strategy to complete the sample
in the least number of queries possible.
29.7
Exercises
1. Perform a random walk sampling of the network at http://www.
networkatlas.eu/exercises/29/1/data.txt. Sample 2,000 nodes
(1% of the network) and all their connections (note: the sample
will end up having more than 2,000 nodes).
2. Compare the CCDF of your sample with the one of the original
network by fitting a log-log regression and comparing the ex-
ponents. You can take multiple samples from different seeds to
ensure the robustness of your result.
3. Modify the degree distribution of your sample using the Re-
Weighted Random Walk technique. Is the estimation of the expo-
nent of the CCDF more precise?
4. Modify your random walk sampler so that it applied the Metropolis-
Hastings correction. Is the estimation of the exponent of the CCDF
more precise? Is MHRW more or less precise than RWRW?

<!-- p.429 -->
Part IX
Mesoscale
