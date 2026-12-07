# VI Spreading Processes > Catastrophic Failures > Random Failures

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 315-318. Cite as [Atlas/166_random_failures.md p.N].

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

<!-- p.316 -->
316
the atlas for the aspiring network scientist
|R|
% nodes in LCC
x
Figure 22.2: The probability of
being part of the largest con-
nected component as a function
of the number of failing nodes
in a random Gn,p graph.
something like this. It was back to Figure 16.5(b), when we were talk-
ing about the probability of a node being part of the GCC in a Gn,p
model. In that case, the function on the x-axis was the probability
p of establishing an edge between two nodes. In fact, the two are
practically equivalent: if you have a Gn,p graph with failures it is as if
you’re manipulating n and p.
What Figure 22.2 says is that a Gn,p network will withstand small
failures: a few nodes in R will not break the network apart. However,
the failure will start to become serious very quickly, until we reach a
critical value of |R| beyond which the GCC disappears and the net-
work effectively breaks down. Just like the appearance of a GCC for
increasing p in a Gn,p model is not a gradual process, so are random
failures. At some point there is a phase transition, from having to not
having a GCC.
Ah – you say – but we’re not amateurs at this. Who would engineer
a random power grid network? For sure it won’t be a Gn,p graph. Good
point. In fact that’s true: the power grid’s degree distribution is
skewed. For the sake of the argument – and the simplicity of the
math – let’s check the resilience to random failures of a network with
a power law degree distribution.
Good news everybody! Power law random networks are more
resilient than Gn,p networks to random failures. The typical signature
of a power law network under random node disappearances looks
something like Figure 22.3. In the figure you see no trace of the phase
transition. The critical value under which the GCC disappears is
much higher than in the Gn,p case. Of course the size of the largest
connected component goes down, because you’re removing nodes
from the network. However, the nodes that remain in the network
still tend to be able to communicate to each other, even for very high
|R|.
Why would that be the case? The reason is always the power law
degree distribution. If you remember Section 9.3, having a heavy

<!-- p.317 -->
catastrophic failures
317
|R|
% nodes in LCC
Figure 22.3: The probability of
being part of the largest con-
nected component as a function
of the number of failing nodes
in a network with a skewed
degree distribution.
tailed degree distribution means to have very few gigantic hubs and
a vast majority of nodes of low degree. When you pick a node at
random and you make it fail, you’re overwhelmingly more likely to
pick one of the peripheral low degree ones. Thus its impact on the
network connectivity is low. It is extremely unlikely to pick the hub,
which would be catastrophic for the network’s connectivity.
Since, by now, you must be a ninja when it comes to predict the ef-
fect of different degree exponents on the properties of a network with
a power law degree distribution, you might have figured out what’s
next. The exponent α is related to the robustness of the network to
random failures. An α = 2, remember, means that there are fewer
hubs and their degree is higher. If α > 3, the hubs are more common
and less extreme.
|R|
% nodes in LCC
α = 2
α = 4
Figure 22.4: The probability of
being part of the largest con-
nected component as a function
of the number of failing nodes
in a network for different α ex-
ponents of its power law degree
distribution.
More common hubs equals higher likelihood of picking them up
in a random extraction. Thus the failure functions for different α
values follow the pattern I show in Figure 22.4. The lower your α the
fewer hubs, the more resilient the network. By now you probably
start to get an inkling on why network scientists are so obsessed
about finding that their networks are scale free. If they are, then
there are tons of properties you can infer by just knowing its degree

<!-- p.318 -->
318
the atlas for the aspiring network scientist
5 Duncan S Callaway, Mark EJ Newman,
Steven H Strogatz, and Duncan J Watts.
Network robustness and fragility:
Percolation on random graphs. Physical
review letters, 85(25):5468, 2000
6 Reuven Cohen, Keren Erez, Daniel
Ben-Avraham, and Shlomo Havlin.
Resilience of the internet to random
breakdowns. Physical review letters, 85
(21):4626, 2000
exponent and relatively simple math. In this part we already saw two:
robustness to random failures (here) and outbreak size and speed in
SI and SIS models (in Chapter 20).
By the way, so far we’ve been looking at random node failures,
i.e. a generator blowing up in the power grid. Edge failures can be
equally common: think about road blocks. However, the underlying
math is rather similar and the functions describing the failures are
not so different than the ones I’ve been showing you so far5,6. For
this reason we keep looking at node failures.
22.2
Targeted Attacks
So far we’ve assumed the world is a nice place and, when things
break down, they do so randomly. We suspect no foul play. But what
if there was foul play? What if we’re not observing random failures,
but a deliberate attack from a hostile force? In such a scenario, an
attacker would not target nodes at random. They would go after
the nodes allowing them to maximize the amount of damage while
minimizing the effort required.
This translates into prioritizing attacks to the nodes with the
highest degree. Taking down the node with most connections is
guaranteed to cause the maximum possible amount of damage. What
would happen to our network structure?
 0
 0.1
 0.2
 0.3
 0.4
 0.5
 0.6
 0.7
 0.8
 0.9
 1
 1
 10
 100
Nodes in GCC
|R|
Random
Targeted
Figure 22.5: The probability
of being part of the largest
connected component as a func-
tion of the number of failing
nodes in a Gn,p network, for
random (blue) and targeted
(red) failures.
Let’s start again by considering a Gn,p network. I ran a few simula-
tions and Figure 22.5 shows the result. We knew that Gn,p networks
aren’t particularly good under random failures. It turns out that
targeted attacks don’t change the scenario much. Sure, the critical
threshold is a bit lower, but the failure function is fundamentally the
same.
Why? Remember that a Gn,p model generates a normal degree
distribution. This means that hubs are less common and their degree
isn’t much different from the average degree of all other nodes. If
you pick up nodes randomly, you are likely to pick a node with
