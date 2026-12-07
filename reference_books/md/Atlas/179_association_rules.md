# VII Link prediction > For Simple Graphs > Association Rules

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 332-335. Cite as [Atlas/179_association_rules.md p.N].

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

<!-- p.333 -->
for simple graphs
333
Suppose you have two patterns G′ and G′′, which differ only by
one edge – with G′′ including G′, for instance the top two patterns
in Figure 23.6’s left column. Given their frequencies, you know that,
75% of the times you see G′, you’ll also see G′′. So you can infer, with
75% confidence, that G′ evolves into G′′.
A crucial difference between GERM and whatever we saw so far is
that it doesn’t directly assign a similarity score to any two particular
nodes. Each of the methods listed so far has a score(u, v) for each u, v
pair. In GERM, rather than iterating over each pair of unconnected
nodes to estimate their score, we iterate over rules and identify which
pairs should be connected.
To understand the process, consider Figure 23.7. Imagine our
starting network is on the left. Suppose that we found two rules
whose antecedents match the data. The first (on top) is a classic triad
closure pattern that we see in many real world networks (see Section
12.2 for a refresher on clustering). The second (on the bottom) says
that these “square” patterns attract a fifth node.
Data
Matching Rules
Result
Figure 23.7: An example of link
prediction in GERM. The pat-
tern matches two rules – in the
middle –, which we apply to all
combinations of it to obtain, at
the next time step, the extended
pattern on the right.
With the power of these two rules we know we can close the two
open triads we have and add a new neighbor to each node in the
original data. The end result is on the right. We now have more open
triads and could apply the rules again, which would in turn create
more square patterns and so on and so forth. In fact, one could use
GERM not only as a link predictor but also as a graph generator (and
put it in Chapter 17).
Note that I made two simplifications to GERM that the original
papers don’t make. First, in Figure 23.7, I assumed that each rule
applies with the same priority. I ignored its frequency and its confi-
dence. Of course, that would be sub-optimal, so the papers describe a
way to rank each candidate new edge according to the frequency and
confidence of each rule that would predict it.
Second, in all my examples I always assumed that the rules add a
new edge in the next time step and that all edges in the antecedent
are present at the same time. In reality, GERM allows to have more

<!-- p.334 -->
334
the atlas for the aspiring network scientist
complex rules spanning multiple time steps. You could have a rule
saying something like: you have a single edge at time t = 0, you add
a second edge at time t = 1 creating an open triad, and then you close
the triangle at time t = 2. This triad closure rule spans three time
steps, rather than only two.
GERM has a final ace up its sleeve. We can classify new links
coming into a network into three groups: old-old, old-new, and new-
new. We base these groups according to the type of node they attach
to. I show an example in Figure 23.8. An “old-old” link appearing
at time t + 1 connected two nodes that were already present in the
network at time t. These are two “old” nodes. You can expect what
an “old-new” link is: a link connecting an old node with a node
that was not present at time t – a “new” node. New nodes can also
connect to each other in a “new-new” link. If the network represents
paper co-authorships, this would be a new paper published by two or
more individuals who have never published before.
Gt'
Gt''
Figure 23.8: Two observations
of the graph G at time t′ (left)
and t′′ (right). The node color
encodes its type (red = “old”,
green = “new”). The edge color
encodes its type: gray = original
link; blue = a new “old-old”
link between two old nodes;
purple = a new “old-new” link
between an old node and a new
node; orange = a new “new-
new” link, between two nodes
which were not in the graph at
time t′.
Every method we saw so far – and the ones we’ll see – predict
exclusively “old-old” links. They work by creating a score between
nodes u and v and, if either of those nodes were not present at time
t, then their score is undefined. GERM is the only method I know
that is able to predict also old-new and new-new links. Look again at
Figure 23.7: the result of GERM’s prediction has more nodes than the
original graph. That is because GERM predicted a few old-new links.
There’s nothing stopping GERM to, in principle, predict also
new-new links. However, estimating its precision in doing so is
tricky. Thus the papers presenting the algorithm did not explore that
dimension.
Finally, note how all the rules I mentioned so far have no infor-
mation on the nodes. This is a simplification I made which can be
thrown away with ease. We can have labels on the nodes, so that
we will obtain different link prediction scores for the same edges
depending on the characteristics of the nodes. Figure 23.9 provides
an example. Only one qualitative information can be represented at a
time in this scenario. Also, implementing quantitative node attributes
– such as the degree – is non-trivial, as one would ideally want to

<!-- p.335 -->
for simple graphs
335
Rule
Conﬁdence
85%
45%
Figure 23.9: An example of link
prediction in GERM consider-
ing also node types. The node
color here represent the node’s
label.
14 Amir Ghasemian, Homa Hossein-
mardi, Aram Galstyan, Edoardo M
Airoldi, and Aaron Clauset. Stacking
models for nearly optimal link predic-
tion in complex networks. Proceedings of
the National Academy of Sciences, 117(38):
23393–23400, 2020
encode the fact that the attribute values 1 and 2 should be considered
“more similar” to each other than 1 and 1, 000. Extensions taking care
of these limitations might be possible, but I’m not aware of one.
This is not a function unique to GERM, though. Many link pre-
diction methods can be extended to take into consideration node
attributes as well. In fact, this is also a key ingredient in some net-
work generating processes. Node attributes are used, for instance,
when modeling exponential random graphs, as we saw in Section
19.2. In this case, differently than GERM, quantitative attributes
represent no issue.
23.7
Other Approaches
Link prediction is a vast subfield of network analysis. It is not quite
as vast as community discovery (Part X) is, but we’re not that far off.
I cannot give justice to all methods out there. I chose the ones for the
previous sections because they are the simplest and most didactic
examples that everyone knows. In this section, I group together the
most prominent examples of “all the rest”.
I don’t have the mental firepower to give you refined intuitions of
the following methods as I did so far. Thus this is going to be just a
big lump of concepts and formulas, necessarily superficial. If I did
it any other way, this would not be a network analysis book, but a
link prediction book. If you want to specialize in the field and really
understand all of these methods – and more! – please go and read
the review papers I cited at the beginning of the chapter, and a few
newer ones14. Understood? Good.
And now: God helps us all, we’re going in.
Graph Embeddings. This is a very big family of methods which
has blasted into scene recently – not only in link prediction, but in
network analysis as a whole. We’re going to see in details what a
“graph embedding” is in Chapter 42. For now, suffice to say that it
