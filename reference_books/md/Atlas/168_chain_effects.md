# VI Spreading Processes > Catastrophic Failures > Chain Effects

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 320-322. Cite as [Atlas/168_chain_effects.md p.N].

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

<!-- p.321 -->
catastrophic failures
321
6/7
2/3
1/10
5/8
9/10
6/10
2/12
4/16
2/14
(a) t = 0
6/7
4/3
1/10
5/8
4/12
0/10
11/10
4/16
2/14
(b) t = 1
5/8
4/10
8/7
0/3
0/10
0/10
10/12
8/16
2/14
(c) t = 2
0/10
4/10
0/7
0/3
0/10
5/8
13/12
10/16
5/14
(d) t = 3
0/10
4/10
0/7
0/3
0/10
5/8
0/12
23/16
5/14
(e) t = 4
0/10
11/10
0/7
0/3
0/10
13/8
0/12
0/16
13/14
(f) t = 5
0/12
0/3
0/8
0/16
0/10
0/10
0/10
0/7
37/14
(g) t = 6
0/10
0/3
0/8
0/10
0/16
0/12
0/10
0/7
0/14
(h) t = 7
Figure 22.8: A simulated fail-
ure propagation. Each node is
labeled with “load / capacity”.
Green nodes are active, red
nodes have failed. If load >
capacity, the node will fail at
the next time step.
the whole network down.
One could represent the failure cascade from Figure 22.8 as the
branches of a tree. The first node failing is the root. We then connect
each node to the nodes it causes to fail. The final structure would be
something like Figure 22.9.
0/10
0/10
0/8
0/7
0/12
0/14
0/16
0/3
0/10
Figure 22.9: The branch model
representing the same cascade
failure of Figure 22.8.
Using this perspective has its own advantages. It makes the failure
propagation model more amenable to analysis. The final size of the
failure cascade depends on the average degree of nodes in this tree
¯k. The critical value here is ¯k = 1. If, on average, the failure of a node
generates another node failure – or more – the cascade will propagate
indefinitely, until all nodes in the network will fail. If, instead, ¯k < 1,
the failure will die out, often rather quickly.
It’s easy to see why if you have the mental picture of a domino
snake: each domino falling will cause the fall of another domino,
until there’s nothing standing. If, however, there is as much as a
single gap in this chain, the rest of the system will be unaffected.

<!-- p.322 -->
322
the atlas for the aspiring network scientist
13 Jianxi Gao, Sergey V Buldyrev,
H Eugene Stanley, and Shlomo Havlin.
Networks formed from interdependent
networks. Nature physics, 8(1):40, 2012
14 Sergey V Buldyrev, Roni Parshani,
Gerald Paul, H Eugene Stanley, and
Shlomo Havlin. Catastrophic cascade
of failures in interdependent networks.
Nature, 464(7291):1025, 2010
Quick show of hands: how many of you expect the size of a failure
cascade to be a power law? Good, good: by now you learned that
every goddamn thing in this book distributes broadly. The exponent
of the cascade size is also related to the α exponent of your degree
distribution. With a power degree exponent α > 3, networks behave
like Gn,p graphs, but for α < 3 then the cascade size will grow with
exponent α/(α −1).
22.4
Interdependent Networks
There is an additional thing you have to consider when describing
cascading failures in real world structures. So far, we have considered
our networks as living in isolation. A failure in the power grid propa-
gates only through the power grid. In our interconnected world that
is not the case. In fact, once you realize how fragile networked sys-
tems can be, why would you rely on such systems without additional
fail-safes? For instance, you might want to control what’s happening
on a power grid with an automatic computerized controller, so that it
can try to isolate the failure and prevent it from propagation.
How are you going to do that with a single computer? You need
a network of terminals close to the action. How are you going to
provide the power they need? Through the power grid itself. So
now you have two interdependent networks: the power grid needs
computers to work and the computers need power to work. Interde-
pendent networks don’t behave like isolated networks13. Researchers
have studied propagating failures in such interdependent systems
and found out that even if the two networks are resilient to random fail-
ures in isolation, the inter-dependencies cause them to be fragile to failures
propagating back and forth between them14. Ouch.
You model this problem using multilayer networks (Section 7.2).
Figure 22.10 shows an example. The blue layer represents the power
stations and the green layer represents the computers. A power
station needs the coupled computer to work and vice versa. The net-
work can work via connected components in both layers: if nodes get
isolated in one layer, the nodes on the other layer coupled to different
components get disconnected. A power station needs to know the sta-
tuses of its neighboring stations: if they are on a different computer
component it cannot know it, so their links deactivate.
If a node in one layer fails (Figure 22.11(a)) it breaks its connec-
tions and causes its coupled node to lose its connections too. Now
we have multiple connected components in one layer, so the links
in the other layer going across components start to fail as well (Fig-
ure 22.11(b)). These failures propagate in a chain reaction until we
end up in a situation where practically every node in both layers is
