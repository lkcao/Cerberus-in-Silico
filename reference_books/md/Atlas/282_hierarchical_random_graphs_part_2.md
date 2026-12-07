# X Communities > Hierarchical Community Discovery > Hierarchical Random Graphs: Part 2

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 537-538. Cite as [Atlas/282_hierarchical_random_graphs_part_2.md p.N].

<!-- p.537 -->
hierarchical community discovery
537
37.2
Hierarchical Random Graphs: Part 2
This section is a throwback to Section 23.5, where I introduced the
usage of Hierarchical Random Graphs to solve the problem of link
prediction. If you remember, the idea was to divide the graph into a
hierarchical organization, under the assumption that nodes part of
the same hierarchical branch are more likely to connect to each other.
If we start from this assumption, then the natural consequence is also
that these nodes already are densely connected. Thus they are proper
communities!
Note that, however, HRG is more flexible than that: it can also
uncover a disassortative community structure where nodes are less
likely to connect to their community mates.
In Section 23.5 I simply said that “we create a hierarchical rep-
resentation of the observed connections that fits the data,” which
is a rather mysterious non-explanation of how we actually group
nodes into communities. The way the algorithm works is by creating
a dendrogram to fit the data. In the dendrogram, the |V| leaf nodes
are the nodes of the network. The other nodes of the dendrogram are
so-called “internal nodes”, and we need |V| −1 of them to properly
build the full structure.
3 6
2 5
2 6
2 7
3 3
3 5
2 8
3 4
1 4
1 0
1 2
1 3
1 5
1 1
1 6
9
7
3
4
6
8
2
5
1
1 9
1 8
2 3
2 4
2 2
2 0
2 1
1 7
3 0
3 1
2 9
3 2
Figure 37.7: A graph with hi-
erarchical communities (node
color according to the commu-
nity partition at one level of the
hierarchy).
Figure 37.7 shows a network with a hierarchical community struc-
ture. Figure 37.8 is a possible HRG representation of Figure 37.7.
Each internal node i has an associated probability pi. This is the
probability of connecting two nodes u and v that are in the branch
attached to i. So our aim is to assign to all internal nodes the proper
pi probabilities and to shuffle the leaf nodes properly so that the
dendrogram we end up with is the one most likely to describe the
real data.

<!-- p.538 -->
538
the atlas for the aspiring network scientist
1
0.46
1
1
0.32
1
1
1
2 6 2 5
1
2 8
1
2 7
1
1 9
8
1 8
6
2 0
1 7
5
0.15
1
0.32
0.1
0.46
1
1
1
1
2 2
2 3
1 5
2 1
1 6
1 4
2 4
1 3
3 2 2 9
3 4
3 0
3 6
3 5
3 1
3 3
1
0.32
1
1
0.46
1
1
1
1
1
1
1
1
1
1
4
1 0 1 2
9
7
1 1
2
3
1
Figure 37.8: A likely HRG rep-
resentation of Figure 37.7. Pur-
ple nodes are internal nodes. I
label them according to their pi
probability, which is the num-
ber of edges between nodes in
the branches over all possible
number of edges between them.
If this sounds familiar, you’re not wrong. This looks like a special
hierarchical version of stochastic blockmodels. You are basically
assigning to each node pair a different pi probability of connecting,
depending on which is their most proximate common internal node
ancestor i.
At this point, finding the dendrogram that most likely fits the
data is just a choice of how you want to explore the space of all
possible dendrograms. In the original paper, authors use a Markov
chain Monte Carlo method, where each dendrogram is sampled
proportionally to its likelihood value.
Note that the dendrogram in Figure 37.8 is not the only possible
good description of Figure 37.7. For instance, I could have grouped
nodes 1 and 3 together, at the lowest level, rather than 1 and 2. The
resulting dendrogram would have been equally likely, and would
generate an equally good hierarchical representation.
37.3
Directed Communities
HRGs allow us to transition to a slightly different way of interpreting
hierarchical community discovery. HRGs still group communities
into super communities, but takes a more statistical approach rather
than applying a recursive merge/split operation. Pushing further
this idea, we can get to the scenario of directed community discovery:
to find communities in directed networks. Here we totally reject the
idea that we should group communities into super communities and
we simply establish that the communities we found organize in a
hierarchy. Some communities are at the bottom because they preva-
lently point to other communities – here pointing to is interpreted as
