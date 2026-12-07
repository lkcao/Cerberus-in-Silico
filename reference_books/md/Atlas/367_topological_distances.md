# XII Holistic Network Analysis > Topological Distances

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 697-697. Cite as [Atlas/367_topological_distances.md p.N].

<!-- p.697 -->
48
Topological Distances
In the previous chapter we learned how to estimate the distance
between two vectors describing the occupancy of sets of nodes in the
same network. In that problem, you get two vectors with |V| entries,
and you calculate their distance on the same network topology. We
called this “node vector distance”, a certain type of “network dis-
tance”. There are other ways one could interpret the term “network
distance”. I group them all in this chapter.
Specifically I talk about:
• Network similarity (Section 48.1): how to tell if two graphs G1 and
G2 have a similar topology;
• Network alignment (Section 48.2): finding nodes in G1 that are
similar to nodes in G2, so that we could couple them and consider
G1 and G2 as two layers of a multilayer network;
• Network fusion (Section 48.3): given multiple observations of
a network, combine them to create a summary that is the most
similar to all observations.
48.1
Network Similarity
By far, the most common and popular way to intend the term “net-
work distance” is as the opposite of the similarity between two
networks. The term “network similarity” is, unfortunately, rather
ambiguous, and you might find papers dealing with very different
problems but using the same terminology. For instance, one could
intend “network similarity” as a measure of how similar two nodes
are (see Section 15.2). Or one could be talking about “similarity net-
works”, which are ways to express the similarities between different
entities by connecting the ones that are the most similar to each other
– something you might do via bipartite projections (Chapter 26).
