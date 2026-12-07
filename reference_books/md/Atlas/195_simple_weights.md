# VIII The Hairball > Bipartite Projections > Simple Weights

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 370-372. Cite as [Atlas/195_simple_weights.md p.N].

<!-- p.370 -->
370
the atlas for the aspiring network scientist
6 Note that, hereafter, I ignore the fact
that in Netflix you could also rate the
movie, i.e. that the bipartite network
is weighted. In my example, I treat the
bipartite network as unweighted.
7 Mark EJ Newman. Scientific collabora-
tion networks. i. network construction
and fundamental results. Physical review
E, 64(1):016131, 2001b
focuses on the problem of network sampling: if you have a huge
network in front of you, how do you extract a part of it so that your
sample is representative?
Here, we start by tackling the first problem: how to deal with
indirectly observed networks. Most of the times, you want to connect
things because they are somehow similar, or they do similar things,
or they relate to similar things. For instance, you want to connect
users because they watch the same movies on Netflix. The most
natural way to represent these cases is with bipartite networks (see
Section 7.1): in my example, a network connecting each user to the
movie they watched. However, you don’t want a bipartite network,
you want a normal, down-to-earth, honest-to-god unipartite network.
What can you do in this case?
Project! Bipartite projection means that you have a bipartite net-
work with nodes of type V1 and V2, and you want to create a uni-
partite network with only nodes of type V1 (or V2). In my Netflix
example, all you observe is people watching movies. As I said before,
this is a bipartite network: nodes of type V1 are people, nodes of type
V2 are movies, and edges go from a person to a movie if the person
watched the movie. However, the holy grail is to know which movies
are similar, to make recommendations to similar users.
In the following sections we explore the different ways in which
one can project a bipartite network. They all boil down to the same
strategy: we use a different criterion to give the projected edges
a weight, we establish a threshold, and drop the edges below this
minimum acceptable weight.
26.1
Simple Weights
Let’s stick with our Netflix example6. Naively, you might think that
you can connect movies because the same people watched them7 – as
in Figure 26.4. The problem is that – as we saw – degree distributions
Users
Movies
“Connecting movies 
because the same 
users watch them”
4
3
2
1
7
6
5
8
7
6
5
4
8
3
1
2
Figure 26.4: An example of
naive bipartite projection,
where we connect nodes of one
type if they have a common
neighbor.

<!-- p.371 -->
bipartite projections
371
8 Fabio Saracco, Mika J Straka, Riccardo
Di Clemente, Andrea Gabrielli, Guido
Caldarelli, and Tiziano Squartini.
Inferring monopartite projections of
bipartite networks: an entropy-based
approach. New Journal of Physics, 19(5):
053022, 2017
are broad. This means that there are going to be some users in your
bipartite user-movie network with a very high degree. These are
power users, people who watched everything. They are a problem:
under the rule we just gave to project the bipartite networks, you’ll
end up with all movies connected to each other. A hairball. The key
lies in recognizing that not all edges have the same importance. Two
movies that are watched by three common users are more related to
each other than two movies that only have one common spectator.
Wu,v = |Nu ∩Nv|
4
3
2
1
7
6
5
8
7
6
5
4
8
3
1
2
2
2
2
2
3
Figure 26.5: An example of Sim-
ple Weight bipartite projection,
where we connect nodes of one
type with the number of their
common neighbors.
The easiest way to take this information into account is to perform
simple weighting. For each pair of nodes you identify the number
of common neighbors they have, and that’s the weight of the edge
– see Figure 26.5. In practice, you don’t simply require that movies
are connected if there is at least one person who has watched both of
them. You connect movies with a weighted link, and the weight is the
number of people who watched them both: wu,v = |Nu ∩Nv|. This
weighting scheme is similar to Common Neighbors in link prediction
(Section 23.2), and of course you can do a Jaccard correction by
normalizing it with the size of the union of the neighbor sets: wu,v =
|Nu ∩Nv|/|Nu ∪Nv|.
If you like to think in terms of matrices (Chapter 8), this is equiva-
lent to multiplying the bipartite adjacency matrix with its transpose.
Of course, you need to pay attention to the dimension onto which
you’re projecting. If A is a |V1| × |V2| matrix, then AAT is a |V1| × |V1|
matrix, while ATA is a |V2| × |V2| one. When multiplying binary
matrices, the result in cell Auv is the number of common entries set to
one between the uth and the vth rows, which is exactly the number
of common neighbors between nodes u and v. The diagonal will tell
you the degree of the node, which you can simply set to zero.
This approach can be integrated with a second step8. In this
second step, one wants to evaluate the statistical significance of the
edge weights you obtained by counting the number of common
neighbors. This is sort of the same thing as first projecting and then
performing network backboning – a task we’ll see in Chapter 27.

<!-- p.372 -->
372
the atlas for the aspiring network scientist
9 Menghui Li, Ying Fan, Jiawei Chen,
Liang Gao, Zengru Di, and Jinshan
Wu. Weighted networks of scientific
communication: the measurement and
topological role of weight. Physica A:
Statistical Mechanics and its Applications,
350(2-4):643–656, 2005
The main difference is that this backboning is specially defined to
clean up the result of bipartite projections. One can define a series
of null bipartite network models, either via exponential random
graphs (Section 19.2) or configuration model (Section 18.1). These
null models will give birth to a bunch of null projections, which
will give an expected weight for all possible edges in the unipartite
network. Then, you can keep in your projection only those links
significantly exceeding random expectation.
26.2
Vectorized Projection
There are many criticisms of the simple counts as a weighting ap-
proach. Here we see the one called saturation problem9. Another
issue is the bandwidth problem, which I explain in Section 26.3,
along with the projection methods designed to fix it.
Some authors noticed that the simple count scheme has what they
call a “saturation” problem. As an illustration, consider the following
example: suppose you are an author and you collaborated with
another scientist on a new paper. The contribution of that new paper
to your similarity is not linear. If in your previous history you only
had a single other paper with this person, then the new paper is your
second collaboration. This is a strong contributor: it represents 50%
of your entire scientific output. If, instead, this was your hundredth
collaboration, this new paper only adds little to your connection
strength. Giving the same weight in these two different scenarios is
not a good proxy to estimate the similarity in the original network.
We can exploit edge weights to solve the saturation problem. Edge
weights are something that simple counting cannot handle easily,
and if you try to handle them by doing a weighted simple counting,
you probably end up doing something similar to what I present in
this section anyway. In this scenario, you don’t want to count each
common V2 neighbor equally. You need your adjacency matrix to
contain non-zero values different than one. For simplicity, I’m going
to make the following examples with a binary matrix anyway, also to
show that these techniques can handle this simpler scenario as well.
Our sophisticated needs imply that we need to change the way
we look at the problem. As the title of this section suggests, we
are considering nodes as vectors. Specifically, consider the binary
adjacency matrix of our bipartite network. Each row is a node of type
V1. Each entry tells us whether it is connected to a node of type V2.
So we can see a node as a vector of zeroes and ones.
Once we do – as Figure 26.6 shows –, we discover that we can
apply a large number of distance metrics between two numerical
vectors. If these numerical vectors represent two V1 nodes, then the
