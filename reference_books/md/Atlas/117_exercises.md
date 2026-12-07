# IV Centrality > Node Ranking > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 224-225. Cite as [Atlas/117_exercises.md p.N].

<!-- p.224 -->
224
the atlas for the aspiring network scientist
14.10
Exercises
1. Based on the paths you calculated for your answer in the previous
chapter, calculate the closeness centrality of the nodes in Figure
13.12(a).
2. Calculate the betweenness centrality of the nodes in Figure
13.12(a). Use to your advantage the fact that there is a bottle-
neck node which makes the calculation of the shortest paths easier.
Don’t forget to discount paths with alternative routes.
3. Calculate the reach centrality for the network in http://www.
networkatlas.eu/exercises/14/3/data.txt. Keep in mind that
the network is directed and should be loaded as such. What’s the
most central node? How does its reach centrality compare with the
average reach centrality of all nodes in the network?
4. What’s the most central node in the network used for the previous
exercise according to PageRank? How does PageRank compares
with the in-degree? (for instance, you could calculate the Spear-
man and/or Pearson correlation between the two)
5. Which is the most authoritative node in the network used for
the previous question? Which one is the best hub? Use the HITS
algorithm to motivate your answer (if using networkx, use the
scipy version of the algorithm).
6. Based on the paths you calculated for your answer in the previous
chapter, calculate the harmonic centrality of the nodes in Figure
13.12(a).
7. Calculate the k-core decomposition of the network in http://www.
networkatlas.eu/exercises/14/7/data.txt. What’s the highest
core number in the network? How many nodes are part of the
maximum core?
8. What’s the degree of centralization of the network used in the
previous question? Compare the answer you’d get by using, as
your centrality measure, the degree, closeness, and betweenness
centrality.

<!-- p.225 -->
15
Node Roles
Sometimes, the differences between nodes can be estimated quanti-
tatively. A person is measurably more or less connected in a social
network. That is what we described in the previous chapter: if you
can estimate the importance of the node (number of connections, cen-
trality, etc), you do so by calculating the corresponding quantitative
measure (degree, betweenness, etc).
Sometimes you cannot put a number to what you’re trying to de-
scribe. What the person is doing in the social network does not have
a quantity, but a quality: she is playing a specific role, which does
not have a countable result. This could be explicitly represented in
your data as a node attribute (Section 7.5): for instance, in a corporate
network, nodes might be explicitly labeled as managers, executive,
technicians, etc. But one thing is clear: in most cases, nodes perform
different roles in the network.
If you don’t have explicit qualitative data, you might want to put
a label on the nodes based on the structural network data. Rather
than being a characteristic of the person by itself, the node role is
determined by her position in the network.
There are many ways to define node roles, dependent on the
aspect of the network you want to describe. The main split in the
literature is on the type of procedure you’re following: unsupervised
or supervised. In unsupervised role learning, no node in your data
has a role and you’re making up your own definition of roles de-
pending on what’s meaningful to you. This is the classical approach,
which I dissect in Sections 15.1 and 15.2. In supervised node learning,
you already have partially labeled data and you want to figure out
what are the underlying rules determining the node roles. This is the
theme of Section 15.3.
