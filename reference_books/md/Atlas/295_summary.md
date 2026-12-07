# X Communities > Overlapping Coverage > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 559-559. Cite as [Atlas/295_summary.md p.N].

<!-- p.559 -->
overlapping coverage
559
38.8
Summary
1. In real world networks, communities can overlap, meaning that
nodes can be part of multiple communities at the same time. For
instance, you’re part of both the community of your high school
friends, and of your university colleagues.
2. Many quality measures like modularity or mutual information
cannot deal with overlapping communities. Thus we have several
extensions that allow them to take into account node-sharing
communities.
3. Disjoint community discovery algorithms can be adapted to
find overlapping communities, for instance by means of fuzzy
clustering: each node is given a “belonging coefficient” for each
community, and can have multiple coefficients larger than zero.
4. Explicit structural approaches define the structure of an over-
lapping community and attempt to find it in the network. For
instance, by percolating cliques, or splitting nodes so that each of
their copies can belong to different communities.
5. Alternatively, one can divide edges into communities rather than
nodes. In such approaches, the nodes belong to all communities to
which their connections belong.
6. Overlapping communities put our classical community definition
in crisis: if it is true that the more communities two nodes share
the more likely they are connected, then the overlap of multiple
communities is denser than the communities themselves, i.e. there
are more links going outside communities than inside.
38.9
Exercises
1. Use the k-clique algorithm to find overlapping communities in the
network at http://www.networkatlas.eu/exercises/38/1/data.
txt. Test how many nodes are part of no community for k equal to
3, 4, and 5.
2. Compare the k-clique results with the coverage in http://www.
networkatlas.eu/exercises/38/2/comms.txt, by using any varia-
tion of overlapping NMI from https://github.com/aaronmcdaid/
Overlapping-NMI. For which value of k do you get the best perfor-
mance?
3. Implement the ego network algorithm: for each node, extract its
ego minus ego network and apply the label propagation algorithm,
