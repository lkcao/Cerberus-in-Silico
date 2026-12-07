# XI Graph Mining > Frequent Subgraph Mining > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 605-606. Cite as [Atlas/320_exercises.md p.N].

<!-- p.605 -->
frequent subgraph mining
605
41.7
Exercises
1. Test whether the motifs in http://www.networkatlas.eu/exercises/
41/1/motif1.txt, http://www.networkatlas.eu/exercises/41/
1/motif2.txt, http://www.networkatlas.eu/exercises/41/1/
motif3.txt, and http://www.networkatlas.eu/exercises/41/1/
motif4.txt appear in the network at http://www.networkatlas.
eu/exercises/41/1/data.txt.
2. How many times do the motifs from the previous question ap-
pear in the network? http://www.networkatlas.eu/exercises/
41/1/motif2.txt is included in http://www.networkatlas.eu/
exercises/41/1/motif3.txt: is the latter less frequent the former
as we would require in an anti-monotonic counting function?
3. Suppose you define a new type of clustering coefficient that is
closing http://www.networkatlas.eu/exercises/41/1/motif3.
txt with http://www.networkatlas.eu/exercises/41/1/motif4.
txt. What would be the value of this special clustering coefficient
in the network?

<!-- p.606 -->
1 William L Hamilton. Graph represen-
tation learning. Morgan & Claypool
Publishers, 2020
2 Michael M Bronstein, Joan Bruna, Taco
Cohen, and Petar Veliˇckovi´c. Geometric
deep learning: Grids, groups, graphs,
geodesics, and gauges. arXiv preprint
arXiv:2104.13478, 2021
3 Palash Goyal and Emilio Ferrara.
Graph embedding techniques, appli-
cations, and performance: A survey.
Knowledge-Based Systems, 151:78–94,
2018
4 https://github.com/palash1992/GEM
5 Michael M Bronstein, Joan Bruna,
Yann LeCun, Arthur Szlam, and Pierre
Vandergheynst. Geometric deep
learning: going beyond euclidean data.
IEEE Signal Processing Magazine, 34(4):
18–42, 2017
6 Prithviraj Sen, Galileo Namata,
Mustafa Bilgic, Lise Getoor, Brian
Gallagher, and Tina Eliassi-Rad. Collec-
tive classification in network data. AI
magazine, 29(3):93–93, 2008
42
Shallow Graph Learning
In the next chapters we’re going to fully explore the recent and
quickly evolving field of Graph Neural Networks (GNNs). I already
mentioned some basics of neural networks in Section 6.4 and ideas
on what they can do on graphs in Section 15.3. Now it’s time to
explain exactly how you can use neural networks on graphs to
perform those – and more – tasks.
There are a few good books if you want to get into this topic more
in depth1,2, which you should check out. Some of the surveys in the
literature3 also come with code4 that you can use to follow along the
explanations.
For the time being, we’re focusing on building “embeddings”. A
small terminology note: building embeddings and using them in
GNNs can go under different terms depending on where the focus
is. For instance, GNNs can be considered a special case of the more
general geometric learning that goes beyond the use of Euclidean
space in data analysis5. We’ll see more on the use of complex non-
Euclidean geometries in Chapter 47. Another term you could see is
“collective classification” field: the attempt of classifying nodes by
looking at how they relate to the rest of the network6.
Finally, one thing you need to know to read these chapters criti-
cally. In the next couple of chapters, I am adopting a purely struc-
tural approach to build node embeddings. This means that they are
built exclusively by looking at their connections. It is only in Chap-
ter 44 that I’m going to give you a fuller picture that takes the node
attributes into account as well. So don’t assume that looking at the
connections is the only way to build a node embedding!
42.1
What is a Node Embedding?
A node embedding is a vector of numbers that describes the node’s
role in the complex network structure. To get a node embedding you
need a function that maps each node of your network to a vector
