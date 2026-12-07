# IX Mesoscale > High-Order Dynamics > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 487-488. Cite as [Atlas/261_summary.md p.N].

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

<!-- p.488 -->
488
the atlas for the aspiring network scientist
3. Generating networks using simplicial complex dynamics can re-
produce many real world properties, hinting at many-to-many
interactions being a potential mechanism behind natural interact-
ing processes.
4. There are two approaches to handle high-order processes with
memory: you can modify the network structure so that it explic-
itly codes its memory; or you give to the algorithm the task of
remembering previous moves.
5. In High Order Networks you split each node to represent all the
paths that lead to it. In memory networks you instead model
second order dynamics with a line graph, third order dynamics
with the line graph of the line graph, and so on.
6. Embedding memory in the analysis can be done by either build-
ing dictionaries of temporal motifs, adding a temporal factor in
the classical Markov equation (e.g. for random walks), and other
approaches.
34.5
Exercises
1. Calculate the distribution of the k2,0 and k2,1 degrees of the net-
work at http://www.networkatlas.eu/exercises/34/1/data.txt.
Assume every clique of the network to be a simplex.
2. Run an SI model with simple contagion on the simplicial complex
from the previous exercise. The seed node is node 0. Run it for all
possible combinations of β1 from 0.1 to 0.9 (in 0.1 increments) and
for β2 = {0.0, 0.25, 0.5}. Make 100 independent runs and average
the results. Visualize the ratio of infected nodes after 3 steps for
each process – like in Figure 34.7.
3. Generate the two-order line graph of the network at http://www.
networkatlas.eu/exercises/34/3/data.txt, using the average
edge betweenness of the edges as the edge weight.
4. Assume that the edge weight is proportional to the probability
of following that edge. Which 2-step node transitions became
more likely to happen in the line graph compared to the original
network? (For simplicity, assume that the probability of going back
to the same node in 2-steps is zero for the line graph)
