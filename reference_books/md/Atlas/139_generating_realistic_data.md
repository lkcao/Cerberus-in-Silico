# V Synthetic Graph Models > Generating Realistic Data

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 258-258. Cite as [Atlas/139_generating_realistic_data.md p.N].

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
