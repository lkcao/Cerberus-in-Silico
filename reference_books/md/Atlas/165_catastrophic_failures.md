# VI Spreading Processes > Catastrophic Failures

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 314-315. Cite as [Atlas/165_catastrophic_failures.md p.N].

<!-- p.314 -->
22
Catastrophic Failures
In Section 21.2 we saw an interesting thing: when limiting the infec-
tion chances nodes get, the disease might be unable to reach some
parts of the network. This is great when fighting a disease, but net-
works model much more than social systems hosting pathogens. The
roads you use every day for your commute are part of a network.
The power grid is a network. The beloved cat pictures you look at
every day flow through edges of the interwebz. The fact that some-
thing might prevent them to reach you is alarming and deserves to
be studied.
(a)
(b)
(c)
Figure 22.1: The effect of node
failures on the connectivity of
a network. Node color: green =
active; red = failing. (a) Starting
condition, all nodes active. (b)
First failure. (c) Propagating
failure disconnects the two
nodes on top from the main
component.
In this chapter we do exactly that. We again slightly change the
perspective of our epidemic model to study the conditions under
which networks break down. Rather than propagating a disease, we
propagate failures. In their standard status, nodes are active and
fulfill their duties. See Figure 22.1(a) for an example. However, for
random or deliberate reasons they might transition into an R status:
they might fail. The fundamental question is: how does the network
react to such failures? Can information still flow through the Internet
if some routers go down? How many blocked roads does it take for
cars not to be able to drive around town?
Networks are usually resilient to small failures: a single node go-
ing down does not affect communication in the structure (see Figure
22.1(b)). Our criterion to say whether a network is still fulfilling its

<!-- p.315 -->
catastrophic failures
315
1 Dietrich Stauffer and Ammon Aharony.
Introduction to percolation theory. Taylor &
Francis, 2014
2 Réka Albert, Hawoong Jeong, and
Albert-László Barabási. Error and attack
tolerance of complex networks. nature,
406(6794):378, 2000
3 Paolo Crucitti, Vito Latora, Massimo
Marchiori, and Andrea Rapisarda.
Error and attack tolerance of complex
networks. Physica A: Statistical mechanics
and its applications, 340(1-3):388–394,
2004
4 Jianxi Gao, Baruch Barzel, and Albert-
László Barabási. Universal resilience
patterns in complex networks. Nature,
530(7590):307–312, 2016a
purpose is the share of nodes part of its largest component. If there
still is a path between all or most nodes in the network, even if it
becomes longer, the network still works. However, when nodes start
breaking down in multiple components and getting isolated – as in
Figure 22.1(c) – then the network is failing.
We start by looking at random failures in Section 22.1 to move
then to deliberate attacks in Section 22.2. We then put some dynamics
on failures by considering correlated cascade failures in Section 22.3,
giving a special attention to a specific case of multilayer structures:
interdependent networks (Section 22.4).
This chapter is related to the mathematical problem of percolation
theory1, which has then been adapted to the network scenario2,3,4.
Note that I’m using the power grid example mostly as a way to give
color to the math – and for traditional reasons. However, power grids
failures don’t necessarily follow such percolation approach. The
model here propagates failures linearly and locally, but real failures
in power lines are neither, due to the underlying laws governing
electrical flows.
You can use these methods in other scenarios, but only if you’re
sure that the assumptions made here are respected in the phe-
nomenon you’re studying.
22.1
Random Failures
In this section we look at random failures. In this case, nodes can
spontaneously break for uncorrelated and not deliberate reasons.
Think about normal wear and tear. Any power generator can only
take so much. Moreover, slight differences in the manufactory pro-
cess, or in the model, can give different failure rates. Thus it is dif-
ficult to predict when one component will fail. The error rate will
appear to be more or less random.
How does a network respond to these random failures? We’re
assuming that all its nodes are in the same Giant Connected Compo-
nent (GCC), so that power can flow freely through the grid. When
will the network lose its giant component? In other words: when will
we need to rely on local generators rather than on the entire grid?
The answer depends on the original topology of the network. Let’s
start by considering the case of a random Gn,p network. What we
want to see is how much the probability of a node being part of the
GCC changes as we put more and more nodes in the failure state R. I
ran a few simulations and they generate a plot similar to what Figure
22.2 shows.
Now, if this seems the very same plot as one you’ve already seen,
calm down: you’re not taking crazy pills. You have indeed seen
