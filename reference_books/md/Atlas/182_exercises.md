# VII Link prediction > For Simple Graphs > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 342-344. Cite as [Atlas/182_exercises.md p.N].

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

<!-- p.343 -->
for simple graphs
343
4. Use your code to calculate the hitting time (from exercise 3 of
Chapter 11) to implement a hit time link predictor – use the com-
mute time since the network is undirected. Compare it with the
results from the previous questions.

<!-- p.344 -->
1 Jiliang Tang, Shiyu Chang, Charu
Aggarwal, and Huan Liu. Negative link
prediction in social media. In Proceedings
of the eighth ACM international conference
on web search and data mining, pages
87–96. ACM, 2015b
24
For Multilayer Graphs
Link prediction takes a distinctive new flavor when your input is a
multilayer network. In single layer networks, all you have to do is
asking the question: “who will be the next two people to become
friends with each other?” The question becomes harder and more
interesting in multilayer networks. Here you don’t want to only know
which two people will connect next, but also how. Are they going
to be best buds? Work colleagues? Lovers? Enemies? You see that
this new dimension adds a lot of spice to the problem. You don’t
want to make a friend suggestion on Facebook for two people with
a strong connection prediction if you also knew that the connection
type between the two would be an enmity link – and researchers in
social media studies have looked at this problem1.
Multilayer link prediction is the topic of this chapter. We start
from the simplest case where we have only two layers in the network
with a very precise semantic: link prediction in signed networks (Sec-
tion 24.1). We then move on to the generalized case of an arbitrary
number of layers with no clear semantic relationship with each other
(Section 24.2).
24.1
Signed Networks
Social Balance Theory
There are two reasons why signed networks represent the simplest
case of link prediction when your network has multiple different
types of connections. First, signed networks are a subtype of multi-
layer networks with strong constraints on the edges. You can only
have two edge types: positive and negative. Moreover, these edge
types are exclusive: if you have a positive edge between u and v, you
cannot have also a negative one – unless the network is directed and
the edge direction flows in the opposite way. This reduces the search
space for a link predictor.
