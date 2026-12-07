# IV Centrality > Node Roles > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 235-236. Cite as [Atlas/123_exercises.md p.N].

<!-- p.235 -->
node roles
235
15.4
Summary
1. Going beyond node centrality, we can attach to nodes qualitative
roles, rather than quantitative estimations of their importance.
These qualitative roles are dependent on the node’s position in
the network topology. Traditionally, this is an “unsupervised”
learning task, in which you don’t know any node role and you’re
substantially inventing your own definition.
2. There are many ways to define roles, some well known are brokers
– in between communities –, gatekeepers – on the border of a
community –, and more. A popular algorithm to detect node roles
is Rolx.
3. We can detect nodes playing the same role in a topology by esti-
mating their structural similarity: their tendency of connecting to
the same set of neighbors.
4. Node role could also be a supervised learning problem, where
you have some node roles in your data and you want to discover
the latent rules that determine them. Graph neutral networks
are a popular way to do so. In this technique, we don’t have
(necessarily) a definition of what the role is, but some already
labeled data on which we can train the algorithm.
15.5
Exercises
1. For the network at http://www.networkatlas.eu/exercises/15/
1/data.txt, I precomputed communities (http://www.networkatlas.
eu/exercises/15/1/comms.txt). Use betweenness centrality to
distinguish between brokers (high centrality nodes equally con-
necting to different communities) and gatekeepers (high centrality
nodes connecting with different communities but preferring their
own).
2. Use the network from the previous question to distinguish be-
tween core community nodes (high degree nodes with all their
connections going to members of their own community) and
peripheral community nodes (low degree nodes with all their
connections going to members of their own community).
3. Calculate the structural equivalence of all pairs of nodes from the
network used in the previous question. Which two nodes are the
most similar? (Note: there could be ties)

<!-- p.236 -->
Part V
Synthetic Graph Models
