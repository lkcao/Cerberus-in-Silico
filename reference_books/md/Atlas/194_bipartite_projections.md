# VIII The Hairball > Bipartite Projections

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 368-370. Cite as [Atlas/194_bipartite_projections.md p.N].

<!-- p.368 -->
1 Albert-László Barabási and Réka
Albert. Emergence of scaling in random
networks. science, 286(5439):509–512,
1999
2 Albert-László Barabási and Eric
Bonabeau. Scale-free networks. Scientific
american, 288(5):60–69, 2003
3 Reka Albert. Scale-free networks in cell
biology. Journal of cell science, 118(21):
4947–4957, 2005
4 Albert-László Barabási. Scale-free
networks: a decade and beyond. science,
325(5939):412–413, 2009
26
Bipartite Projections
Reality does not usually match expectations. Let’s consider three
examples:
1. Degree distributions;
2. Epidemics spread;
3. Communities.
Many papers have been written on how power law degree distribu-
tions are ubiquitous1,2,3,4. Chances are that any and all the networks
you’ll find on your way as a network analyst do not have even a hint
of a power law degree distribution. In the best case scenario you are
going to have shifted power laws, or exponential cutoffs – if you’re
lucky – (for a refresher on these terms, see Section 9.4).
My second example is epidemics spread – Figure 26.1. As we
saw in Part VI, SIS/SIR models tell us exactly when the next node
is going to be activated. In practice, data about real activation times
has (a) high levels of noise, (b) many exogenous factors that have as
much power in influencing how the infection spreads as the network
connections have.
Third, and more famously, communities. We are not going to dive
deeply into the topic only until Part X. But, very superficially, when
(a)
(b)
Figure 26.1: (a) Theory-driven
mechanically explained acti-
vation times, represented by
the node color (from dark to
bright). (b) Real data swamped
with noise, which only mildly
conforms to the network topol-
ogy.

<!-- p.369 -->
bipartite projections
369
5 Petter Holme, Mikael Huss, and
Sang Hoon Lee. Atmospheric reaction
systems as null-models to identify struc-
tural traces of evolution in metabolism.
PLoS One, 6(5):e19759, 2011
it comes to community discovery, the vast majority of papers propose
a very naive standard definition of what constitute communities
in a network: “Groups of nodes that have a very large number of
connections among them and very few to nodes outside the group”.
Many papers claim that most networks have this kind of organization
– references provided in Part X. 99% of networks will instead look
like a blobbed mess. We have not one but three names for this useless
visualization of an (apparently) useless network structure: ridiculo-
gram – a term which you can find sneaking around in some papers5
and attributed to Marc Vidal –; spaghettigraph – a term I’m fond of
due to my Italian origins; and hairball – the term I’ll use from now
on in the book. See Figure 26.2 for an example.
(a)
(b)
Figure 26.2: (a) Well-separated
groups internally densely con-
nected. (b) The ubiquitous and
mighty hairball.
There are a few ways in which hairballs arise, which are the focus
of this book part. First, many networks are not observed directly:
they are inferred (Figure 26.3(a)). If the edge inference process you’re
applying does not fit your data, it will generate edges it shouldn’t.
Second, even if you observe the network directly, your observation is
subject to noise (Figure 26.3(b)), connections that do not reflect real
interactions but appear due to some random fluctuations. Finally,
you might have the opposite problem: you’re looking at an incom-
plete sample (Figure 26.3(c)), and thus missing crucial information.
In the chapters of this book part, we tackle each one of these
problems to see some examples in which you can avoid giving birth
to yet another hairball. Chapter 27 deals with network backboning:
how to clear out noise from your edge observations. Chapter 29
Figure 26.3: The typical breed-
ing grounds for hairballs: (a)
Indirect observation, (b) Noise
in the data, (c) Incomplete
samples.
Reality
Inference
You
(a)
Reality
Noise
You
(b)
Reality
Data Collection
You
(c)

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
