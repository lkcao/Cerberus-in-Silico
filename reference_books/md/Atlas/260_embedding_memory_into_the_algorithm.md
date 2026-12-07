# IX Mesoscale > High-Order Dynamics > Embedding Memory into the Algorithm

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 484-487. Cite as [Atlas/260_embedding_memory_into_the_algorithm.md p.N].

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

<!-- p.485 -->
high-order dynamics
485
14 Austin R Benson, David F Gleich,
and Jure Leskovec. Higher-order
organization of complex networks.
Science, 353(6295):163–166, 2016
15 Hao Yin, Austin R Benson, Jure
Leskovec, and David F Gleich. Local
higher-order graph clustering. In
Proceedings of the 23rd ACM SIGKDD
International Conference on Knowledge
Discovery and Data Mining, pages
555–564. ACM, 2017
16 Charalampos E Tsourakakis, Jakub
Pachocki, and Michael Mitzenmacher.
Scalable motif-aware graph clustering.
In Proceedings of the 26th International
Conference on World Wide Web, pages
1451–1460, 2017
Motif Dictionary
The first approach I consider is the one building motif dictionaries. In
this approach, one realizes that there are different motifs of interest
that have an impact on the analysis. For instance, one could focus
specifically on triangles. Once you specify all the motifs you’re
interested in, you take a traditional network measure and you extend
it to consider these motifs.
This move isn’t particularly difficult once you realize that low-
order network measures still work with the same logic. It’s just that
they exclusively focus on a single motif of the network: the edge.
An edge is a network motif containing two nodes and a connection
between them. Once you realize that a triangle is nothing else but a
motif with three nodes and three edges connecting them, then you’re
in business.
To make this a bit less abstract, let’s consider a specific instance
of this approach14,15,16. In the paper, the idea is to use motifs to
inform community discovery, the topic of Part X. I’m going to delve
deeper into the topic in that book part, for now let’s just say that
we’re interested in solving the 2-cut problem (Section 11.5): we want
to divide nodes in two groups such that we minimize the number of
edges connecting nodes in different groups.
In the classical problem we want to make a normalized cut such
that the number of edges flowing from one group to the other is
minimum, considering some normalization factor. So we have a
fraction that looks something like this:
ϕ(S) =
|ES, ¯S|
min (|ES|, |E ¯S|),
where S is one of the two groups – i.e. a set of nodes on one side
of the cut –, ¯S is its complement – i.e. ¯S = V −S, the set of nodes
on the other side of the cut. Ex is the set of edges in the set x, and
Ex,y is the set of edges established between a node in x and a node
in y. In practice, let’s find S such that ϕ(S) is minimum. We do so
by minimizing the number of edges between S and its complement,
normalized by their sizes (so that we don’t find trivial solutions by
cutting off simply a dangling leaf node).
But here we say: No! Not the number of edges! We are interested in
higher order structures! We want to minimize the number of triangles
between groups! How would that look like? Exactly the same. We
just count not the number of the edges, but the number of arbitrary
motifs M spanning between S and non-S:
ϕ(S, M) =
|MS, ¯S|
min (|MS|, |M ¯S|).

<!-- p.486 -->
486
the atlas for the aspiring network scientist
17 Austin R Benson, David F Gleich, and
Jure Leskovec. Tensor spectral clustering
for partitioning higher-order network
structures. In Proceedings of the 2015
SIAM International Conference on Data
Mining, pages 118–126. SIAM, 2015
18 Michael T Schaub, Renaud Lambiotte,
and Mauricio Barahona. Encoding
dynamics for multiscale community
detection: Markov time sweeping for
the map equation. Physical Review E, 86
(2):026112, 2012b
19 Renaud Lambiotte, J-C Delvenne, and
Mauricio Barahona. Laplacian dynamics
and multiscale modular structure in
networks. arXiv preprint arXiv:0812.1770,
2008
(a)
(b)
Figure 34.14: (a) The motif we
want to minimize the cut for. (b)
A high order normalized cut
solution, which I represent via
the node’s color.
Boom. By finding an S minimizing this specific ϕ(S, M) we just
made a high-order normalized cut. This can be done exactly like
finding the “normal” normalized cut, by examining the eigenvectors
of a specially constructed Laplacian17. Figure 34.14 shows an exam-
ple. In the figure, the two groups still have tons of edges going from
one group to another, this is hardly a solution for a regular normal-
ized cut. But there are few triangles between S and ¯S, thus this is a
proper solution for the higher order normalized cut. The shape of
this solution can be applied to many other problems.
Processes with Memory
In this category of solutions you find all the approaches who take
the equation of the Markov process and add a temporal factor. For
instance, suppose that we’re observing random walks (Chapter
11). We have a vector of probability pk that tells us the status of the
random walkers at time k, namely the probability of the walkers to
be in a node (pk is a vector of length |V|). Now, if we were doing
a normal random walk and perform one step, we’d know that the
next step is simply given by the stochastic adjacency matrix, i.e.
pk+1 = pkD−1A (assuming A is the normal adjacency matrix, and
D the degree diagonal matrix). This is a discrete random walk on a
graph.
But what if we want higher order dynamics? What if we want to
look at the result of the process after t steps? Well, the idea is to add
the temporal information to the equation: pk+t = pkTt. So what’s Tt?
Tt is a matrix telling us the transition probability from u to v after
t steps. If you followed the linear algebra math in Chapter 11 you
know that, to perform a random walk of length t, you can simply
raise D−1A to the power of t: (D−1A)t.
The limitation here is that time ticks discretely, i.e. the random
walker makes one move per timestep. In many cases, you might want
to simulate the passage of time as a continuous flow18. If you want
to do it, you need to derive a different Tt. First, rewrite D−1A as
−D−1L. This changes the random walk from discrete to continuous19.
This allows us to let time flow and take the result of the random

