# IX Mesoscale > High-Order Dynamics > Embedding Memory into the Structure

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 481-484. Cite as [Atlas/259_embedding_memory_into_the_structure.md p.N].

<!-- p.481 -->
high-order dynamics
481
10 Ginestra Bianconi. Higher-order
networks. Cambridge University Press,
2021
11 Hanlin Sun and Ginestra Bianconi.
Higher-order percolation processes on
multiplex hypergraphs. Physical Review
E, 104(3):034306, 2021
book by Bianconi10 is what you should use to quench your knowl-
edge thirst.
Additionally, there are models that can generate multilayer simpli-
cial complexes11.
Suppose that you find simplices cool, but you already have your
network – so generating a manifold is not an option, However, your
network is not a simplicial complex. What do you do? Technically,
you can make any arbitrary network into a simplicial complex. You
can consider every clique in the network as a simplex and perform
the analyses I described on that structure.
You should be careful about one thing, though. As I told you
in Section 7.3, you can do the opposite operation: every simplicial
complex can be reduced to a normal complex network by ignoring
the simplices and treating them like cliques. However, these two
operations – simplices to cliques and cliques to simplices – are not
commutative. If you apply them one after the other, you’re not going
to go back to your original simplicial complex – bar weird coinci-
dences. Figure 34.10 shows you a case in which a clique of four
nodes was actually made up by two 2-simplices rather than being
a 3-simplex, and therefore the reconstruction by cliques leads to a
different simplicial complex.
Figure 34.10: From left to right:
a simplicial complex with two 2-
simplices, its skeleton, the sim-
plicial complex reconstructed
by assuming each clique in a
network is a simplex.
34.2
Embedding Memory into the Structure
A natural way to have higher order memory in your network anal-
ysis is by embedding it into the structure itself. This is a powerful
approach, because it allows you to use any non-high-order algorithm
you want. You have the entirety of the network analysis toolbox at
your disposal. The price you have to pay is that you need to keep
track of your operation. You need to reconstruct the original structure
if you want to properly interpret your results.
This practically boils down to performing a pre-processing on your
data structure and a post-processing on your results. Here we focus
mainly on the pre-processing as, hopefully, how to post-process the
results should be straightforward. Unfortunately, the pre-process is
not going to be as simple as I make it to be in Figure 34.1. You cannot
simply re-weight your edges, because the re-weighting would be
dependent on the current position of the agent in the network. Thus

<!-- p.482 -->
482
the atlas for the aspiring network scientist
12 Jian Xu, Thanuka L Wickramarathne,
and Nitesh V Chawla. Representing
higher-order dependencies in networks.
Science advances, 2(5):e1600028, 2016
you’d have to have a re-weighting for every node in the network.
Worse still, if you do that you’re just implementing second-order
dynamics: if you need to go to a higher order than that (say, you
need to remember the last two nodes through which you passed)
you’re in no better position than before.
I’m going to specifically focus on a few papers in this line of
research, but hopefully you could see how the general approach in
this category of high-order analysis works.
High Order Network
What we want to build here is a High Order Network12 (HON). Let’s
go back to our airline travel example. In the original network, nodes
are airports and edges represent flows of passengers between them.
Now, the crucial assumption we’re making here is that, if I’m landing
in New York in a plane coming from Boston, this is fundamentally
a different travel than the one which makes me land in the same
airport, but from London. Thus, in the HON representation, we split
the New York node in two meta nodes. One of the two meta nodes
captures the passenger flow from Boston, the other from London.
Figure 34.11 shows an example of this procedure.
BOS
LON
CPH
NY
ALB
(a)
CPH
NY|BOS
ALB
LON
BOS
NY|LON
NY
(b)
Figure 34.11: (a) A simple di-
rected network of airplane
travel. (b) Its corresponding
High Order version, intro-
ducing conditional nodes
depending on the origin of the
flow.
What happens here is that now we have a way to represent dif-
ferent flows. A passenger from London might be much more likely
to want to go to Alberta, while the Bostonian would instead go to
Copenhagen. Thus we can re-part the outgoing edge weight of New
York into those two meta nodes, to make them a more accurate repre-
sentation of the data.
Of course, this represents only a single step in the creation of the
HON structure. The origin nodes that brought us to New York were
themselves the product of another high order transition. Thus they
are also split into several meta nodes. The general HON structure
looks like the one in Figure 34.12.
You might have noticed that we use the conditional probability
notation introduced in Chapter 2. Each node represents the transition

