# V Synthetic Graph Models > Random Graphs > Building Random Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 238-241. Cite as [Atlas/126_building_random_graphs.md p.N].

<!-- p.238 -->
238
the atlas for the aspiring network scientist
2 P Erd˝os and A Rényi. On random
graphs. Publicationes Mathematicae
Debrecen, 6:290–297, 1959
3 Paul Erdos and Alfréd Rényi. On the
evolution of random graphs. Publ. Math.
Inst. Hung. Acad. Sci, 5(1):17–60, 1960
4 Paul Erdos and Alfred Renyi. On
random matrices. Magyar Tud. Akad. Mat.
Kutató Int. Közl, 8(455-461):1964, 1964
5 Edgar N Gilbert. Random graphs. The
Annals of Mathematical Statistics, 30(4):
1141–1144, 1959
Chapter 19 is all about this task.
16.1
Building Random Graphs
Before diving deep into these more complex models, I need to spend
some time with the grandfather of all graph models. It is the family
of network generating processes created by Paul Erd˝os and Alfréd
Rényi in their seminal set of papers2,3,4 (some credit goes also to
Gilbert5 for a few variants of the model).
These are simply known colloquially as “Random graphs”. I
can divide them fundamentally in two categories: Gn,p and Gn,m
models. The way they work is slightly different, but their results
are mathematically equivalent. The difference is there simply for
convenience in what you want to fix: Gn,p allows you to define the
probability p that two random nodes will connect, while Gn,m allows
to fix the number of edges in your final network, m.
Ok, but... what is a random graph? We’re all familiar to the con-
cept of random number. You toss a die, the result is random. But
what does “random” mean in the context of a graph? What’s ran-
domized here? For this chapter, I will answer these questions assum-
ing uncorrelated random graphs – meaning that you can mentally
replace “random” with “statistical independence”. This is not strictly
speaking necessary: in the same way that you can study the statistics
of correlated coins, you can study correlated random graphs. How-
ever, that would make for a nasty math, and it isn’t super useful for
the aim of this book.
Let me
introduce you
to my friend!
Figure 16.1: In a social setting,
friends introduce each other,
thus edges are correlated: hav-
ing a common friend increases
the chance of being connected
(see example on the left). In
random graphs, edges are in-
dependent: blindfolded people
establish the connections, as in
the example on the right.
For network scientists, “random” applies to the edges. In a social
setting, connections are not independent: it is more likely for you to
know people your friends know, because they can introduce you. In
random graphs, this is strictly forbidden, as I show in the vignette
in Figure 16.1. If you are getting into a random graph and deciding
where to put your new connection, you’re going in completely blind.

<!-- p.239 -->
random graphs
239
This means that you don’t know anything about the connections that
are already there.
If you’re tired to read a book, this is the perfect occasion for a
physical exercise. Here’s a process you can follow to make your
own random network. First, take a box of buttons and pour it on the
floor. Yup, you heard me: just make a mess. Then take a yarn, cut
some strings, and drop them on the buttons. The buttons are now
your nodes, and the strings the edges. Congratulations! You have a
random network! Time to calculate!
The Big Box
of Graphs with
8 Nodes and
12 edges
Figure 16.2: How a Gn,m model
works: the n and m parameters
determine the box from which
you will extract your graph.
The box contains all possible
graphs with n nodes and m
edges.
Less facetiously, this process can illustrate clearly the distinction
between Gn,p and Gn,m models. In Gn,m you first fix the characteristics
of the graph you want. You decide first how many nodes the graph
should have – which is the n parameter –, say 8. This is the number
of buttons. Then you fix the number of edges it should have – which
is the m parameter –, say 12. This is the number of yarn strings you
cut out. With those in mind, you go and take all possible graphs with
n nodes and m edges, and you pick one at random – as Figure 16.2
shows. All the graphs, by the power of having the right number of
nodes and edges, are equally likely to be the result of our operation.
Alternatively, you could simply extract m random node pairs and
connect them. The result will be the same.
In the Gn,p variation we still say how many nodes we want: n.
However, rather than saying how many edges we want, we just
decide what’s the probability that two nodes are connected to each
other: p. It can be fifty-fifty, a coin toss. Then we consider all possible
pairs of nodes, and for each one we toss the coin. If it lands heads
we connect the nodes, if it lands tails we do not. Gn,p is the perfect
example of what we mean by “random graph”. Given a pair of nodes
we toss the coin and if it lands on heads we connect them. Another
pair, same procedure. The two tosses are independent: the fact that
one landed on heads does not influence the other. The coin is also the
same, so each edge has an equal probability to appear.

