# VII Link prediction > For Simple Graphs > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 342-342. Cite as [Atlas/181_summary.md p.N].

<!-- p.342 -->
342
the atlas for the aspiring network scientist
34 Douglas G Bonett and Thomas A
Wright. Sample size requirements
for estimating pearson, kendall and
spearman correlations. Psychometrika, 65
(1):23–28, 2000
A more sophisticated aggregation methods uses the Kendall τ.
The Kendall τ counts the number of pairwise disagreements: pairs
of edges that have the opposite rankings in the two lists. If in one
list u1, v1 is ranked higher than u2, v2 while the opposite holds in the
other list, then you have a disagreement – this is sort of similar to the
Spearman rank correlation34.
23.8
Summary
1. In link prediction we want to take an observed network and infer
the most likely connections to appear in the future, or the ones
that might already be there but for some reason we aren’t seeing
yet.
2. The most common approach is to compute a score for each pair
of unconnected nodes by using some theory about the topology of
the network. For instance, we can say that usually triangles close
and thus count the number of common neighbors between two
nodes.
3. Other approaches model mesoscale structures of the network
such as communities, or find overexpressed graph patterns in the
network and rank node pairs on whether they are likely to make
more of these patterns appear in the network.
4. Many approaches from other branches of network science can
be used to predict links, for instance ranking algorithms (Katz),
random walk hitting time, stochastic blockmodels, mutual informa-
tion, etc.
5. Nothing stops you from using all the link prediction methods at
once and then aggregate their results. Really, it’s a free country.
23.9
Exercises
1. What are the ten most likely edges to appear in the network at
http://www.networkatlas.eu/exercises/23/1/data.txt accord-
ing to the preferential attachment index?
2. Compare the top ten edges predicted for the previous question
with the ones predicted by the jaccard, Adamic-Adar, and resource
allocation indexes.
3. Use the mutual information function from scikit-learn to im-
plement a mutual information link predictor. Compare it with the
results from the previous questions.
