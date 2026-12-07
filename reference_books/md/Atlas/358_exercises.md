# XII Holistic Network Analysis > Graph Summarization > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 678-679. Cite as [Atlas/358_exercises.md p.N].

<!-- p.678 -->
678
the atlas for the aspiring network scientist
46.6
Exercises
1. Perform label percolation community discovery on the network at
http://www.networkatlas.eu/exercises/46/1/data.txt. Use the
detected communities to summarize the graph via aggregation.
2. The table at http://www.networkatlas.eu/exercises/46/2/
diffusion.txt contains the information of which node (first
column) influenced which other node (second column). Use it
to summarize the graph by keeping only the edges used by the
spreading process.
3. Summarize the summary you generated answering question #1
with the data from question #2. Do you still obtain a connected
graph?

<!-- p.679 -->
1 Shmuel Peleg, Michael Werman, and
Hillel Rom. A unified approach to
the change of resolution: Space and
gray-level. IEEE Transactions on Pattern
Analysis and Machine Intelligence, 11(7):
739–742, 1989
2 Yossi Rubner, Carlo Tomasi, and
Leonidas J Guibas. The earth mover’s
distance as a metric for image retrieval.
International journal of computer vision, 40
(2):99–121, 2000
47
Node Vector Distance
In Chapter 13 we saw a way to determine the distance between two
nodes: the number of edges you need to cross in the graph to go
from one to the other. Alternatively, one could use the hitting time
(Section 11.3): how long it will take for a random walk to hit both
nodes. However, sometimes you don’t want the distance between
a pair of nodes. Sometimes you want to ask: what is the distance
between a group of nodes and another, given that some nodes might
weigh more than others?
Figure 47.1: A graph with dif-
ferent highlighted groups of
nodes. The intensity of the
color is proportional to how
much weight is on the node.
Figure 47.1 provides an intuitive example to understand this
question. Is the total red hue distributed closer to the blue color, or
to the green? How much does it matter that the darker nodes carry
more weight in estimating such distance?
I call this problem the Node Vector Distance, and it has many
applications:
• In computer vision1,2, we represent an image as a graph of points
of interest, with different values, proportional to how much light
or color is in them. Two images can then be compared by esti-
mating how much “light” we have to transport from the interest