<!-- p.487 -->
high-order dynamics
487
20 Michael Chertok and Yosi Keller.
Efficient high order matching. IEEE
Transactions on Pattern Analysis and
Machine Intelligence, 32(12):2205–2215,
2010
21 Olivier Duchenne, Francis Bach, In-So
Kweon, and Jean Ponce. A tensor-
based algorithm for high-order graph
matching. IEEE transactions on pattern
analysis and machine intelligence, 33(12):
2383–2395, 2011
22 Hiroshi Ishikawa. Higher-order clique
reduction in binary graph cut. In 2009
IEEE Conference on Computer Vision and
Pattern Recognition, pages 2993–3000.
IEEE, 2009
23 Alexander Fix, Aritanan Gruber,
Endre Boros, and Ramin Zabih. A graph
cut algorithm for higher-order markov
random fields. In 2011 International
Conference on Computer Vision, pages
1020–1027. IEEE, 2011
24 Jacopo Grilli, György Barabás,
Matthew J Michalska-Smith, and
Stefano Allesina. Higher-order interac-
tions stabilize dynamics in competitive
network models. Nature, 548(7666):210,
2017
25 Jan D Wegner, Javier A Montoya-
Zegarra, and Konrad Schindler. A
higher-order crf model for road net-
work extraction. In Proceedings of the
IEEE Conference on Computer Vision and
Pattern Recognition, pages 1698–1705,
2013
26 Abubakr Muhammad and Magnus
Egerstedt. Control using higher order
laplacians in network topologies. In
Proc. of 17th International Symposium
on Mathematical Theory of Networks and
Systems, pages 1024–1038. Citeseer, 2006
walk at time t: Tt = e−tD−1L. If we set t = 1, we recover exactly the
transition probabilities of a one-step random walk. But now we’re
free to change t at will, to get second, third, and any higher order
Markov processes.
Other Approaches
There is a whole bunch of other approaches to introduce high order
dynamics into your network structure. More than I can competently
cover. I provide here some examples with brief, but overly simplistic,
explanations.
One way is to use tensors (Section 5.3). In practice, you create a
multidimensional representation of the topological features of the
network. Each added dimension of the tensor represents an extra
order of relationships between the nodes20,21. Then, by operating on
this tensor, you can solve any high order problem: in the papers I cite
the problem the authors focus on is graph matching.
Another general category of solutions is a collection of techniques
to take high order relation data and transform it into an equiva-
lent first order representation22,23. The first order solution in this
structure then translates into the high order one, much like in the
HON and memory network approach. The cited techniques are also
generally applied to the problem of finding a high order cut in the
network.
Being able to study high order interactions can help you making
sense of many complex systems. For instance, they have been used
to explain the remarkable stability of biodiversity in complex eco-
logical systems24. Other application examples include the study of
infrastructure networks25 – how to track the high order flow of cars
in a road graph –, and aiding in solving the problem of controlling
complex systems26 – which we introduced in Section 21.4.
34.4
Summary
1. Classical network analysis is single-order: only the direct connec-
tions matters. But many phenomena they represent are high-order:
team collaborations are many-to-many relationships or, in a flight
passenger network, your next step in the trip is influenced by all
the steps you took in the recent past.
2. We can use simplicial complexes to model how many-to-many
relationships make synchronization easier, create new potential
failure types in infrastructures, and make epidemics more infective
than we would normally expect.
