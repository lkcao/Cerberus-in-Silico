# III Simple Properties > Paths & Walks > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 163-164. Cite as [Atlas/080_summary.md p.N].

<!-- p.163 -->
paths & walks
163
But you’re not part of the core of the office, you are in a weakly
connected component. Your job is simply to receive a document,
stamp it, and pass it to the next desk. Since you are in a WCC, you
know you’re never going to see the same document twice. That
would imply that there is a cycle, and thus that you are in a strongly
connected component with someone. However, what you see in the
document can be radically different. The document might arrive
to you with or without the core’s stamp of approval. These two
scenarios are quite different.
If you are in the first scenario, it means your WCC is positioned
“before” the core. Documents pass through it and they are put in
the core. The flow of information originates from you or from some
other member of the weakly connected component, and it is poured
into the core. This is the scenario in Figure 10.12(a): you are one of
the four leftmost nodes. In this paragraph I highlighted the word in
because we decided to call these special WCCs in-components.
(a)
(b)
Figure 10.12: (a) An in-
component (in blue), composed
by the four leftmost nodes. (b)
A out-component (in green),
composed by the four rightmost
nodes.
If you are in the second scenario, it means your WCC is positioned
“after” the core. The core does its magic on the documents, and then
outputs them into your weakly connected component. The flow of
information originates from the core and it is poured out to your
WCC. This is the scenario in Figure 10.12(b): you are one of the
four rightmost nodes. In this paragraph I highlighted the word out
because we decided to call these special WCCs out-components.
10.5
Summary
1. A walk is a sequence of nodes you can visit by following edges in
the network. Its length is the number of edges you use. A path is a
walk in which you never visit the same node or edge twice.
2. Cycles are paths which start and end in the same node. Acyclic
graphs are graphs without cycles. An undirected acyclic graph is
called a tree – a graph with |V| nodes and |V| −1 edges. Otherwise,
you can have directed acyclic graphs which are not trees.
3. A directed acyclic graph with |V| nodes and |V| −1 edges is a
directed tree. If all nodes in a directed tree have in-degree of one,

<!-- p.164 -->
164
the atlas for the aspiring network scientist
except one node with in-degree zero, then that directed tree is also
an arborescence.
4. Reciprocal edges in directed networks are edges between two
nodes pointing at each other. They allow cycles of length two. The
number or reciprocated connections over the number of connected
pairs is the reciprocity of the directed network.
5. A connected component is a set of nodes that can all reach each
other by following walks on the edges. Real world networks
usually have one giant connected component which contains the
vast majority of nodes in the network.
6. You can count the number of connected components in a graph by
counting the number of eigenvalues equal to one of its stochastic
adjacency matrix. The non-zero entries in the corresponding eigen-
vectors tell you which nodes are in which connected component.
7. In directed networks you can have strong components: compo-
nents of nodes that can reach each other respecting the direction of
the edges. You can also have weak components, which ignore the
edge direction.
10.6
Exercises
1. Write the code to perform a random walk of arbitrary length on
the network in http://www.networkatlas.eu/exercises/10/1/
data.txt.
2. Find all cycles in the network in http://www.networkatlas.eu/
exercises/10/2/data.txt. Note: the network is directed.
3. What is the average reciprocity in the network used in the previ-
ous question? How many nodes have a reciprocity of zero?
4. How many weakly and strongly connected component does the
network used in the previous question have? Compare their sizes,
in number of nodes, with the entire network. Which nodes are in
these two components?
