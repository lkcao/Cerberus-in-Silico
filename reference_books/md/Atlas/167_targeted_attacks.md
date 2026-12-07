# VI Spreading Processes > Catastrophic Failures > Targeted Attacks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 318-320. Cite as [Atlas/167_targeted_attacks.md p.N].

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

<!-- p.319 -->
catastrophic failures
319
7 Paul Baran. Introduction to distributed
communications networks. Technical
report, Memorandum RM-3420-PR,
Rand Corporation, 1964
8 Reuven Cohen, Keren Erez, Daniel
Ben-Avraham, and Shlomo Havlin.
Breakdown of the internet under
intentional attack. Physical review letters,
86(16):3682, 2001
9 Béla Bollobás and Oliver Riordan.
Robustness and vulnerability of scale-
free random graphs. Internet Mathematics,
1(1):1–35, 2004
higher-than-average degree and, even if you don’t, whatever you pick
isn’t much different.
The case is oh-so-much different when we turn our attention to
networks with power law degree distributions. Since they have large
hubs, prioritizing them for your attack will have devastating effects,
as Figure 22.6 shows. Removing even a single node brings down the
GCC size by almost 20% in this case. To make a similar damage to a
Gn,p network, you have to remove around 40 nodes.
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
 1000
Nodes in GCC
|R|
Random
Targeted
Figure 22.6: The probability of
being part of the largest con-
nected component as a function
of the number of failing nodes
in a degree skewed network,
for random (blue) and targeted
(red) failures.
In fact, networks with power law degree distributions break down
more easily than Gn,p equivalents, when under a targeted attacks.
As a consequence, different topologies should be used for different
failure scenarios. If we’re talking about random failures, your should
plan your network to be scale free. If you want to defend from hostile
takeovers, you probably want something similar to a random Gn,p
graph or, even better, a mesh-like network7.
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
 1000
Nodes in GCC
|R|
α = 2.5, kmin = 1
α = 2.5, kmin = 2
α = 3, kmin = 1
α = 3, kmin = 2
Figure 22.7: The probability
of being part of the largest
connected component as a func-
tion of the number of failing
nodes in a degree skewed net-
work, for different α and kmin
combinations.
As you might expect, the α exponent of the power law degree
distribution has something to do with the fragility of a network to
deliberate attacks. However, it is a non-linear relationship, which
also depends on the minimum degree of the network kmin8,9. Figure
22.7 shows the results of a few simulations. If kmin is low, higher α
exponents tend to make your network rather fragile, so it’s better to
have α = 2.5 rather than α = 3. However, if we increase kmin, then the
opposite holds true: higher α actually make your network stronger.

<!-- p.320 -->
320
the atlas for the aspiring network scientist
10 Ian Dobson, Benjamin A Carreras,
Vickie E Lynch, and David E Newman.
Complex systems analysis of series of
blackouts: Cascading failure, critical
points, and self-organization. Chaos:
An Interdisciplinary Journal of Nonlinear
Science, 17(2):026103, 2007
11 Pablo Fleurquin, José J Ramasco,
and Victor M Eguiluz. Systemic delay
propagation in the us airport network.
Scientific reports, 3:1159, 2013
12 Ian Dobson, Benjamin A Carreras,
and David E Newman. A loading-
dependent model of probabilistic
cascading failure. Probability in the
Engineering and Informational Sciences, 19
(1):15–32, 2005
22.3
Chain Effects
So far in this chapter we’ve relying on an unreasonable assumption:
failures don’t propagate. We said that a power generator goes boom
randomly and studied what this means for the structure of the
power grid. However, it is important to note that energy demand
does not go down just because there was a failure. People will still
turn their light bulbs on. Therefore, whatever power that generator
was providing has to come from somewhere else. However, if that
generator was there, there was a reason. Maybe the other nodes in
the network cannot satisfy the additional demand. Thus there is a
high chance that they will themselves go out of business.
In this scenario, the failure of one node propagates in a cascade
and causes more correlated failures. This sort of snowball effect can
turn into an avalanche and shut the entire network down. And it has
happened, many times10, also in structures that have nothing to do
with power grids such as airline schedules11.
The models we use to simulate such propagating failures are yet
another family of variations of the threshold model from Granovetter
(Section 21.1), for instance the Failure Propagation model12. You
can define failure propagation as being literally equivalent to the
threshold model, by having a node V failing if a fraction fv of its
neighbors are failing. However, things become more interesting when
you take into account more information.
All nodes start in the state S. They are characterized by a current
load and by a total capacity. Think of this as road intersections: the
load is how many cars pass on average through the intersection and
the capacity is the maximum amount of cars that can pass before
congestion happens.
At time t = 1 we shut down a node in the network. Maybe the
traffic light failed and so no one can pass through until we repair
it. This means that the node transitions to state I. People still need
to do their errands, so we have to redistribute the load of cars that
wanted to pass through that intersection through alternative routes:
the neighbors of that node. However, that means that their load
will increase. If the new load exceeds the capacity of the node, also
this node shuts down due to congestion. So its load has also to be
redistributed to its neighbors and so on and so forth.
Figure 22.8 shows an example of failure propagation with this
load-capacity feature. You can see that the network was built with
some slack in mind: its normal total load is 37 – the sum of all loads
of all nodes – for a maximum capacity of 90 – the sum of all nodes’
capacities. Yet, shutting down the top node whose load was only 6
and redistributing the loads causes a cascade that, eventually, brings
