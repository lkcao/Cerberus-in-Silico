# VII Link prediction > For Simple Graphs > Hierarchical Random Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 331-332. Cite as [Atlas/178_hierarchical_random_graphs.md p.N].

<!-- p.331 -->
for simple graphs
331
11 Aaron Clauset, Cristopher Moore,
and Mark EJ Newman. Hierarchical
structure and the prediction of missing
links in networks. Nature, 453(7191):98,
2008
∑
z∈Nu∩Nv
1
kz
. The only difference with Adamic-Adar is that the scaling
is assumed to be linear rather than logarithmic. Thus, Resource
Allocation punishes the high-degree common neighbors more heavily
than Adamic-Adar. You can see that the difference between kz and
log kz is practically nil for low values of kz, but balloons when kz is
high.
One could make a more complex version of the Resource Alloca-
tion index by assuming that the bandwidth of each node and of each
link is not fixed. Thus the amount of resources u sends can change,
and the amount of resources that can pass through the (u, v) link can
also be different from the one passing through other edges.
23.5
Hierarchical Random Graphs
With the Hierarchical Random Graph (HRG) model11 we start to look
at different approaches to link prediction. Its main difference with
what we saw so far is that in HRG we’re not just looking at pairs of
nodes and their neighbors, but at the entire network. First we look
at all connections and we create a hierarchical representation of it
that fits the data. In practice, we want to group nodes in the same
part of the hierarchy if they have a high chance of connecting. In our
recurring example, the field of study of the scientist is a good way to
group nodes. Then we say that it is more likely for nodes in the same
part of the hierarchy to connect in the future if they haven’t done so
yet. Making a long path through this hierarchy to establish a new
connection is less likely – see Figure 23.5.
Radioactivity
Physics
Human
Computers
NASA
STEM
Likely
Unlikely
Figure 23.5: An example of a
Hierarchical Random Graph
link prediction. The hierarchy
fits the observed connections,
showing that researchers in the
same field are more likely to
connect. Then HRG looks at
pairs of nodes in the same part
of the hierarchy that are not yet
connected, and gives them a
higher score.
In HRG we’re basically saying that communities matter: it is more
likely for nodes in the same community to connect. Thus we fit the
hierarchy and then we say that the likelihood of nodes to connect is
proportional to the edge density of the group in which they both are.
If the nodes are very related, the group containing both nodes might

<!-- p.332 -->
332
the atlas for the aspiring network scientist
12 Michele Berlingerio, Francesco Bonchi,
Björn Bringmann, and Aristides Gionis.
Mining graph evolution rules. In joint
European conference on machine learning
and knowledge discovery in databases,
pages 115–130. Springer, 2009
13 Björn Bringmann, Michele Berlingerio,
Francesco Bonchi, and Arisitdes Gionis.
Learning and predicting the evolution
of social networks. IEEE Intelligent
Systems, 25(4):26–35, 2010
be a semi-clique with almost maximum density; if the nodes are
far apart, the group containing both nodes might be just the entire
network. In a schematic way: score(u, v) = |Ec|/e(|Ec|), where c is the
community to which u and v belong, |Ec| is the number of edges it
contains, and e(|Ec|) is the number of edges we expect it to contain,
under a null random configuration model assumption (see Section
18.1).
23.6
Association Rules
Just like HRG, GERM12,13 is a peculiar approach to link prediction
that has almost nothing in common with the standard approach of
simply evaluating node-node similarity. GERM is short for Graph
Evolution Rule Mining and it is rarely considered in link prediction
surveys because it’s a bit harder to implement and its only known
implementation is proprietary software. But the approach deserves to
be mentioned, given its cleverness.
GERM looks at any possible network motif (see Section 41.2)
and counts how many times each appears in the network. This is a
spectacularly hard problem, and I’ll tell you how to perform it in the
part of this book dedicated to graph mining (Chapter 41). For now,
let’s just assume that an oracle told us how many times each pattern
occurs in our network.
The idea is to identify all graph patterns that are a simple exten-
sions of other, simpler patterns. By “simple extension” I mean that
the consequent should have at most one additional edge – and, pos-
sibly, one additional node – added to its antecedent. This is the hard
part. Once you detect all possible antecedent-consequent pairs, you
can generate the rules, as Figure 23.6 shows.
Frequency
12
9
6
4
3
Some Rules
75%
66%
50%
75%
Figure 23.6: An example of
GERM. The frequency of each
pattern is on the left. The graph
evolution rules with their rela-
tive frequency is on the right.
Note from the last two rules
how the same consequent can
be predicted with different
levels of confidence by two
different antecedents.
