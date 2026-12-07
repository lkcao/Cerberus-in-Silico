# V Synthetic Graph Models > Understanding Network Properties > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 257-258. Cite as [Atlas/138_exercises.md p.N].

<!-- p.257 -->
understanding network properties
257
5. Another unrealistic effect of the preferential attachment model is
the correlation between a node’s age (how long ago we added it
to the network) and its degree. Such correlation might not exist in
real world networks.
17.5
Exercises
1. Generate a connected caveman graph with 10 cliques, each with
10 nodes. Generate a small world graph with 100 nodes, each
connected to 8 of their neighbors. Add shortcuts for each edge
with probability of .05. The two graphs have approximately the
same number of edges. Compare their clustering coefficients and
their average path lengths.
2. Generate a preferential attachment network with 2, 000 nodes and
average degree of 2. Estimate its degree distribution exponent
(you can use either the powerlaw package, or do a simple log-log
regression of the CCDF).
3. Implement the link selection model to grow the graph in http:
//www.networkatlas.eu/exercises/17/3/data.txt to 2, 000 nodes
(for each incoming node, copy 2 edges already present in the net-
work). Compare the number of edges and the degree distribution
exponent with a preferential attachment network with 2, 000 nodes
and average degree of 2.
4. Implement the copying model to grow the graph in http://www.
networkatlas.eu/exercises/17/4/data.txt to 2, 000 nodes (for
each incoming node, copy one edge from 2 nodes already present
in the network). Compare the number of edges and the degree
distribution exponent with networks generated with the strategies
from the previous two questions.

<!-- p.258 -->
1 Mark EJ Newman. The structure and
function of complex networks. SIAM
review, 45(2):167–256, 2003b
2 Michael Molloy and Bruce Reed. A
critical point for random graphs with
a given degree sequence. Random
structures & algorithms, 6(2-3):161–180,
1995
3 Mark EJ Newman, Steven H Strogatz,
and Duncan J Watts. Random graphs
with arbitrary degree distributions and
their applications. Physical review E, 64
(2):026118, 2001
18
Generating Realistic Data
Both the small world and the preferential attachment models are
useful because they give us ideas on how some real world network
properties arise. The small world model tells us that small diameters
happen because a clustered network might have some random short-
cuts. The preferential attachment model tells us that broad degree
distributions arise because of cumulative advantage: having many
links is the best way to attract more links.
Yet, neither of them is able to reproduce all the features of a real
world network. If we want to do so, we have to sacrifice the explana-
tory power of a model. We have to fine tune the model so that we
force it to have the properties we want, regardless of what realistic
process made them emerge in the first place. This is the topic of this
chapter.
18.1
Configuration Model
The easiest way to ensure that your network will have a broad degree
distribution is to force it to have it. No fancy mechanics, no emerging
properties. You first establish a degree sequence and then you force
each node to pick a value from the sequence as its degree. This
simple idea is at the basis of the configuration model1. In fact, the
configuration model is more general than this. You can use it to
match the degree sequence of any real world graph, regardless of the
simplicity or complexity of its actual degree distribution.
The configuration model starts from the assumption that, if we
want to preserve the degree distribution, we can take it as an input of
our network generating process. We know exactly how many nodes
have how many edges. So we forget about the actual connections,
and we have a set of nodes with “stubs” that we have to fill in. Figure
18.1 shows an example.
There’s a relatively simple algorithm to generate a configuration
model network, the Molloy-Reed approach2,3. First, as we saw, you