<!-- p.240 -->
240
the atlas for the aspiring network scientist
1
2
1
2
1
3
1
3
Independent tosses
Same coin
Figure 16.3: How a Gn,p model
works: the p parameter deter-
mines whether a node pair con-
nects. The coin is not loaded,
so it always has the same prob-
ability of landing on heads.
The tosses are independent of
each other, so the result of one
doesn’t affect the result of the
other.
6 Vladimir Batagelj and Ulrik Brandes.
Efficient generation of large random
networks. Physical Review E, 71(3):036113,
2005
Figure 16.3 depicts the process. Note that throwing coins for each
node pair isn’t exactly the most efficient way to go about generating a
Gn,p – although I invite you to try. A few smart folks determined an
algorithm to generate Gn,p efficiently6.
Since Gn,m and Gn,p generate graphs with the same properties, it
means that p and m must be related. Since the graphs have n nodes,
we can derive the number of edges (m) from p. p is applied to each
pair of nodes independently. We know how many pairs of nodes the
graph has, which is n(n −1)/2. Thus we have an easy equation to
derive m from p: the number of edges is the probability of connecting
any random node pair times the number of possible node pairs, or
pn(n −1)
2
= m.
This is useful if you use Gn,p but you want to have, more or less,
control on how many edges you’re going to end up with.
By the way this gives you an idea of what’s the typical density of
a random Gn,p graph. The density (see Section 12.1) is the number
of links over the total possible number of links. We just saw that
the number of links in a random graph is pn(n −1)
2
and the total
possible number of links is n(n −1)
2
. One divided by the other gives
you p. So, if you want to reproduce the sparseness of real world
networks, you can do that at will. Just tune the p parameter to be
exactly the density you want.
In the following sections we explore each property of interest of
random graphs, to see when they model the properties of real world
networks well, and when they don’t. The latter is the starting point
of practically any subsequent graph model developed after Erd˝os and
Rényi.

<!-- p.241 -->
random graphs
241
16.2
Degree Distribution
What’s the expected degree of a node in a Gn,p network with 9 nodes?
Well, we start by looking at the first potential connection and toss a
coin. We do that for every possible node in the network. Since this
is independent, if the probability of connection is 50% and we make
8 tosses – one per potential neighbor –, on average we expect 8 × 0.5
head flips: 4, plus minus a small random fluctuation.
x
% nodes
with k = x
k
p(|V| - 1)
(a)
x
% nodes
with k = x
G(n, p)
Real World
(b)
Figure 16.4: (a) The typical
degree distribution of Gn,p net-
works. (b) Comparing a Gn,p
degree distribution with one
that you would typically get
from a real world network.
A process like that generates a binomial distribution, where most
nodes have a specific degree: p times the number of nodes minus one
– because we avoid creating self loops. This is the average degree of
the network. Figure 16.4(a) shows an example of a random degree
distribution. Very few nodes have a much lower or much higher
degree, because of how rarely you will get many heads or tails in a
row from a fair coin.
Although the result is a binomial, many papers studying the
degree distributions of random graphs use a Poisson distribution
instead. They are practically identical, so this choice doesn’t really
matter – specifically a binomial becomes equivalent to a Poisson
when the number of trials is very large and the expected number of
successes remains fixed (see Section 3.2). We use a Poisson because
the parameters regulating it make it easier to calculate the things that
interest us – they all depend on a single parameter: ¯k, the average
degree.
The random graph’s degree distribution is at odds with most real
world networks which, as we saw in Section 9.3, have many nodes
with low degree. Moreover, the outliers with many connections – the
hubs – in real networks have a much higher degree than the highest
degrees you’ll find in a random network. See Figure 16.4(b) for an
example. So this is the first pain point of random networks: their
degree distributions don’t match the skewed ones we observe in the
real world. Where is the real world broad degree distribution coming
from? That’s a question for Section 17.3.
