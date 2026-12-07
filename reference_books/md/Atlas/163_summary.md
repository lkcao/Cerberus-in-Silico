# VI Spreading Processes > Complex Contagion > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 311-312. Cite as [Atlas/163_summary.md p.N].

<!-- p.311 -->
complex contagion
311
30 Ernest Bruce Lee and Lawrence
Markus. Foundations of optimal control
theory. Technical report, Minnesota
Univ Minneapolis Center For Control
Sciences, 1967
31 B Francis. A course in H 1 control theory.
Lectures notes in control and information
sciences, volume 88. Springer Verlag
Berlin, 1987
32 Jonathan D Power, Alexander L
Cohen, Steven M Nelson, Gagan S Wig,
Kelly Anne Barnes, Jessica A Church,
Alecia C Vogel, Timothy O Laumann,
Fran M Miezin, Bradley L Schlaggar,
et al. Functional network organization of
the human brain. Neuron, 72(4):665–678,
2011
need to identify driver nodes: the smallest possible subset of nodes
we have to manipulate so that they will influence the other nodes to
switch to the state we want them to assume.
There already is a branch of mathematics dedicated to figure out
how to control simple engineered or natural systems, unoriginally
named control theory30,31. However, we define complex systems
exactly on their nature of being difficult to predict, as their parts
interact with each other and thus let non-obvious properties and
behaviors emerge.
In complex systems, controllability is a bit more complicated.
Figure 21.11 shows a few simple examples. In Figure 21.11(a), a chain,
we only need to control the origin of the chain and the rest of the
system will fall into place. In Figure 21.11(b), somewhat surprisingly,
one needs to control at least two among the blue nodes besides the
hub in green to ensure control the system. One also needs to control
three of the four blue nodes in Figure 21.11(c). Unfortunately, the
mathematical details to reach this conclusion are beyond the scope of
this book, and I invite you to read the papers cited at the beginning
of this section if you’re interested in them.
(a)
(b)
(c)
Figure 21.11: Different control-
lability scenarios. The nodes
we’re forced to select as drivers
are in green, the ones we could
or could not choose are in
blue, the ones we don’t need as
drivers are in red. Similarly for
links, the links we need to have
to ensure controllability are
in green, the ones we could or
could not have are in gray, and
the ones we could remove from
the network without hampering
controllability are in red.
As you might expect from a complex network paper, the final con-
clusion is that sparse networks with a power law degree distribution
characterized by a low α exponents are extremely difficult to control:
they require a large number of driver nodes. In another twist going
against our intuition, driver nodes tend not to be hubs. You would
expect nodes connecting to the majority of the network to be natural
choices to control the system, yet it seems that peripheral nodes have
their role.
There are numerous applications of controllability in complex
systems, for instance in networks modeling the brain32.
21.5
Summary
1. In simple contagion at each timestep you have the same chance
of getting infected if you have one or more infected neighbors.
In complex contagion more infected neighbors reinforce the in-

<!-- p.312 -->
312
the atlas for the aspiring network scientist
fection chances. Different models work with different triggering
mechanisms.
2. Classically, you can have an independent β probability to transi-
tion for each infected neighbor. In the threshold model you need
at least κ neighbors, independently of your degree. In the cascade
model you need at least a fraction of neighbors.
3. This changes the behavior of hubs: in the threshold model it is
easy to have at least κ infected contacts because hubs have so
many neighbors, but for the very same reason it is difficult to
reach the relative limit in the cascade model.
4. You can estimate which type of infection model a real world out-
break follows by estimating the universality class of the spreading,
via its parameter ϕ: ϕ > 0 is similar to a threshold model (positive
correlation between degree and chance of infection), ϕ < 0 is sim-
ilar to a cascade model (negative correlation between degree and
chance of infection).
5. In viral marketing models of word-of-mouth you don’t have
infinite chances to infect a node. The problem becomes identifying
the set of initial infected seeds so that you maximize the number
of infected nodes in the network.
6. One effective strategy to prevent a global outbreak is to immu-
nize the friends of randomly chosen nodes. This strategy works
because the randomly picked neighbors of randomly picked nodes
are more likely to be hubs.
21.6
Exercises
1. Modify the SI model developed in the exercises of the previous
chapter so that it works with a threshold trigger. Set κ = 2 and run
the threshold trigger on the network at http://www.networkatlas.
eu/exercises/21/1/data.txt. Show the curves of the size of
the I state for it (average over 10 runs, each run of 50 steps) and
compare it with a simple (no reinforcement) SI model with β =
0.2.
2. Modify the SI model developed in the previous exercise so that
it works with a cascade trigger. Set β = 0.1 and compare the I
infection curves for the three triggers on the network used in the
previous exercise (average over 10 runs, each run of 50 steps).
3. Modify the simple SI model so that nodes become resistant after
the second failed infection attempt. Compare the I infection curves