<!-- p.483 -->
high-order dynamics
483
NY|BOS
LON|.
BOS|.
NY|.
NY|LON
CPH|NY,LON
CPH|NY
CPH|NY,BOS
ALB|NY,LON,PAR
ALB|NY,LON
PAR|.
NY|LON,PAR
LON|PAR
LYO|.
LON|PAR,LYO
NY|LON,PAR,LYO
PAR|LYO
Figure 34.12: A small example
of a full High Order Network
with complex dependencies up
to an order of four. the dashed
outlines group all the meta
nodes originating from the
same original node.
13 Martin Rosvall, Alcides V Esquivel,
Andrea Lancichinetti, Jevin D West, and
Renaud Lambiotte. Memory in network
flows and its effects on spreading
dynamics and community detection.
Nature communications, 5:4630, 2014
probability of getting into node v given that we come from node
u – and, possibly, given that we reached u from another node, and
so on. While airline travel might have short dependency chains –
rarely a trip involves more than two transfers – other networks show
dependency chains up to length five: the global shipping network,
for instance. When I label a node v as, for instance, v|., it means that
this specific node has no dependencies: it represents passengers who
are starting their first step in v.
If you think HON structures looks like a big and complex Bayesian
network – see Section 6.4 – don’t worry: you’re not alone.
There are potential downsides of using a HON representations.
First, as you can see from Figure 34.12, the structure can become
really unwieldy. The original network only had 7 nodes and 6 edges,
and ballooned into having 17 nodes and 16 edges. Therefore you
need to find the right trade off between the complexity of your HON
representation and the analytic gains it gives you. In the original
paper, for instance, the authors limit themselves to an order of five,
even if the shipping network they analyze might have even longer
dependencies. The increase in complexity simply wasn’t worth it.
Finally, HON networks tend to transform into weakly connected
graphs, or even not connected. The original network from Figure
34.12 had a single connected component, while its HON represen-
tation splits into 5 connected components. If your algorithm cannot
handle multiple connected components, you might be in trouble.
Memory Network
Alternatives to HON exist. For instance, researchers built what they
call a “memory network13”. To model second-order dynamics we
can create a line graph. If you recall Section 6.1, a line graph is a

<!-- p.484 -->
484
the atlas for the aspiring network scientist
transformation of the original graph. The edges of the original graph
become the nodes of the network and they are connected to each
other if the original edges shared a node in the network. Figure
34.13 is a reproduction of Figure 6.4 to remind you of the building
procedure. Line graphs will pop up also in overlapping community
discovery (Section 38.5).
3
1
2
5
4
(a)
3-4
1-2
4-5
2-4
3-5
1-4
(b)
Figure 34.13: (a) A graph. (b) Its
linegraph version.
You can model third order dynamics by making a more compli-
cated version of a line graph, in which nodes stand in for paths of
length three. You can see how memory graphs are a generalization
of line graphs, and they start looking extremely similar to the HON
model. In fact, once you have built your memory network with the
desired order, then the simple memoryless Markov processes on the
memory network describe the high-order processes, of the order you
used to build the network in the first place. The adjacency matrix
of a memory network of second order is a non-backtracking matrix
(Section 11.2), provided that the memory network has no self-loops.
Non-backtracking random walks are another example of high order
network analysis.
The difference between memory networks and HONs is that
HONs are a bit more flexible, because they allow you to have nodes
of any order mixed together in the same structure. In the memory
network, all nodes represent transitions of the same order.
34.3
Embedding Memory into the Algorithm
The alternative approach to deal with high order dependencies is to
leave your structure alone and to embed the high order logic directly
into your algorithm. In practice, you “hide” both the pre- and post-
process from the previous section into your analysis. This way, you
don’t have to deal with the complexity yourself.
There is a bit more diversity in this category of solutions, due to
the many different valid ways one could incorporate high orders into
network analysis.
