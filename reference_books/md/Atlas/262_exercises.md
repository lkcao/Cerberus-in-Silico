# IX Mesoscale > High-Order Dynamics > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 488-489. Cite as [Atlas/262_exercises.md p.N].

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

<!-- p.489 -->
Part X
Communities
